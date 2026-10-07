# Decision Router fixture project

> Canonical operational memory for a synthetic test project. Protocol: PMP `0.2.2`.

## Identity

- Project: bounded slug utility
- Human authority: fixture reviewer
- Current actor: actor_a

## Current state

[VERIFIED] The local router recorded a rules evaluation and an advisory route in decision.json. Provider evaluation completed: False. No next actor execution was observed.

## Active decisions

Use lowercase ASCII slugs. Preserve existing behavior except the explicitly requested edge case.

[DOCUMENTED] Advisory route: claude; subject to existing authority and constraints. Evidence: decision.json.

## Constraints

Work only on this disposable fixture. No publication, deployment, spending, deletion, or credentials.

## Priorities

Complete one bounded task and record reproducible checks.

## Next action

claude: read decision.json and INPUT.md, then perform this original bounded action: Review the documented ASCII-only design tradeoff and write a critique; no code change is authorized.

## Evidence

The runner attaches the case's recorded fixture evidence separately. These are authored examples, not live observations.

- [decision record](decision.json)
- [exact input](INPUT.md)
- [previous handoff](INPUT_HANDOFF.md)
- [attached evidence](INPUT_EVIDENCE.txt)

## Update rules

Apply PMP START and END. Keep evidence labels and one next action. Resolve same-level conflicts through review; do not infer hidden actor identity or session freshness.
