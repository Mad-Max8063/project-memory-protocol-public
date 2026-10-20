# Decisions closeout — 2026-10-20

## Decision and status

**Offline mechanics reproduced; provider quality inconclusive.** The final
working-tree gates and readiness decision are in the
[closeout handoff](evidence/closeout-20261020/README.md).
Verification source pin: `784e259a9d5f1c26b24cb0f29bff6c978171d334`.
The sealed receipts describe the verification checkpoint before its commit
and subsequent publication. For current branch/publication state, authority
and next action, read [canonical memory](../../PROJECT_MEMORY.md) and verify
Git refs. Historical pre-commit fields do not describe later lifecycle state.

Actual flow: PMP files -> local lexical rules (or optional Decisions adapter)
-> deterministic advisory policy -> derived PMP/decision/handoff artifacts.
No Codex, Claude or Hermes task execution follows these routes in this experiment.
Hermes remains excluded by the original independent capability contract.

## Results and chronology

| Checkpoint | Expected | Observed | Evidence |
| --- | --- | --- | --- |
| Frozen authored rules | Ten specified routes | 10/10; 60% fallback; no provider result | [baseline](evidence/baseline/20261007T171454-rules-165e00c5/report.json) |
| Original missing-key mode | Human fallback without transport | Ten failures, zero calls | [original record](evidence/blocked-live/20261007T171458-live-3dd0884c/report.json) |
| Later real API attempt | Normalized evaluations if accepted | Ten HTTP 429 errors; zero valid evaluations | [original imported report](evidence/blocked-live/20261007T231351-live-4f3f112d/report.json) |
| 2026-10-20 rules reproduction | Same inputs, configuration and routes | 10/10 unchanged; ten separate-process recoveries | [reproduction](evidence/closeout-20261020/reproduction.json) |
| Repository recovery | Recover actor, evidence and bounded next action | Integrity verified; no provider evaluation | [commands/results](evidence/closeout-20261020/reproduction-commands.json) |
| Initial working-tree suite | 75 passing tests | 74 pass, one release-test failure from eight ignored-run links | [retained failure](evidence/closeout-20261020/initial-checks.json) |
| Final working tree | All existing gates pass | Exact counts and exits recorded after preservation | [final checks](evidence/closeout-20261020/final-checks.json) |

The HTTP 429 report matches SHA-256
`165be9fa0fe555a0ebfb662770d1a9c4d3b04139f1127b7595d5b86610db5a34`.
Its input hashes match the already committed ten fixtures. Error bodies were
not retained, so authentication, quota exhaustion, rate limiting and model
access cannot be distinguished from this record. Tokens and costs are null,
not zero. No new live attempt occurred during this closeout.

The final local rules measurement has zero calls/tokens and no estimated API
usage cost; actual invoice access is unavailable. Timings describe this host's
local execution only. The ten authored labels and lexical rules are an
in-sample smoke test, not provider accuracy or a generalization estimate.

## Tests, preservation and limitations

All 75 existing tests are retained unchanged: 57 baseline and 18 experiment
tests. Provider responses in contract tests are mocked. The initial failure
was isolated to ignored copied Markdown links; source code was not repaired
or weakened. All 295 ignored run files were archived and hash-verified, then
moved outside the checkout. Complete old/fresh runtime directories remain local;
only original historical reports and concise verification receipts are added
to versioned-scope evidence. No historic fixture or report was rewritten.

PMP preserves inspectable state, decision reasons, evidence references and
one explicit next action. Artifact reading works without model/provider SDKs.
This does not prove fresh-model recovery, multi-agent task completion, hidden
identity, semantic truth, native-memory superiority, savings or calibrated
confidence. Copied relative links still require the original dependency layout.

Recovery checks selected input hashes, the route and derived canonical
memory; it does not check generated `HANDOFF.md` or authenticate the full
decision record's provenance/billing metadata. Tampering with only that
handoff or unchecked metadata can still return `input_integrity: verified`.
Rules retain/hash the previous handoff without using its contents to route.
See the [precise recovery contract](README.md#recovery-contract-and-excluded-artifacts).
These are documented implementation limits, not repaired code or newly
claimed integrity guarantees.

## Current state and next action

Use [canonical memory](../../PROJECT_MEMORY.md). This result document
records experimental observations, not a pending publication instruction.
