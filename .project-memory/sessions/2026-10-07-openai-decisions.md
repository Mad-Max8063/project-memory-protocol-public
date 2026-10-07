# Session: PMP Decision Router

Scope: authorized independent local experiment, no publication or Core change.
Baseline: main 2d9da5549d802c27b7a47293384d3f0d59b0ff13.
Branch: experiment/openai-decisions. Separate worktree preserves the previous
dirty experimental checkout.

Implemented: stdlib Decisions REST adapter, strict normalization, configurable
deterministic routing, ten pre-labelled fixtures, lexical baseline, bounded
benchmark, source hashes, derived PMP evidence/handoff and artifact recovery.
Hermes excluded because this independent baseline lacks capability evidence.

Local result: 57 baseline tests and 75 final tests pass; rules 10/10 on authored
cases, 60% fallback. Separate-process recovery works. Missing-key live runner
records all ten failures with zero calls and unavailable provider metrics.
No semantic/live-provider claim, fresh model-session claim, or spend is made.

Evidence and reproduction: experiments/openai-decisions/RESULTS.md and
experiments/openai-decisions/evidence/verification.md.

Blocker: OPENAI_API_KEY absent. Next action: human supplies it securely in the
process environment; execute the unchanged live benchmark and review results.
No next phase, push, merge or release authorized.
