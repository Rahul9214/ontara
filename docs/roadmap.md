# Local-first migration roadmap

Ontara is becoming a portable, self-hostable governed analytics toolkit. The
default experience must require neither a proprietary cloud service nor a paid
account. Historical v0.1.0 is preserved; migration claims must be backed by tests.

## Milestone 1 — Portable reference analytics

Available: existing synthetic data generator, four metric contracts and twelve
example routes; local order-level supplier footprint and commercial exposure.

Acceptance: run locally with Python 3.12 and no credentials or packages. Verify
the released reference values and reject unknown suppliers, duplicate orders and
unsupported questions. Keep CI and contributor setup working.

## Milestone 2 — Portable operational intelligence

- Introduce a versioned SQLite storage adapter using the standard library.
- Preserve data schema, referential integrity, exact monetary precision and migrations.
- Port inventory exposure, alternate sourcing and risk scoring from the historical
  reference; validate each against the original synthetic expected results.
- Add safe input validation, read APIs and sample data import/export.
- Acceptance: repeatable seed and migrations, independently reproducible results,
  persistence across restarts and parity tests. No external services required.

## Milestone 3 — Governed workflows

- Implement durable exception state transitions with atomic audit writes.
- Enforce requester/reviewer separation, roles, idempotency and invalid-state rejection.
- Add concurrency, authorization and persistence tests.
- Acceptance: real writes and reads, no self-approval, no unauthorized transitions,
  no duplicate events on retry. Never present a UI animation as execution.

## Milestone 4 — Developer interfaces and responsible AI

- Provide a documented Python interface and optional locally hosted UI/API.
- Expose narrowly scoped MCP tools via a reviewed open-source implementation.
- Add deterministic evaluation scenarios and optional model adapters (no required keys).
- Introduce structured redacted traces and tests for malicious or ambiguous inputs.
- Acceptance: safe default without a model or network; clear capability boundaries,
  end-to-end tests and no confidential data in logs.

## Milestone 5 — Release and contributor experience

- Retire warehouse-only runtime from the primary branch after portable feature parity.
- Package a local quick start, reproducible example and independently tested release.
- Publish migration notes, verified demonstrations and meaningful starter issues.
- Invite use-case feedback; prioritize reproducible reports and maintain changelogs.

Future extensions may include event processing, richer semantic dimensions,
multi-agent coordination and additional storage adapters. These are proposals,
not currently implemented capabilities.

## Where contributors can help now

- Add synthetic cases for supplier eligibility and shared procurement relationships.
- Improve unsupported-question coverage and first-run instructions.
- Propose storage migration or role transition acceptance tests.
- Share realistic fictional questions or reproducible setup issues.

Discuss larger changes before starting an implementation.
