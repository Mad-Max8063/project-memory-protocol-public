# Project Memory Protocol — Maintenance Roadmap

This document proposes six months of maintenance for the public PMP
distribution, its open-source examples and its experimental tools. The time
windows begin when the plan is adopted. All targets are proposals, with no
release commitment, completion date or guarantee of compatibility.

The public evidence column describes what a reviewer could inspect if the
work proceeds. Existing links identify the starting material.

### First 30 days

| Proposed target | Expected outcome | Acceptance criteria | Public evidence | Dependencies | Risks |
| --- | --- | --- | --- | --- | --- |
| Establish a validation baseline | Repeatable checks at one Core revision | Record the SHA, Python version, commands and results, including the expected incomplete seed | [Workflow](.github/workflows/verify.yml) and matching run summary | Clean checkout and Python | Environment differences |
| Review known Core limits | Clear bounds on structural validation | Classify each documented limit against the [specification](SPEC.md) and give a synthetic example or explain the gap | Annotated list of limitations | Existing tests and public examples | Confusing structure with truth |
| Improve evidence navigation | A reader can locate each experiment and its revision | Trace the fixture, replay and bridge from the README to their versions, exact source revisions and results | [Version table](README.md#versions-and-evidence-provenance) and revision links | Public Git history | Moving branch tips |

### Days 31–90

| Proposed target | Expected outcome | Acceptance criteria | Public evidence | Dependencies | Risks |
| --- | --- | --- | --- | --- | --- |
| Extend regression coverage | Better protection against recurring validation errors | Pair each selected failure case with a valid control and record both results | [Regression tests](tests/) and run summary | Baseline and synthetic cases | Overfitting to one Markdown layout |
| Review public adapters and stable Core interoperability | Compatibility claims scoped to observed behavior | Check each adapter's canonical path and session instructions. Record tested revisions, outcomes and untested combinations separately | [Adapters](adapters/) and compatibility notes | Stable Core and isolated examples | Mistaking instruction review for live execution |
| Review experimental packages and receipts | Clear distinction between integrity and workspace agreement | Compare intact, changed-workspace and damaged-package cases. Record the receipt or rejection for each | [Bridge](https://github.com/Mad-Max8063/pmp-handoff-bridge) and sanitized observations | Pinned plugin and synthetic files | Byte changes from line endings |

### Days 91–180

| Proposed target | Expected outcome | Acceptance criteria | Public evidence | Dependencies | Risks |
| --- | --- | --- | --- | --- | --- |
| Improve release verification | Traceable release provenance | Match the tag target to the checked commit, release notes and validation results. Flag gaps | [Provenance](docs/PROVENANCE.md) and release checklist | Accessible tags and CI records | Expired logs |
| Simplify independent reproduction | Self-contained instructions for a new reader | Walk through the pinned [replay](https://github.com/Mad-Max8063/pmp-public-replay-01) from a clean copy and separate artifact checks from live trials | Commands, expected output and observed differences | Available revisions and Python | Prior exposure to answers |
| Review maintenance results | A concise progress summary for review | Mark each target as completed, deferred or unresolved with supporting evidence. Publish only with authorization | Approved progress notes, if published | Recorded outcomes and maintainer review | Incomplete evidence or limited time |
