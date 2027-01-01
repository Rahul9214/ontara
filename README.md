# Ontara

**Open-source, local-first supply chain intelligence and governed analytics.**

[![CI](https://github.com/Rahul9214/ontara/actions/workflows/ci.yml/badge.svg)](https://github.com/Rahul9214/ontara/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python 3.12](https://img.shields.io/badge/Python-3.12-blue.svg)](.python-version)

[Quick start](#quick-start) · [Roadmap](docs/roadmap.md) · [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [Open issues](https://github.com/Rahul9214/ontara/issues) · [Releases](https://github.com/Rahul9214/ontara/releases)

## Why Ontara?

If 17 of 19 completed outbound shipments arrived on time, on-time delivery is **89.47%**.
Including a shipment that is still in transit changes the denominator and produces
a misleading answer. Ontara makes business definitions explicit, verifies supported
questions and connects supplier relationships to potential downstream exposure.

The goal is a reusable, inspectable foundation for business analytics and governed AI:
answers with consistent meaning, evidence you can reproduce and clear execution boundaries.

## Quick start

**Python 3.12. No cloud account, API key or paid subscription.** The current local
reference workflows use only the Python standard library and synthetic data.

```sh
git clone https://github.com/Rahul9214/ontara.git
cd ontara
python -S -m scripts.check_contracts
```

Expected reference output:

```text
Ontara | offline check | synthetic dataset 1.0.0
  On-Time Delivery       89.47%
  Fill Rate              91.95%
  Days of Inventory      16.25 days
  Landed Cost / Unit     65.67 USD
PASS  4 metrics and 12 question routes
```

### Explore a supplier's downstream exposure

```sh
python -S -m scripts.inspect_supplier SUP-003
```

The command calculates potential exposure using eligible supplier-part-plant
relationships and order records, rather than assuming every sourced part affects
every plant. The synthetic reference scenario produces:

| Potential exposure | Result |
| --- | ---: |
| Affected parts | 3 |
| Affected plants | 3 |
| Affected orders | 12 |
| Affected customers | 6 |
| Outstanding units | 235 |
| Outstanding revenue exposure | $36,024.90 |

These values are calculated from the fixture, not live business data, confirmed losses
or a forecast. Inventory, alternate sourcing and risk-score parity are future migration work.

### Inspect question routing

```sh
python -c "from ontara_app.routing import classify_question; print(classify_question('What is the order fill rate?'))"
```

Try changing the question to `What is the fill rate of SUP-003?`. The unsupported
supplier-filtered metric is rejected instead of silently returning an overall value.

## Current capabilities and direction

| Capability | Status |
| --- | --- |
| Versioned metric definitions, four reference calculations | Available locally |
| Deterministic question routing and twelve example routes | Available locally |
| Supplier footprint and commercial exposure | Available locally |
| Local persistence, inventory and risk parity | Planned |
| Durable exception workflows and role-based review | Planned portable implementation |
| MCP integration, AI evaluations and observability | Planned |

The original v0.1.0 implementation included a warehouse-specific prototype.
That deployment is no longer available. Its implementation and historical validation
remain in the [release](https://github.com/Rahul9214/ontara/releases/tag/v0.1.0).
The project is now migrating to a self-hostable architecture with no mandatory
proprietary cloud dependency. The older implementation remains in the repository
during the parity migration; it is not needed for the local quick start.
See the [migration roadmap](docs/roadmap.md) for scope and acceptance criteria.

## Engineering and quality

- Explicit metric eligibility, units, versioning and traceable definitions.
- Deterministic calculations with regression coverage and CI checks.
- Fail-closed behavior for unsupported questions.
- Synthetic data by default. No committed credentials or customer records.

The [architecture](docs/architecture.md) explains the current local components and
future migration. The [semantic contract](docs/semantic-contract.md) documents
metric definitions, and the [testing strategy](docs/testing-strategy.md) explains
what the checks do and do not validate.

## Help shape Ontara

Developers, data engineers, AI engineers and supply chain practitioners are welcome.
You can help even if you have never contributed to open source before.

- [Share a first-run result or use case](https://github.com/Rahul9214/ontara/issues/new?template=feedback.yml).
- [Report a reproducible bug](https://github.com/Rahul9214/ontara/issues/new?template=bug.yml).
- Pick a [good first issue](https://github.com/Rahul9214/ontara/contribute) or browse [open issues](https://github.com/Rahul9214/ontara/issues). Check the conversation for ongoing work before starting.
- Read the [contribution guide](CONTRIBUTING.md) and [roadmap](docs/roadmap.md) before proposing a larger change.

Please use synthetic examples in public feedback. A clear bug report or documentation
improvement is just as useful as a new feature.

### Community contributions

Thanks to [@gavloz-dev](https://github.com/gavloz-dev) for adding a focused regression
test that verifies plant-specific supplier eligibility in [PR #14](https://github.com/Rahul9214/ontara/pull/14).
The change strengthens the local exposure calculation without requiring external services.
Thanks also to [@SaltGardenia](https://github.com/SaltGardenia) for end-to-end
coverage of the offline supplier CLI in [PR #17](https://github.com/Rahul9214/ontara/pull/17),
including identifier normalization and error handling.
See the [contributors graph](https://github.com/Rahul9214/ontara/graphs/contributors)
for the people whose changes have landed. Testing, bug reports and documentation
improvements are equally welcome.

### Support the project

If Ontara helps you or you want to follow its development, consider starring
the [repository](https://github.com/Rahul9214/ontara) using GitHub's Star button.
You can also watch releases or share a reproducible use case. Stars are always
optional; they are not a condition for contributing, receiving review or getting help.

Please follow the [code of conduct](CODE_OF_CONDUCT.md) and
[security policy](SECURITY.md).

MIT licensed. Maintained by [Rahul Ranjan](https://github.com/Rahul9214).
