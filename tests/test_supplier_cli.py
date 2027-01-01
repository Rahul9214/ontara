"""End-to-end checks for the offline supplier CLI contract."""

import json
import subprocess
import sys
from pathlib import Path

import pytest

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]


def run_cli(supplier_id: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-S", "-m", "scripts.inspect_supplier", supplier_id],
        cwd=REPOSITORY_ROOT,
        capture_output=True,
        text=True,
        timeout=10,
    )


@pytest.mark.parametrize("supplier_id", ["SUP-003", "sup-003"])
def test_supplier_cli_reports_the_reference_exposure(supplier_id: str):
    result = run_cli(supplier_id)
    assert result.returncode == 0, result.stderr
    payload = json.loads(result.stdout)
    assert payload["supplier_id"] == "SUP-003"
    assert payload["affected_orders"] == 12
    assert payload["affected_parts"] == 3
    assert payload["affected_plants"] == 3
    assert payload["affected_customers"] == 6
    assert payload["strategic_customers"] == 2
    assert payload["ordered_units"] == 1410
    assert payload["outstanding_units"] == 235
    assert payload["order_value_usd"] == "231453.99"
    assert payload["outstanding_revenue_usd"] == "36024.90"
    assert len(payload["order_ids"]) == 12
    assert payload["order_ids"][0] == "ORD-003"
    assert payload["order_ids"][-1] == "ORD-029"


def test_unknown_supplier_exits_without_a_success_payload():
    result = run_cli("SUP-999")
    assert result.returncode != 0
    assert result.stdout.strip() == ""
    assert "Unknown supplier: SUP-999" in result.stderr
