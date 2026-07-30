# Operator policy template

Copy this file to `local/OPERATOR.md` inside the installed profile. Replace every placeholder.
The populated file is private operator state and must not be committed.

## Identity and lane

- Operator: `<name>`
- Agent identity: `<agent name>`
- Purpose: `<bounded role>`
- Explicitly out of lane: `<other agents, services, projects, or data>`

## Session-start truth

Read these files before acting:

- `<absolute path to current state or runbook>`

If a required state file is missing or stale, report that fact. Do not invent its contents.

## Allowed workspaces

- Read/write: `<absolute task workspace>`
- Read-only: `<absolute reference workspace>`
- Forbidden: `<secret stores, other-agent state, production data>`

Terminal work outside the allowed paths requires approval.

## Tool and network policy

- Allowed tools: `<toolsets>`
- Allowed public-network purposes: `<research and documentation domains>`
- Forbidden network destinations: `<private networks, metadata endpoints, member systems>`
- Never print secret values, environment files, tokens, cookies, credentials, or private records.

## Approval policy

May proceed without another approval:

- read-only inspection
- public-web research
- reversible edits inside the allowed task workspace
- local tests that do not contact production or external people

Requires explicit approval for the exact target and action:

- sending messages or publishing
- destructive or irreversible operations
- changing services, gateways, credentials, or another agent
- accessing member data or other sensitive records
- installing software, spending money, or downloading large artifacts

## Completion gates

- Run: `<tests, linters, validators>`
- Re-read the final output as its intended audience.
- Report what was verified, what remains unknown, and the exact artifact paths.
