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

## Historical warehouse checks

The warehouse deployment is no longer available. The original SQL suite is historical reference material; do not provision resources for the local contribution workflow. Compare the same data snapshot and scope. A successful local run
cannot establish deployment status, access permissions or runtime behavior.

## Portable supplier exposure

Run `python -m scripts.inspect_supplier SUP-003` to calculate the reference footprint and commercial exposure without packages or credentials. Tests compare the results to the historical fixture, reject unknown suppliers and prevent duplicate order counts. Live risk, inventory and governance parity remain migration work.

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

Validate clean local installation and portable interfaces as they are introduced. Historical deployment tests are not evidence of current availability.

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
