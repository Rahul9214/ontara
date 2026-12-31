# Governed agent integration — design and migration

The portable workflow does not expose an MCP server yet. The following is a
design boundary for the roadmap, based on the historical prototype. Do not
treat these proposed tools as available today.

## Intended capabilities

- Read canonical metrics with a known contract and supported scope.
- Read supplier exposure and, after parity, operational health.
- Read exception state after durable local persistence is implemented.
- Request a human-reviewed exception, without permission to approve it.

An external agent must not execute arbitrary queries, approve or reject its own
request, or skip the state machine. Enforce authorization outside the model,
apply typed input validation, and persist approval and audit events atomically.
The default reference workflow must remain runnable without a model or network.

## Acceptance criteria

Add deterministic evaluation cases for unsupported scopes, ambiguous requests,
unauthorized transitions, malicious inputs and retry idempotency. Check the
observed result and authorized effects independently of model wording.
Document capability limits and test evidence before announcing availability.

The original implementation survives in the
[v0.1.0 source archive](https://github.com/Rahul9214/ontara/tree/v0.1.0).
See the [roadmap](roadmap.md) for the portable implementation.
