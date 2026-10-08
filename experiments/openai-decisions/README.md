# PMP Decision Router

Experimental, non-normative adapter. PMP Core remains **0.2.2**. No agent
execution, provider SDK, service, deployment, or integration with another
experiment is required. Current result: **local mechanics verified; live
Decisions evaluation blocked after ten HTTP 429 responses**. See the latest
[continuation verification](evidence/continuation-verification.md); older
missing-key records below remain historical evidence.

## Hypothesis and integration

PMP transports operational state; Decisions evaluates that evidence;
a local deterministic policy produces an advisory route. Its evidence and
handoff return to PMP. This does not establish that routing improves outcomes.

The stable repository uses Python standard-library validators and Markdown,
not an executable MCP server or npm application. The adapter reuses
`scripts/markdown_sections.py` and `scripts/validate_memory.py`; there is no
Core schema or validator change. Actor and handoff descriptions are optional
artifacts rather than new mandatory Core fields.

```mermaid
flowchart TD
    State[PMP State] --> Adapter[Decision Adapter]
    Adapter --> Provider[OpenAI Decisions]
    Provider --> Normalized[Normalized Result]
    Normalized --> Policy[PMP Routing Policy]
    Policy --> Codex
    Policy --> Claude
    Policy -. excluded pending independent capability evidence .-> Hermes
    Policy --> Human[Human Review]
    Codex --> Evidence[PMP Evidence / Handoff]
    Claude --> Evidence
    Hermes -.-> Evidence
    Human --> Evidence
```

The lower edges show potential continuation, **not execution observed in
this MVP**. `adapter.py` handles transport/normalization; `policy.py` owns
routing; `run.py` records the replay and benchmark. Cloudflare, Hermes/Argon,
Jev, and Vercel AI Gateway are not imported or modified.

## Installation and local execution

From the root of branch `experiment/openai-decisions`, use Python 3.10+
with no pip/npm installation:

```powershell
python experiments/openai-decisions/run.py --mode rules
python experiments/openai-decisions/run.py --mode rules --memory PROJECT_MEMORY.md
python -m unittest discover -s tests
python scripts/validate_memory.py PROJECT_MEMORY.md
python examples/chatgpt-codex-handoff/verify_demo.py
python scripts/validate_release_candidate.py (Get-Location).Path
```

Each run prints its output directory. Results default to ignored `runs/`.
The canonical source is read-only; each run owns a separate result directory.
Existing files cannot be silently overwritten. There is no automatic update
of root memory: a Writer reviews and adopts the advisory result deliberately.

For a real handoff and attached evidence:

```powershell
python experiments/openai-decisions/run.py --mode rules --memory PROJECT_MEMORY.md --handoff PATH_TO_HANDOFF.md --evidence PATH_TO_EVIDENCE.txt
python experiments/openai-decisions/run.py --recover PATH_TO_RUN_CASE_DIRECTORY
```

Recovery checks Core validity, exact input/handoff/evidence hashes, recomputes
the route, and compares the generated memory. A separate Python process
can recover the actor and next action without conversation history. That
proves artifact recovery, not a fresh model session or successful actor task.
Hashes detect accidental changes; they are not signatures against a party
able to rewrite both inputs and records.

## Decisions access and secrets

Official sources reviewed on 2026-10-07:

- [Decisions guide](https://developers.openai.com/api/docs/guides/decisions)
- [Create API contract](https://developers.openai.com/api/reference/resources/decisions/methods/create)

The documented beta uses `POST /v1/decisions` with `gpt-6-luna`.
Five typed questions share only the selected memory, handoff, and evidence:
three predicates, one ordinal score, and one choice. The complete typed
contract is implemented and locally tested; account access is not verified.

Set `OPENAI_API_KEY` in the invoking process environment using your normal
secret management. Never paste it into chat, source, reports, command-line
arguments, or Git. `.env.example` contains no value, and `.env` is ignored;
the program intentionally does not load an env file. Credentials are used
only in the fixed HTTPS endpoint's Authorization header. Redirects are
disabled. HTTP error bodies/headers are not logged.

```powershell
# After securely setting the process environment variable:
python experiments/openai-decisions/run.py --mode live
python experiments/openai-decisions/run.py --mode live --memory PROJECT_MEMORY.md --handoff PATH_TO_HANDOFF.md --evidence PATH_TO_EVIDENCE.txt
```

No credential causes exit 1, `missing_api_key`, human review, and **zero
network calls**. HTTP errors, timeout, malformed distributions, mismatched
model, or any refusal likewise fail closed; other successful questions in a
refused response do not permit routing. Refusal names and valid usage remain
recorded. No retries or multi-provider fallbacks are implemented.

Input is capped at 100 KB combined, and obvious credential patterns are
rejected using the Core detector plus an API-key-pattern check. This is not
a comprehensive secret scanner: inspect selected artifacts before sending.
Linked evidence is not automatically fetched or trusted. Attach the relevant
observable contents; the model cannot independently execute tests or verify
remote Git links. Documents can contain prompt injection despite instructions
to treat them as untrusted evidence.

## Roles and thresholds

Roles are functional proposals, not verified performance advantages:

- `codex`: bounded code implementation/debugging/inspection/tests.
- `claude`: broad analysis/review/critique/synthesis.
- `human_review`: consequential risk, unknown capability, or critical gaps.

Hermes is excluded: this independent stable baseline contains no suitable
capability evidence. No assumptions are imported from previous experiments.

`config.json` centralizes all thresholds, role descriptions, price, timeout,
and call limit. They are **experimental and uncalibrated**:

| Condition | Advisory route |
|---|---|
| contradiction probability >= 0.70 | human_review |
| context probability < 0.70 | human_review |
| evidence probability < 0.70 | human_review |
| actor confidence < 0.65 | human_review |
| failure/refusal/unsupported actor | human_review |
| none of the above | selected choice |

All applicable fallback reasons are retained. Score is reported but does not
add an undocumented routing threshold. Choice confidence is preserved as
returned, not manufactured from the winning probability. The normalized
ordinal score uses levels 0/1/2, retains its distribution and weighted score,
and names the modal level for the quality comparison.

## Fixtures and benchmark

Ten synthetic fixtures and author-defined expected labels were frozen in
commit `2b37879` before any benchmark. They cover excellent/incomplete state,
insufficient evidence, contradiction, implementation, review, ambiguity,
human authority, unknown Hermes capability, and a usable bounded review.
Labels are not independent human-reviewed ground truth. Fixture command
outputs are authored examples, not claims that those commands ran.

`report.json` contains full questions, labels, probabilities/confidence when
available, predicate and quality matches, thresholds, route/fallback,
latency, usage, costs, errors/refusals, input hashes, fixture/config hashes,
and source commit. `report.md` includes each case and the global metrics.
Provider accuracy excludes failed evaluations and explicitly records its
denominator and overall error rate. Failed cases are not hidden.

`--mode rules` is a deliberately weak lexical comparator, not a simulated
LLM. It reports no probabilities, confidence, or predicate accuracy.
Its 10/10 result is unsurprising on these small authored examples and is
not evidence of generalization. No fixtures were adjusted after execution.
The rules were authored with knowledge of these scenarios; this is an
in-sample smoke comparison, not an independent generalization estimate.

See [RESULTS.md](RESULTS.md) for the complete observed benchmark and
[evidence/verification.md](evidence/verification.md) for reproducible proof.
The live comparison remains unavailable; claims that Decisions is better
than rules would be premature.

## Costs and limits

Local runs and mocked contract tests made no paid API calls. Observed
incremental API cost: USD 0; the runner has no billing-invoice access.
The documented Decisions base rate is USD 0.10 / 1M **input** tokens, with
regional/long-context premiums possible; output is uncharged for this
endpoint. Estimates use configurable input price and actual returned usage,
not character-based token guesses. Actual billed cost remains null.
For illustration, 50,000 input tokens at the base rate would cost USD 0.005;
that is not this experiment's measured token use.

Each invocation allows at most ten calls, timeout 30 seconds per call,
100 KB source input per case, and zero automatic retries. These are bounded
execution limits, **not a hard billing cap**. No plan or credits are purchased.
Repeated manual runs can still incur usage. Review account spending controls
before a live benchmark. The beta contract/pricing may change.

## Cleanup and next action

No cloud resources are created. To clean a run, remove only its printed
directory after retaining needed evidence. Do not delete the repository or
the committed `evidence/` snapshot. No cleanup is performed automatically.

One human action remains: confirm available API quota and authorize a bounded
live retry. Securely supply an API key in the invoking process, then run the
live command above, retain its output, and compare unchanged fixtures against
the frozen rules baseline. Do not calibrate thresholds on these same cases
or start a multi-agent/Jev/Gateway phase before reviewing the results.

On this host sandbox, TEMP/TMP initially pointed outside the allowed
workspace. Existing tempfile tests failed until a writable task directory was
set in the test process. Use a writable TEMP/TMP if that restriction applies.
The release validator requires an explicit absolute repository path on this
host. Neither environmental issue was fixed by changing Core code.
