# Decisions — final offline handoff, 2026-10-20

## Decision and exact state

Close the **reproducible offline mechanics**. The provider-quality hypothesis
remains **INCONCLUSIVE**. This is a local technical closeout, not a successful
live Decisions or Codex/Hermes/Claude task-completion result.

- Branch: `experiment/openai-decisions`.
- Verification source commit: `784e259a9d5f1c26b24cb0f29bff6c978171d334`.
- Baseline: `2d9da5549d802c27b7a47293384d3f0d59b0ff13`.
- The 19-file scope was reviewed; Max explicitly authorized its local commit.
  Obtain the resulting commit SHA and working-tree status from Git.
- Current gate results: [final-checks.json](final-checks.json).
- Local changes only; zero provider calls, new dependencies or remote writes.

```text
PMP state + attached handoff/evidence
  -> local lexical rules / optional Decisions adapter
  -> deterministic advisory route (codex | claude | human_review)
  -> decision.json + derived PMP + handoff
  -> separate Python recovery process
```

The route does not invoke the named actor. Hermes remains excluded by this
independent experiment's original capability contract. Its archived multi-agent
replay is a separate track; success there does not establish success here.

## Reproduce, without API use

From this repository root, using Python 3.10+ and Git. Use a short writable
TEMP/TMP on Windows if needed. No SDK, model, login or API credential is required.
Every new run goes outside the checkout so the unchanged release scanner does
not treat copied repository-relative links as new release documents.

```powershell
$repo = (Get-Location).Path
$out = Join-Path ([System.IO.Path]::GetTempPath()) ('pmp-decisions-' + [guid]::NewGuid().ToString('N'))
python -B -m unittest discover -s tests
python -B scripts/validate_memory.py PROJECT_MEMORY.md
python -B scripts/validate_release_candidate.py $repo
python -B examples/chatgpt-codex-handoff/verify_demo.py
$rules = python -B experiments/openai-decisions/run.py --mode rules --out $out | ConvertFrom-Json
if ($LASTEXITCODE -ne 0) { throw 'Rules reproduction failed' }
$report = Get-Content -LiteralPath (Join-Path $rules.output 'report.json') -Raw | ConvertFrom-Json
foreach ($case in $report.cases) {
    python -B experiments/openai-decisions/run.py --recover (Join-Path $rules.output $case.id)
    if ($LASTEXITCODE -ne 0) { throw 'Fixture recovery failed' }
}
python -B experiments/openai-decisions/run.py --recover experiments/openai-decisions/evidence/repository-replay/20261007T171503-rules-bb490fce/repository-replay
$current = python -B experiments/openai-decisions/run.py --mode rules --memory PROJECT_MEMORY.md --out $out | ConvertFrom-Json
if ($LASTEXITCODE -ne 0) { throw 'Current-memory reproduction failed' }
python -B experiments/openai-decisions/run.py --recover (Join-Path $current.output 'repository-replay')
git diff --check
```

Expected: 75 tests pass; Core/release/demo gates pass; ten expected routes
match; six human fallbacks; recoveries report input_integrity verified and
provider_evaluated false. The final canonical-memory action requires human
approval. Timestamps, output IDs and timings vary; fixture/config/input hashes,
routes and bounded actions are the reproducible comparison, not byte equality
of entire new reports. Do not execute live mode for this closeout.

## A. Was the experiment reproducible?

**Yes, for local routing and artifact recovery.** Ten original fixture inputs,
configuration and routes match the frozen baseline; each was recovered in a
separate Python process. The frozen real-repository input and current canonical
memory were also recovered. [Reproduction](reproduction.json),
[exact commands/results](reproduction-commands.json), and
[final-memory recovery](final-memory-recovery.json) delimit the checkpoints.
This is not independent model-session or cross-agent task recovery.

## B. What did it demonstrate about PMP?

The implementation reads the existing eight-section canonical state, records
an advisory decision and its reasons, preserves input references/hashes and
produces Core-valid state with one bounded action. A separate process can
recompute the route and detect the input/route/output tampering tested by the
existing suite. Decisions transport, policy and project state remain separate.
[Reproduction](reproduction.json), [tests](final-checks.json), and the original
[repository artifact](../repository-replay/20261007T171503-rules-bb490fce/repository-replay/decision.json)
support these claims. Hashes are not signatures or semantic-truth checks.

## C. What did it NOT demonstrate?

No successful live Decisions evaluation, provider accuracy, calibrated
confidence, threshold generalization, real downstream Codex/Claude/Hermes
execution, fresh model session, private-memory independence, hidden identity,
time/token savings or superiority over native agent memory was measured.
The 10/10 result is authored-fixture/in-sample evidence only. Mocked transport
tests establish local handling, not current API compatibility or account access.

## D. What does PMP add beyond native agent capabilities?

The observed contribution is an explicit, versionable and inspectable project
state/evidence/next-action contract that the local reader can consume without
loading an agent's private memory, SDK or provider. It specifies what should
be carried and checked across tools. Agents can already read/write files;
this experiment did not compare native memory/export mechanisms or establish
that PMP is better, necessary or sufficient for real cross-agent continuation.

## E. Evidence for important claims

| Claim | Evidence and boundary |
| --- | --- |
| Same ten authored routes | [reproduction](reproduction.json): per-case expected/observed, input/config hashes, 60% fallback |
| Process recovery and current action | [commands](reproduction-commands.json), [final memory](final-memory-recovery.json); Python processes, not models |
| Tests and release safety | [final gates](final-checks.json); existing 75 tests and packaged six-test demo |
| Live evaluation unavailable | [original HTTP 429 report](../blocked-live/20261007T231351-live-4f3f112d/report.json), [byte import receipt](historical-import.json) |
| Initial working failure was preserved | [initial checks](initial-checks.json): 74/75 and eight ignored-run links |
| No lost runtime files | [preservation](preservation-summary.json): 295 file hashes checked in ZIP and moved tree; complete backup remains local |
| Core/Hermes/Cloudflare unchanged | [isolation](isolation.json): source-file comparisons and protected-checkout observations |
| Local publication materials exist | [materials](publication-materials.json): names, sizes, hashes, image dimensions and qualified references |

## F. Blockers, contradictions and limits

1. The original working checkout failed a release test although a clean snapshot
   passed. Eight links in ignored copied memory caused the difference. Verified
   preservation outside the checkout resolves the current gate; the validator
   and source inputs were not weakened or rewritten.
2. Missing credentials and ten HTTP 429 responses describe different runs.
   Both original reports remain. HTTP status alone does not establish exact
   quota/rate-limit/authentication/model-access cause. Error bodies were not saved.
3. Historical provider tokens and costs remain unknown; zero valid evaluations
   is not zero billing. This closeout makes zero new provider calls.
4. Relative links copied from canonical memory are not a complete portable
   dependency graph. Hash recovery can pass while those links need the original
   layout. External runtime outputs and this limitation remain visible. Human
   fallback uses a generic review wrapper: the exact original task stays in
   INPUT.md. Recovery verifies that wrapper, not semantic completeness.
5. Hermes capability is deliberately excluded here. Its separate archived
   chain must not be presented as downstream execution of a Decisions route.
6. The local Hermes checkout is clean at c974baf015b58e867e5fccb335a3c5df67d75089;
   the read-only remote observation was 7cf5533276740a34e6f5f36d75258f17aaa705cc.
   The old synchronized note is historical. No fetch, checkout, update or
   synchronization was performed; no Hermes action is needed for this closeout.
7. Fixture labels and lexical rules were authored with scenario knowledge;
   confidence thresholds are uncalibrated. No held-out or native-memory comparison.
8. The verification source pin identifies original code/inputs; the resulting
   closeout commit identifies the consolidated documentation/evidence.
   [File manifest](manifest.json) hashes frozen evidence as raw bytes and
   other changed Markdown with LF-normalized line endings, so Windows
   autocrlf does not invalidate documentation hashes. Its policy and LF/CRLF
   equivalence check are recorded explicitly. No external CI,
   third-party review or private-context attestation is implied.

There is no remaining local-mechanics blocker if the final recorded gates pass.
Live provider quality remains unverified and outside the authorized USD 0 scope.

## G. Is the repository ready to synchronize/publish?

The 19-file scope passed local review and has explicit human authority for a
local documentation/evidence commit after the final gates. Its resulting SHA
and current clean/staged state must be read from Git. No remote mutation or
CI dispatch is authorized. [Final checks](final-checks.json) and
[change inventory](changes.json) retain their explicitly labeled pre-commit
checkpoint fields; they are not a claim about Git state after the commit.

The saved social draft and wide image describe the separate archived Hermes
replay. Two X URLs were already human-reported in the saved materials; do not
invent another URL or mark them missing. Public contents/visibility and which
URL corresponds to the article are unverified. Record a confirmed mapping only
when supplied later. No external post, article or image was modified.

## One recommended next action

Human reviewer: inspect the resulting local Decisions closeout commit and
decide whether to grant approval for a separate external synchronization or
publication step. No remote action is authorized by this next action.
