"""Cloud-free exposure parity checks against the released synthetic scenario."""

from decimal import Decimal

import pytest

from ontara_app.impact import supplier_exposure
from scripts.generate_synthetic_data import build_dataset


def test_reference_supplier_footprint():
    result = supplier_exposure(build_dataset(), "SUP-003")
    assert (
        result.affected_parts, result.affected_plants, result.affected_orders,
        result.affected_customers, result.strategic_customers,
    ) == (3, 3, 12, 6, 2)
    assert (result.ordered_units, result.outstanding_units) == (1410, 235)
    assert result.order_value_usd == Decimal("231453.99")
    assert result.outstanding_revenue_usd == Decimal("36024.90")
    assert "ORD-008" in result.order_ids


def test_unknown_supplier_is_not_zero_exposure():
    with pytest.raises(ValueError, match="Unknown supplier"):
        supplier_exposure(build_dataset(), "SUP-999")


def test_duplicate_procurement_records_do_not_multiply_order_values():
    data = build_dataset()
    before = supplier_exposure(data, "SUP-003")
    data["purchase_orders"].extend(data["purchase_orders"][:])
    assert supplier_exposure(data, "SUP-003") == before


def test_primary_or_procured_at_plant_not_all_sourced_parts():
    data = build_dataset()
    data["supplier_parts"] = [
        row for row in data["supplier_parts"] if row["supplier_id"] == "SUP-003"
    ]
    for row in data["supplier_parts"]:
        row["primary_supplier_flag"] = False
    data["purchase_orders"] = []
    result = supplier_exposure(data, "SUP-003")
    assert result.affected_orders == 0
    assert result.outstanding_revenue_usd == Decimal("0.00")
    data["supplier_parts"][0]["primary_supplier_flag"] = True
    assert supplier_exposure(data, "SUP-003").affected_orders > 0


def test_non_primary_supplier_requires_procurement_at_order_plant():
    data = build_dataset()
    supplier_id = "SUP-007"
    part_id = "PRT-002"
    link = next(
        row for row in data["supplier_parts"]
        if row["supplier_id"] == supplier_id and row["part_id"] == part_id
    )
    assert link["primary_supplier_flag"] is False

    # Both orders use the same part; only PLT-001 has the selected supplier's PO.
    data["customer_orders"] = [
        row for row in data["customer_orders"] if row["order_id"] in {"ORD-019", "ORD-025"}
    ]
    data["purchase_orders"] = [
        row for row in data["purchase_orders"] if row["purchase_order_id"] == "PO-007"
    ]
    assert {
        (row["order_id"], row["part_id"], row["plant_id"]) for row in data["customer_orders"]
    } == {("ORD-019", part_id, "PLT-003"), ("ORD-025", part_id, "PLT-001")}
    assert [
        (row["supplier_id"], row["part_id"], row["plant_id"]) for row in data["purchase_orders"]
    ] == [(supplier_id, part_id, "PLT-001")]

    result = supplier_exposure(data, supplier_id)
    assert result.order_ids == ("ORD-025",)
    assert (result.affected_parts, result.affected_plants, result.affected_orders) == (1, 1, 1)
    assert (result.ordered_units, result.outstanding_units) == (65, 65)
    assert result.order_value_usd == result.outstanding_revenue_usd == Decimal("6821.75")


def test_duplicate_order_ids_fail_instead_of_double_counting():
    data = build_dataset()
    first_id = supplier_exposure(data, "SUP-003").order_ids[0]
    data["customer_orders"].append(
        next(row for row in data["customer_orders"] if row["order_id"] == first_id)
    )
    with pytest.raises(ValueError, match="Duplicate"):
        supplier_exposure(data, "SUP-003")
