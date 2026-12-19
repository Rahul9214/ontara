# Testing Strategy

Ontara treats business semantics as executable contracts.

## Local checks

Run `python -m scripts.check_contracts` from the repository root with Python 3.12.
A nonzero exit means a data, metric or routing check failed. The reference calculation
uses the synthetic dataset and the rounded targets in [the semantic validation
suite](../sql/06_validate_semantic.sql). It does not execute SQL.

Run `uv run --locked pytest -q` for regression tests, including empty denominators,
older snapshots, full-precision totals and incorrect persona routes. Use
`uv run --locked ruff check .` for linting.

## Snowflake checks

For a deployed environment, validate the native semantic view separately using
the SQL suite. Compare the same data snapshot and scope. A successful local run
cannot establish deployment status, access permissions or runtime behavior.

## Test Layers

### Data Quality

Validate required fields, accepted values, date relationships, quantities, and uniqueness.

### Referential Integrity

Validate all ontology relationships.

### Metric Contracts

Validate canonical formulas against deterministic fixtures.

### Persona Consistency

Equivalent Planning, Procurement, and Logistics questions must resolve to the same governed
metric and result.

### Governed Actions

Validate that approved supply exceptions persist exactly once and remain auditable.

### Deployment

Validate Snowflake objects and Streamlit deployment from a clean environment.

## Critical Acceptance Test

For a fixed date range and scope:

canonical OTD
=
Planning OTD
=
Procurement OTD
=
Logistics OTD

Any mismatch fails the semantic contract.
