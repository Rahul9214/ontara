# Problem statement

Supply-chain information is spread across ERP, supplier, logistics, inventory
and operational systems. When teams use different eligibility rules, dates or
denominators, identical business questions can produce conflicting results.

Ontara is an open-source, local-first project for verifiable supply-chain
analytics. It brings business definitions and their tests together so that
results can be inspected, reproduced and improved by contributors.

## Current scope

- Four canonical reference metrics calculated from deterministic synthetic data.
- Deterministic routing of supported business questions with explicit rejection
  of ambiguous or unsupported requests.
- Supplier-part-plant eligibility and potential customer-order exposure.

## Direction

Portable inventory and risk analysis, durable human-reviewed exception actions,
and governed AI integration are planned milestones, not current capabilities.
See the [roadmap](roadmap.md) for their acceptance criteria.

## Core relationships

Supplier -> Part -> Plant -> Shipment -> Order -> Customer

Equivalent questions must resolve to the same contract and yield the same result
for the same scope and snapshot. Unsupported questions must not silently fall
back to an unrelated overall value.
