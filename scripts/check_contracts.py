"""Reproduce Ontara's four reference metrics offline using synthetic data only."""

from decimal import ROUND_HALF_UP, Decimal

from ontara_app.config import METRICS
from ontara_app.routing import verified_persona_questions
from scripts.generate_synthetic_data import DATASET_VERSION, Dataset, build_dataset

# Reference outputs in sql/06_validate_semantic.sql, at presentation precision.
EXPECTED = {
    "OTD_V1": Decimal("89.47"),
    "FILL_RATE_V1": Decimal("91.95"),
    "DOI_V1": Decimal("16.25"),
    "LANDED_COST_V1": Decimal("65.67"),
}


def _ratio(numerator: int | Decimal, denominator: int | Decimal) -> Decimal | None:
    return Decimal(numerator) / Decimal(denominator) if denominator else None


def reference_metrics(data: Dataset) -> dict[str, Decimal | None]:
    """Independent fixture calculation for comparison with the Snowflake contract."""
    completed = [
        row
        for row in data["shipments"]
        if row["shipment_type"] == "OUTBOUND"
        and row["status"] == "DELIVERED"
        and row["actual_delivery_date"] is not None
    ]
    on_time = sum(row["actual_delivery_date"] <= row["promised_delivery_date"] for row in completed)
    orders = data["customer_orders"]
    inventory = data["inventory_snapshots"]
    latest = max((row["snapshot_date"] for row in inventory), default=None)
    current = [row for row in inventory if row["snapshot_date"] == latest]
    purchases = data["purchase_orders"]
    landed = sum(
        row["ordered_units"] * row["unit_purchase_cost_usd"]
        + row["freight_cost_usd"]
        + row["duty_cost_usd"]
        + row["handling_cost_usd"]
        for row in purchases
    )
    return {
        "OTD_V1": _ratio(100 * on_time, len(completed)),
        "FILL_RATE_V1": _ratio(
            100 * sum(row["fulfilled_units"] for row in orders),
            sum(row["ordered_units"] for row in orders),
        ),
        "DOI_V1": _ratio(
            sum(row["on_hand_units"] - row["allocated_units"] for row in current),
            sum(row["avg_daily_demand_units"] for row in current),
        ),
        "LANDED_COST_V1": _ratio(landed, sum(row["ordered_units"] for row in purchases)),
    }


def main() -> int:
    print(f"Ontara | offline check | synthetic dataset {DATASET_VERSION}")
    values = reference_metrics(build_dataset())
    if values.keys() != EXPECTED.keys() or set(EXPECTED) != {
        contract["version"] for contract in METRICS.values()
    }:
        print("FAIL  Metric definitions and reference cases differ.")
        return 1

    count = 0
    for name, contract in METRICS.items():
        try:
            count += len(verified_persona_questions(name))
        except ValueError as error:
            print(f"FAIL  {error}")
            return 1
        key = contract["version"]
        value = values[key]
        expected = EXPECTED[key]
        rounded = value.quantize(expected, rounding=ROUND_HALF_UP) if value is not None else None
        if rounded != expected:
            print(f"FAIL  {key} expected {expected}, got {value}")
            return 1
        print(f"  {name:<22} {rounded}{contract['unit']}")

    print(f"PASS  {len(values)} metrics and {count} question routes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
