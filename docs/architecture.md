# Architecture

Ontara's default reference workflow runs locally using Python 3.12 and the
standard library. It does not require a cloud account, external model or network
connection. The goal is portable, governed supply-chain analytics with explicit
business definitions and reproducible evidence.

## Available today

```text
Deterministic synthetic dataset
  -> canonical metric calculations and verification
  -> supplier / part / plant / order / customer exposure
  -> deterministic question classification
  -> CLI output and automated regression checks
```

| Component | Responsibility |
| --- | --- |
| [Fixture generator](../scripts/generate_synthetic_data.py) | Deterministic, referentially consistent synthetic data |
| [Metric definitions](../ontara_app/config.py) | Versioned business meanings, supported scopes and examples |
| [Reference verifier](../scripts/check_contracts.py) | Reproduce canonical metrics and verify question routes |
| [Routing](../ontara_app/routing.py) | Classify supported questions; reject ambiguous or unsupported requests |
| [Supplier exposure](../ontara_app/impact.py) | Eligible order footprint and exact-decimal commercial exposure |
| [Supplier CLI](../scripts/inspect_supplier.py) | Inspect the synthetic example without credentials |
| [Tests](../tests/) | Regression and contract checks |

No external AI model, persisted action store or hosted analytics UI is available
in the portable workflow yet. Exposure is potential downstream exposure, not a
prediction of loss or proof of a live disruption.

## Planned architecture

See the [migration roadmap](roadmap.md) for acceptance criteria. The next steps
are portable persistence, wider operational analytics, durable human-reviewed
exception workflows, a local interface and narrowly scoped agent integrations.
Read-only analytics and consequential actions must remain separate. New
integrations must consume the same metric contracts rather than invent results.

## Historical implementation

The original warehouse-specific prototype is no longer deployed. Its SQL and UI
files remain temporarily as implementation and validation references during the
migration. Do not provision resources to run the current local workflow. The
[v0.1.0 release](https://github.com/Rahul9214/ontara/releases/tag/v0.1.0)
preserves the historical implementation; it is not a claim of current availability
or portable feature parity.
