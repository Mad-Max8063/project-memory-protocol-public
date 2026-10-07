# PMP Decision Router — technical evidence

Date: 2026-10-07. Scope: local experimental branch only.

## Baseline and provenance

The original checkout was on `experiment/jev-decision-layer` with existing
user changes. It was not switched, reset, staged, or committed. A separate
worktree was created from local `main` at
`2d9da5549d802c27b7a47293384d3f0d59b0ff13`; its new branch is
`experiment/openai-decisions`. No upstream freshness is implied by that
local baseline. No push, release, PR, merge, deploy, or plan change occurred.

Inspected Core/specification, root agent instructions/memory, all tracked
paths, adapters, evidence-backed-handoff profile, examples, tests and scripts.
The baseline is Markdown + Python stdlib, Core 0.2.2/profile 0.1.1. Existing
parser and memory validator are reused without changes. Earlier experimental
code is not imported. Hermes capability assumptions are intentionally absent.

Implementation history before these reports:

1. `2b37879` — scaffold + ten expected fixtures frozen before benchmark.
2. `e06a022` — documented transport and normalization.
3. `ec0efc7` — provider-independent deterministic routing policy.
4. `c60f81b` — benchmark and recoverable PMP replay.
5. `d971596` — 18 local contract/routing/recovery tests.

## Local checks

Baseline `python -m unittest discover -s tests`: 57 tests, OK.
With experiment: 75 tests, OK (18 added). New tests cover real PMP reading,
serialization, five typed questions and hidden benchmark labels, immutable
case expectations, invalid inputs/secrets/size, distributions/score/confidence,
refusals, routing boundaries, config, credential/call guard, cost normalization,
fixed endpoint/no redirects/no retries/sanitized HTTP errors, token usage,
handoff/evidence/next action recovery, independent-process artifact reading,
tampered inputs/route/output, missing-key benchmark, and credential scanning.
Mocked responses do not prove access to the provider or semantic accuracy.

Commands for independent verification from the experimental root:

```powershell
python -m unittest discover -s tests
python -m compileall -q experiments/openai-decisions tests/test_decisions_experiment.py
python scripts/validate_memory.py PROJECT_MEMORY.md
python scripts/validate_release_candidate.py (Get-Location).Path
python examples/chatgpt-codex-handoff/verify_demo.py
git diff --check
git diff main -- SPEC.md scripts adapters profiles README.md
```

The normative diff must be empty. Main must still resolve to the baseline.
Final local execution passed all commands above: 75 unit tests, compilation,
root memory validation, release metadata/link/size/secret gate, packaged demo
and whitespace check. The normative diff was empty and main retained the
baseline SHA. No CI execution was triggered.
The packaged existing demo verifies six executable checks. The release gate
checks metadata, relative links, file sizes and credential assignments.
The test runtime initially used an inaccessible sandbox TEMP directory;
setting TEMP/TMP to a writable task directory resolved existing test failures.
An explicit absolute root avoids this host's release-validator relative-path
issue. Core was not changed to address those environmental limitations.

## Recorded runs

- [Rules report](baseline/20261007T171454-rules-165e00c5/report.json):
  10 evaluated, 10 matching, fallback 6/10, local latency mean 0.0556 ms,
  zero API calls/tokens, provider statistics absent.
- [Blocked live report](blocked-live/20261007T171458-live-3dd0884c/report.json):
  10 missing-key failures, 0 evaluated, fallback 10/10, zero API calls/tokens.
  Exit 1 is intentional. Accuracy/confidence/provider latency are null,
  not simulated successes.
- [Real input replay](repository-replay/20261007T171503-rules-bb490fce/report.json):
  local rule selected human_review; source and derived state stored separately.

Recover the actual frozen result:

```powershell
python experiments/openai-decisions/run.py --recover experiments/openai-decisions/evidence/repository-replay/20261007T171503-rules-bb490fce/repository-replay
python experiments/openai-decisions/run.py --recover experiments/openai-decisions/evidence/baseline/20261007T171454-rules-165e00c5/excellent
```

Observed real-repository recovery: actor human_review, bounded review next
action, `input_integrity: verified`, `provider_evaluated: false`.
The fixture recovery yields codex and its original regression-test action.
Each case preserves exact source bytes and hashes plus question definitions,
normalized result or failure, deterministic route, thresholds, usage/cost
availability, timestamp, evidence and handoff. Scoped `.gitattributes` preserves
frozen evidence bytes across Git platforms. Hashes do not prove identity,
session freshness, or defend against rewriting the entire evidence chain.

## Live blocker and cost

Only the presence of OPENAI_API_KEY was inspected; its value was not read or
logged. It is absent. No authenticated API call was attempted, and no account
access, quota, semantic Decisions result, provider latency, or invoice is
verified. Observed incremental API cost is zero because no calls occurred.
The estimate configuration follows the official input-only Decisions base
rate checked on 2026-10-07; premiums may apply to a subsequent live run.

One human action: securely configure the process API key with access/quota.
Then: `python experiments/openai-decisions/run.py --mode live`.
Do not change the frozen labels after seeing responses. Review every error,
unexpected route, refusal, false positive/negative and confidence distribution
before calibration or another phase. The current experiment is partially
verified, not a demonstrated improvement over rules.
