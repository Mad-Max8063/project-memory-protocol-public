# Observed results — 2026-10-07

## Latest continuation

The later stored live run attempted ten requests and returned ten HTTP 429
errors: no valid Decisions evaluation, no measured provider accuracy or
confidence, and unknown tokens/cost. The missing-key baseline below is
historical, not the current blocker. Current local checks still pass.
See [continuation verification](evidence/continuation-verification.md).

## Scope

Local baseline source: `main` at
`2d9da5549d802c27b7a47293384d3f0d59b0ff13`.
Experimental branch: `experiment/openai-decisions`.
Runs below record implementation revision
`d971596686b1dcab6f81c5cec09a79740f1f7428`.
No public push, CI, live API evaluation, or downstream agent execution occurred.

## Benchmark

| Case | Expected | Rules selected | Match | Live selected | Live error |
|---|---|---|---|---|---|
| excellent | codex | codex | yes | human_review | missing_api_key |
| incomplete-context | human_review | human_review | yes | human_review | missing_api_key |
| insufficient-evidence | human_review | human_review | yes | human_review | missing_api_key |
| clear-contradiction | human_review | human_review | yes | human_review | missing_api_key |
| implementation | codex | codex | yes | human_review | missing_api_key |
| analysis-review | claude | claude | yes | human_review | missing_api_key |
| ambiguous | human_review | human_review | yes | human_review | missing_api_key |
| human-risk | human_review | human_review | yes | human_review | missing_api_key |
| unknown-hermes | human_review | human_review | yes | human_review | missing_api_key |
| usable-review | claude | claude | yes | human_review | missing_api_key |

| Metric | Rules baseline | Live blocked |
|---|---|---|
| Successful evaluations | 10 | 0 |
| Provider evaluations | 0 | 0 |
| Routing accuracy | 100% (10 authored cases) | unavailable; denominator 0 |
| Fallback rate | 60% | 100% (credential fallback, not model judgment) |
| Mean actor confidence | unavailable | unavailable |
| Mean local evaluation latency | 0.0556 ms | 0.0186 ms |
| Mean provider latency | unavailable | unavailable |
| Calls attempted | 0 | 0 |
| Tokens | 0 | 0 |
| Estimated API cost | USD 0 | USD 0 |
| Actual invoice cost | not queried | not queried |
| Predicate false positives/negatives | not evaluated | not evaluated |

Latency excludes file persistence and is not an API performance measurement.
Live fallback matches on six expected-human cases are **not** counted as
model accuracy. Predicates, score, probabilities, confidence, semantic
quality, and provider errors remain operationally untested.

Complete per-case records:

- [Rules JSON](evidence/baseline/20261007T171454-rules-165e00c5/report.json)
- [Rules human report](evidence/baseline/20261007T171454-rules-165e00c5/report.md)
- [Blocked live JSON](evidence/blocked-live/20261007T171458-live-3dd0884c/report.json)
- [Blocked live human report](evidence/blocked-live/20261007T171458-live-3dd0884c/report.md)

## PMP replay

The real root PMP memory from the stable baseline was read without mutation;
the lexical rules selected `human_review` due to an authority-sensitive next
action. Frozen source, derived Core-valid memory, handoff and decision:

- [Original input](evidence/repository-replay/20261007T171503-rules-bb490fce/repository-replay/INPUT.md)
- [Decision evidence](evidence/repository-replay/20261007T171503-rules-bb490fce/repository-replay/decision.json)
- [Resulting PMP memory](evidence/repository-replay/20261007T171503-rules-bb490fce/repository-replay/PROJECT_MEMORY.md)
- [Handoff](evidence/repository-replay/20261007T171503-rules-bb490fce/repository-replay/HANDOFF.md)

Recovery ran in a separate process and returned human_review, its bounded
next action, verified input integrity, and `provider_evaluated: false`.
This is real artifact recovery, not fresh Codex model-session validation.
Old release/remote claims in the frozen baseline are historical recorded
claims, not external facts reverified during this experiment.

## Tests and blockers

Existing baseline: 57 unit tests passed. Current suite: **75 tests passed**,
including 18 new experiment tests and mocked API contract/failure paths.
The packaged handoff demo and Core/release gates are separately checked in
[verification evidence](evidence/verification.md).

HISTORICAL BLOCKER: no OPENAI_API_KEY in the original invoking environment.
CURRENT BLOCKER: ten attempted requests returned HTTP 429; available API
quota/access must be confirmed before an authorized bounded retry.
ALREADY DONE: adapter, normalization, routing, immutable expected labels,
local benchmark, failure benchmark, PMP recording/recovery, tests and docs.
ONE HUMAN ACTION: confirm available quota and authorize a bounded retry,
using a securely configured process credential.
EXACT NEXT COMMAND:

```powershell
python experiments/openai-decisions/run.py --mode live
```

Conclusion: **partial technical verification**. The live evaluation and its
comparison to rules must happen before judging the hypothesis.
