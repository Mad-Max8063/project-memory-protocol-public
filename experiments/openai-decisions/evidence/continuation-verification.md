# Local continuation verification

> Historical checkpoint, 2026-10-07. Its next action is superseded by the
> authorized [2026-10-20 offline closeout](closeout-20261020/README.md).
> The previously ignored original HTTP 429 reports are now preserved
> [here](blocked-live/20261007T231351-live-4f3f112d/report.json), byte-for-byte.
> Historical paths below identify their original location; complete runtime
> files were moved to the verified external laboratory backup, not deleted.

Experimental; no Core change, publication, purchase, or live API invocation
in this continuation. Host date: 2026-10-07 America/Buenos_Aires; generated
run IDs use UTC 2026-10-08. Starting revision:
`8db6ecb947e37b157c70b7965ff00da0dfd3fbee`.

## Actual earlier live attempt

Inspected ignored local report:
`runs/20261007T231351-live-4f3f112d/report.json`.
SHA256:
`165be9fa0fe555a0ebfb662770d1a9c4d3b04139f1127b7595d5b86610db5a34`.

- Ten calls attempted; ten `http_429` errors; zero valid evaluations.
- Error rate and fallback rate: 100%; accuracy/confidence unavailable.
- Mean HTTP-attempt latency: 1134.2679 ms, not successful inference latency.
- Tokens, estimated cost and actual billed cost: unknown, not zero.
- HTTP error body/headers were not saved. Do not infer the exact cause,
  model access, or successful authentication from this status alone.
- The report is local and ignored, not published evidence. This document
  preserves observed metrics and its digest, not the complete raw run.

The human reported a zero-credit billing screen and a submitted funding
application acknowledgement. Neither verifies current quota or grant approval.

## Local verification

Commands from the experimental repository root:

```powershell
python -m unittest discover -s tests
python examples/chatgpt-codex-handoff/verify_demo.py
python experiments/openai-decisions/run.py --mode rules
python experiments/openai-decisions/run.py --mode rules --memory PROJECT_MEMORY.md
```

- 75 unit tests passed. Provider transport tests are mocked.
- Packaged demo verified, including six executable checks.
- Rules run `20261008T000648-rules-ecf777e3`: 10/10 authored fixture routes,
  60% fallback, zero calls/tokens, estimated API cost USD 0. This is an
  in-sample smoke test, not provider quality or generalization evidence.
- A first test invocation failed on an excessively long Windows temporary
  path. Using a shorter writable TEMP/TMP fixed it without changing code.
- Python emitted a runtime-location warning but completed the passing suite.

- Separate-process recovery of
  `20261008T000705-rules-ecccc5d3/repository-replay` passed: input integrity
  verified, `human_review`, explicit next action, `provider_evaluated: false`.
- Corrected root memory passed the Core validator; `git diff --check` passed.
- The release gate on the working checkout failed on eight relative links
  in the ignored runtime replay. Input copies preserve repository-relative
  links by design; byte/hash recovery passes but copied Markdown links are
  not portable outside their original root. This is a documented limitation.
  The gate is checked separately on a clean versioned snapshot, excluding
  ignored runs. No validator or copied input is altered to conceal the issue.

No fresh model session or automatic downstream actor is claimed.

## Next action

Keep local testing available. Only after available API quota is confirmed and
the human authorizes a bounded retry, run the unchanged live benchmark with
a securely configured credential. Do not buy credits, publish this branch,
modify fixtures/thresholds, or start another phase automatically.
