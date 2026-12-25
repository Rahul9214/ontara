"""Portable supplier exposure calculation on validated supply-chain records.

The eligibility rule matches the original order-exposure view: a primary
supplier-part relationship or a purchase order for that supplier, part and plant.
This module does not yet calculate risk scores, inventory or alternate sourcing.
"""

from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal

from scripts.generate_synthetic_data import Dataset


@dataclass(frozen=True)
class SupplierExposure:
    supplier_id: str
    order_ids: tuple[str, ...]
    affected_parts: int
    affected_plants: int
    affected_orders: int
    affected_customers: int
    strategic_customers: int
    ordered_units: int
    outstanding_units: int
    order_value_usd: Decimal
    outstanding_revenue_usd: Decimal


def _money(value: Decimal) -> Decimal:
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def supplier_exposure(data: Dataset, supplier_id: str) -> SupplierExposure:
    """Compute a potential downstream footprint, not a confirmed disruption forecast.

    Input is the validated fixture schema. Unknown suppliers fail explicitly.
    Each eligible customer order contributes at most once for this supplier.
    """
    if supplier_id not in {row["supplier_id"] for row in data["suppliers"]}:
        raise ValueError(f"Unknown supplier: {supplier_id}")
    source_links = {
        row["part_id"]: row["primary_supplier_flag"]
        for row in data["supplier_parts"] if row["supplier_id"] == supplier_id
    }
    procurement = {
        (row["part_id"], row["plant_id"])
        for row in data["purchase_orders"] if row["supplier_id"] == supplier_id
    }
    orders = [
        row for row in data["customer_orders"]
        if row["part_id"] in source_links
        and (source_links[row["part_id"]] or (row["part_id"], row["plant_id"]) in procurement)
    ]
    if len({row["order_id"] for row in orders}) != len(orders):
        raise ValueError("Duplicate eligible customer order identifiers")
    customer_ids = {row["customer_id"] for row in orders}
    strategic_ids = {
        row["customer_id"] for row in data["customers"] if row["priority_tier"] == "STRATEGIC"
    }
    outstanding = [max(row["ordered_units"] - row["fulfilled_units"], 0) for row in orders]
    return SupplierExposure(
        supplier_id=supplier_id,
        order_ids=tuple(sorted(row["order_id"] for row in orders)),
        affected_parts=len({row["part_id"] for row in orders}),
        affected_plants=len({row["plant_id"] for row in orders}),
        affected_orders=len(orders),
        affected_customers=len(customer_ids),
        strategic_customers=len(customer_ids & strategic_ids),
        ordered_units=sum(row["ordered_units"] for row in orders),
        outstanding_units=sum(outstanding),
        order_value_usd=_money(sum(
            (_money(row["ordered_units"] * row["unit_sale_price_usd"]) for row in orders),
            Decimal("0"),
        )),
        outstanding_revenue_usd=_money(sum(
            (_money(units * row["unit_sale_price_usd"])
             for row, units in zip(orders, outstanding, strict=True)),
            Decimal("0"),
        )),
    )
