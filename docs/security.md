# Security engineering

See the [security policy](../SECURITY.md) for vulnerability reporting.

## Current local workflow

The reference tools use synthetic data and do not require credentials, remote
services, or an AI model. Do not include customer records, account identifiers,
private logs, access tokens, API keys or secrets in issues, tests or examples.

## Portable workflow requirements

- Validate inputs and reject unsupported or ambiguous requests.
- Preserve exact monetary precision and traceability to business definitions.
- Separate read-only analytics from consequential write actions.
- Enforce least privilege and authorization on the server when persistence and
  service interfaces are introduced.
- Require human review, separate requester and reviewer roles, enforce valid
  state transitions, and persist audit records atomically.
- Use redacted observations and validate adversarial inputs when agent tools
  are introduced. An agent must never approve its own action.

The action workflow and agent integration requirements are planned for the
portable implementation. They must not be presented as already enforced.

Historical deployment files remain migration references; the original service
is not currently available. Do not create accounts or provision resources for
the default contribution workflow.
