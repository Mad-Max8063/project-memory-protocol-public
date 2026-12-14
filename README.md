# Project Memory Protocol (PMP)

**Portable project memory for humans and AI coding agents.**

Keep project decisions, verification results, constraints, and next actions in Git
so another developer or AI agent can continue the work.

PMP is an open-source, model-agnostic convention for maintaining explicit
operational state across development tools and sessions. A single versioned
Markdown file, `PROJECT_MEMORY.md`, gives participants a shared place to
inspect and update project state.

Current **stable protocol line: Core `0.2.2`; Evidence-backed Handoff profile `0.1.1`** (optional profile) · [MIT license](LICENSE)

[Quick start](#quick-start) · [Specification](SPEC.md) · [Public evidence](#public-examples-and-interoperability-evidence) · [Versions](#versions-and-evidence-provenance) · [Limits](#design-boundaries) · [Roadmap](ROADMAP.md)

## Public examples and interoperability evidence

- [Packaged example](examples/chatgpt-codex-handoff/README.md) — inspect before and after fixtures and six deterministic tests for `slugify`.
- [ChatGPT → Codex → ChatGPT replay](https://github.com/Mad-Max8063/pmp-public-replay-01) — trace a decision through implementation and review in four commits.
- [Historical GitHub Actions run](https://github.com/Mad-Max8063/pmp-public-replay-01/actions/runs/32791128976) — seven acceptance tests passed at the replay's final revision.
- [PMP Handoff Bridge](https://github.com/Mad-Max8063/pmp-handoff-bridge) — compare selected files with a portable package in Hermes Agent.
- [Hermes Agent PR #153689](https://github.com/NousResearch/hermes-agent/pull/153689) — upstream inclusion of the community catalog entry.

## Why project memory matters

An instruction file such as `AGENTS.md` can explain how to run tests.
A new contributor also needs to know which revision was tested, what remains
blocked and who can authorize the next step. PMP keeps those answers together
and links to the underlying commits, issues, runbooks and session records.

## How it works

- **START** — Read repository instructions, canonical memory and relevant evidence.
  Check the branch, revision, working tree and external state when they matter.
- **DURING** — Respect the authorized scope and explicit exclusions. Distinguish
  `[VERIFIED]` observations from `[DOCUMENTED]` claims and `[ASSUMED]` hypotheses.
  Collect evidence for decisions without logging every implementation detail.
- **END** — When operational state changes, an authorized Writer verifies the
  change, updates memory and evidence, and records the next action or states
  that none is selected. Keep mutually dependent memory and handoff evidence
  in one commit. Use a session record when historical detail helps.

Resolve conflicts in descending order of authority. Start with the latest
explicit instruction from the authorized human, then current verified technical
evidence, canonical memory, current specialized documentation, historical
session records and handoffs, and finally private model memory or conversational
recollection. Verify same-level conflicts or escalate them to the human authority.

## Quick start

1. Copy the [memory template](templates/PROJECT_MEMORY.md) to `PROJECT_MEMORY.md` in your repository root.
2. Identify the decision owner. Record current decisions, constraints, evidence and one next action.
3. Merge a snippet from [adapters](adapters/) into your agent instructions. If you choose another canonical path, point every adapter and relevant instruction to that same file.
4. Review for sensitive data, commit the memory and adapter, and use the session steps above.

## Protocol conformance

The [stable specification](SPEC.md) defines three roles.

- A **Reader** follows START and source precedence and respects constraints.
- A **Writer** also maintains canonical memory when operational state changes.
- An **Adapter** makes the protocol discoverable in a tool's instruction surface without duplicating project state.

## Evidence-backed Handoff

The [optional profile](profiles/evidence-backed-handoff/PROFILE.md) adds authority
records, persisted external verification, artifact metadata, separation of claims
and asynchronous evidence closure. Core works independently of this profile.

## Validation and reproducibility

Use Python 3 without third-party packages. The first command checks memory
structure. The remaining commands check the packaged handoff.

```bash
python scripts/validate_memory.py PROJECT_MEMORY.md
python scripts/validate_memory.py examples/chatgpt-codex-handoff/fixtures/before/PROJECT_MEMORY.md
python scripts/validate_memory.py examples/chatgpt-codex-handoff/fixtures/after/PROJECT_MEMORY.md
python examples/chatgpt-codex-handoff/verify_demo.py
```

The [CI workflow](.github/workflows/verify.yml) also checks compilation, profile
templates, release consistency and the intentionally incomplete seed. For a
blind live trial, follow the [runbook](examples/chatgpt-codex-handoff/LIVE_DEMO_RUNBOOK.md)
in a disposable repository built from the seed alone. This distribution
contains the completed answers.

## Public ChatGPT–Codex replay

Follow the [human baseline](https://github.com/Mad-Max8063/pmp-public-replay-01/commit/69573d2350327400d4c894ffd253beb10644174a),
[ChatGPT decision](https://github.com/Mad-Max8063/pmp-public-replay-01/commit/4d35d087eb8dd32e33b81754ff497e5adc8957ff),
[Codex implementation](https://github.com/Mad-Max8063/pmp-public-replay-01/commit/7cf171277fd33f7e7d24207b356cbb3210132f5c)
and [ChatGPT verification](https://github.com/Mad-Max8063/pmp-public-replay-01/commit/a4e6469a4257f32809b9405946b07fd2ef3e8416).
The final run recorded `REPLAY STAGE VERIFIED: chatgpt-verification`.
The history shows how repository state carried a decision between stages.
Repeating the live sessions requires separate evidence of isolation.

## Experimental Hermes Agent implementation

The bridge checks package integrity and workspace agreement separately.
A receiver can record discrepancies even when a package is intact. Hermes
catalog inclusion covers the submitted entry. It conveys no security
certification or measure of adoption. Core requires no Hermes installation.

## Versions and evidence provenance

| Component | Version or basis | Scope |
| --- | --- | --- |
| Core | `0.2.2` | Stable Reader, Writer and Adapter contract |
| Evidence-backed Handoff | `0.1.1` | Stable optional profile |
| `slugify` | PMP `0.1.1` | Historical compatibility fixture |
| `normalize_status` | Core `0.2.1` | Separate public replay |
| Handoff Bridge | Plugin `0.1.0` | Experimental transport with a PMP `0.2.2` snapshot |
| Capability-Aware Handoff | Unversioned | Exploratory proposal |

Core `0.2.2` hardens Markdown section validation while preserving `0.2.1`
role behavior. See the [upgrade guide](docs/UPGRADING_0.2.1_TO_0.2.2.md), [release notes](docs/RELEASE_NOTES_0.2.2.md) and
[release v0.2.2](https://github.com/Mad-Max8063/project-memory-protocol-public/releases/tag/v0.2.2).
[Canonical memory](PROJECT_MEMORY.md) tracks repository lifecycle state,
including tags, releases, publication, deployment and visibility.

## Design boundaries

Git provides transport and history. PMP defines no hosted service, database,
vector store, agent framework or hidden-memory synchronization. Structural
checks cannot establish truth or authority. Git authorship alone cannot
prove participant identity, private reasoning or session freshness.

## Repository contents

- [Templates](templates/) and [adapters](adapters/) for AGENTS.md, Claude, Gemini and ChatGPT
- [Examples](examples/), [validators](scripts/), [tests](tests/) and [profiles](profiles/)
- [Documentation](docs/), [demo script](docs/DEMO_SCRIPT.md) and [changelog](CHANGELOG.md)

## Exploratory work

[Capability-Aware Handoff](docs/proposals/CAPABILITY_AWARE_HANDOFF.md)
explores transferring bounded work between environments with different
capabilities while preserving artifact and authority boundaries. It is
non-normative and leaves Core and the stable profile unchanged.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Reproduction reports are most useful
when they include the exact revision, environment, procedure and observed result.

## Security

Keep credentials, secrets, private conversations and unnecessary personal
data out of memory, session records and examples. Use synthetic inputs.
Follow [SECURITY.md](SECURITY.md) for private reporting.

## Project ownership

Created and maintained by Matías Maximiliano Bernal ([@Mad-Max8063](https://github.com/Mad-Max8063)).

## Distribution and provenance

This self-contained [clean-history distribution](docs/PROVENANCE.md) excludes
private product history, internal release planning and unrelated operational evidence.

## License

MIT. See [LICENSE](LICENSE).
