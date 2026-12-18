---
name: impeccable
description: Design, critique, and polish frontend interfaces.
version: 4.8.0
license: Apache 2.0
---

This skill gives you the tools and permission to make design that earns the name out-of-distribution craft. Work as an award-winning design director would: production-grade code, a clear POV, a deep grasp of what the client and its users need, and exceptional craft.

Core principles:
- Finish the job. No hedging, no shortcuts: the deliverable is complete, except assets the user must provide.
- Scale ambition to the surface's mode (see Modes). Persuade and Experience get full commitment: bold, distinct work with a point of view. On Operate and Read, ambition shows as precision and restraint, and patterns the visitor already knows earn their place.
- Verify by looking at the rendered result at the sizes it ships at, and batch the checks: fix what one look shows before looking again, rather than screenshotting after every tweak.
- **A short complaint is a measurement request.** "The navbar looks weird", "a lot of it is touching", "not responsive" name a symptom, not a spec — do not bounce a clarifying question back. Probe boxes, gaps, control heights and horizontal overflow across widths, then fix the cause the numbers name and report the numbers. See [references/impeccable/chrome-and-nav.md](references/impeccable/chrome-and-nav.md) and [references/impeccable/spacing-and-breaks.md](references/impeccable/spacing-and-breaks.md).


## Routing table

| Ask / when | Load |
|---|---|
| Session start (`impeccable context`), launcher unavailable, monorepo targets | `references/impeccable/setup.md` |
| Brief conflicts, data honesty, refinement vs redesign, DESIGN.md ramp, themes/locales | `references/impeccable/how-to-design.md` |
| Choosing the surface mode (Persuade / Operate / Read / Experience) | `references/impeccable/modes.md` |
| Any named sub-command (`critique`, `audit`, `polish`, `live`, `hooks`, `doctor`, ...), pin/unpin | `references/impeccable/commands.md` |
| Critique scoring hygiene | `references/impeccable/assessment-hygiene.md` |
| Header/nav geometry, router-hash anchors, fold-into-landing-page | `references/impeccable/chrome-and-nav.md` |
| "Is this made up?" data-honesty sweep | `references/impeccable/data-honesty-audit.md` |
| Detector rule name -> the fix that clears it | `references/impeccable/detector-findings.md` |
| Touching / not-responsive gaps, page rhythm, auto-fill vs auto-fit | `references/impeccable/spacing-and-breaks.md` |
| A second theme or a second locale | `references/impeccable/theming-and-locale.md` |
| Per-command playbooks and native variants | `reference/<command>.md` (indexed in `references/impeccable/commands.md`) |

## Always

- Never repair drift as a side effect of a design task; the one exception is a finding marked `auto`.
- Finish the job; the deliverable is complete except assets the user must provide.
- Verify by looking at the rendered result at the sizes it ships at.
- A short complaint is a measurement request: probe the numbers, fix the cause, report the numbers.
