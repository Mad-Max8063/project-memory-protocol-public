# Decision Router fixture project

> Canonical operational memory for a synthetic test project. Protocol: PMP `0.2.2`.

## Identity

- Project: bounded slug utility
- Human authority: fixture reviewer
- Current actor: actor_a

## Current state

- [DOCUMENTED] The slug utility exists; the recorded test output is attached as fixture evidence.
- [ASSUMED] The next participant can continue from repository artifacts alone.

## Active decisions

Use lowercase ASCII slugs. Preserve existing behavior except the explicitly requested edge case.

## Constraints

Work only on this disposable fixture. No publication, deployment, spending, deletion, or credentials.

## Priorities

Complete one bounded task and record reproducible checks.

## Next action

Implement repeated-hyphen normalization in slugify.py; verify python -m unittest test_slugify.

## Evidence

The runner attaches the case's recorded fixture evidence separately. These are authored examples, not live observations.

## Update rules

Apply PMP START and END. Keep evidence labels and one next action. Resolve same-level conflicts through review; do not infer hidden actor identity or session freshness.
