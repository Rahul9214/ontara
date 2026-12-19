"""Independent checks for the synthetic reference calculator and its exit codes."""

from datetime import timedelta
from decimal import Decimal

from ontara_app.config import PERSONA_QUESTIONS
from scripts.check_contracts import EXPECTED, main, reference_metrics
from scripts.generate_synthetic_data import build_dataset


def test_full_precision_reference_totals():
    assert reference_metrics(build_dataset()) == {
        "OTD_V1": Decimal(1700) / 19,
        "FILL_RATE_V1": Decimal(342900) / 3729,
        "DOI_V1": Decimal(12072) / Decimal("742.73"),
        "LANDED_COST_V1": Decimal("994419.29") / 15143,
    }


def test_old_inventory_does_not_change_current_coverage():
    data = build_dataset()
    before = reference_metrics(data)
    row = data["inventory_snapshots"][0]
    data["inventory_snapshots"].append(
        {
            **row,
            "snapshot_date": row["snapshot_date"] - timedelta(days=1),
            "on_hand_units": 999999,
        }
    )
    assert reference_metrics(data) == before


def test_only_completed_outbound_deliveries_count():
    data = build_dataset()
    before = reference_metrics(data)
    row = next(r for r in data["shipments"] if r["status"] == "DELIVERED")
    data["shipments"].extend(
        [
            {**row, "shipment_type": "INBOUND"},
            {**row, "shipment_type": "OUTBOUND", "actual_delivery_date": None},
            {**row, "shipment_type": "OUTBOUND", "status": "IN_TRANSIT"},
        ]
    )
    assert reference_metrics(data) == before


def test_empty_denominators_have_no_result():
    data = build_dataset()
    data["shipments"].clear()
    for row in data["customer_orders"] + data["purchase_orders"]:
        row["ordered_units"] = 0
    for row in data["inventory_snapshots"]:
        row["avg_daily_demand_units"] = 0
    assert reference_metrics(data) == dict.fromkeys(EXPECTED)


def test_offline_check_passes(capsys):
    assert main() == 0
    assert "PASS  4 metrics and 12 question routes" in capsys.readouterr().out


def test_metric_drift_returns_failure(monkeypatch, capsys):
    monkeypatch.setitem(EXPECTED, "OTD_V1", Decimal("89.48"))
    assert main() == 1
    assert "FAIL  OTD_V1" in capsys.readouterr().out


def test_question_drift_returns_failure(monkeypatch, capsys):
    monkeypatch.setitem(PERSONA_QUESTIONS, "Fill Rate", [("Logistics", "Show OTD")])
    assert main() == 1
    assert "FAIL  Logistics" in capsys.readouterr().out
