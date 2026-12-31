"""End-to-end checks for the offline supplier CLI contract."""

import json
import subprocess
import sys
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]


def run_cli(supplier_id: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-S", "-m", "scripts.inspect_supplier", supplier_id],
        cwd=REPOSITORY_ROOT,
        capture_output=True,
        text=True,
    )


def test_supplier_cli_reports_the_reference_exposure():
    result = run_cli("SUP-003")
    assert result.returncode == 0, result.stderr
    payload = json.loads(result.stdout)
    assert payload["supplier_id"] == "SUP-003"
    assert payload["outstanding_units"] == 235
    assert payload["affected_orders"] == 12
    assert payload["outstanding_revenue_usd"] == "36024.90"


def test_supplier_cli_normalizes_a_lowercase_identifier():
    result = run_cli("sup-003")
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["supplier_id"] == "SUP-003"


def test_unknown_supplier_exits_without_a_success_payload():
    result = run_cli("SUP-999")
    assert result.returncode != 0
    assert result.stdout.strip() == ""
    assert "Unknown supplier: SUP-999" in result.stderr