# Ontara engineering contract

Ontara is a local-first, open-source governed supply chain intelligence project.
The local reference workflow must not require paid cloud accounts, proprietary
hosted services, credentials or external network access.

## Principles

- Correctness before visual polish; governed semantics before raw SQL convenience.
- Real persisted actions instead of simulated UI behavior.
- Reproducible data and builds; deterministic tests for canonical metrics.
- Explainable answers with lineage to definitions and source records.
- Least privilege, explicit authorization and fail-closed unsupported requests.
- No fabricated API responses, AI outputs, metrics, adoption or runtime evidence.
- Prefer the Python standard library for the reference core. Add a dependency only
  for a demonstrated requirement, with a reviewed version and test coverage.

## Product direction

Read `docs/roadmap.md` before starting migration work.
Supplier -> Part -> Plant -> Shipment -> Order -> Customer remains the core ontology.
Keep On-Time Delivery, Fill Rate, Days of Inventory and Landed Cost as explicit
versioned contracts, with grain, dimensions, source records and empty-input behavior.

The prior warehouse-specific implementation is migration reference material. Do
not provision cloud resources or claim live parity without actual verification.
Retire legacy runtime and documentation only as portable replacements are validated.
The historical v0.1.0 release must remain reproducible.

## Security

Never commit passwords, tokens, credentials, private keys, customer data or secrets.
Use synthetic data for public examples. Separate read capabilities from consequential
actions; enforce authorization server-side and persist audit events atomically.
An agent must not approve its own requests.

## Delivery

Use short-lived branches, focused pull requests and conventional commit subjects.
Add regression tests for defects; document limitations, risks and untested paths.
Run lint, tests, offline reference checks and `git diff --check` before merge.
Do not publish a release without a meaningful tested increment and accurate notes.
Do not commit generated artifacts or unnecessary scaffolding.
