# Commands

## Commands

| Command | Category | Description | Reference |
|---|---|---|---|
| `craft [feature]` | Build | Deprecated alias for an ordinary new-work request | [references/ui-critique-and-polish/reference-craft.md](references/ui-critique-and-polish/reference-craft.md) |
| `shape [feature]` | Build | Plan UX/UI before writing code | [references/ui-critique-and-polish/reference-shape.md](references/ui-critique-and-polish/reference-shape.md) |
| `init` | Build | Capture durable product context in PRODUCT.md | [references/ui-critique-and-polish/reference-init.md](references/ui-critique-and-polish/reference-init.md) |
| `document` | Build | Generate DESIGN.md from existing project code | [references/ui-critique-and-polish/reference-document.md](references/ui-critique-and-polish/reference-document.md) |
| `extract [target]` | Build | Pull reusable tokens and components into design system | [references/ui-critique-and-polish/reference-extract.md](references/ui-critique-and-polish/reference-extract.md) |
| `critique [target]` | Evaluate | UX design review with heuristic scoring | [references/ui-critique-and-polish/reference-critique.md](references/ui-critique-and-polish/reference-critique.md) · [assessment hygiene](references/ui-critique-and-polish/assessment-hygiene.md) |
| `audit [target]` | Evaluate | Technical quality checks (a11y, perf, responsive) | [references/ui-critique-and-polish/reference-audit.md](references/ui-critique-and-polish/reference-audit.md) · native: [references/ui-critique-and-polish/reference-audit.native.md](references/ui-critique-and-polish/reference-audit.native.md) |
| `polish [target]` | Refine | Final quality pass before shipping | [references/ui-critique-and-polish/reference-polish.md](references/ui-critique-and-polish/reference-polish.md) · [detector findings](references/ui-critique-and-polish/detector-findings.md) |
| `bolder [target]` | Refine | Amplify safe or bland designs | [references/ui-critique-and-polish/reference-bolder.md](references/ui-critique-and-polish/reference-bolder.md) |
| `quieter [target]` | Refine | Tone down aggressive or overstimulating designs | [references/ui-critique-and-polish/reference-quieter.md](references/ui-critique-and-polish/reference-quieter.md) |
| `distill [target]` | Refine | Strip to essence, remove complexity | [references/ui-critique-and-polish/reference-distill.md](references/ui-critique-and-polish/reference-distill.md) |
| `harden [target]` | Refine | Production-ready: errors, i18n, edge cases | [references/ui-critique-and-polish/reference-harden.md](references/ui-critique-and-polish/reference-harden.md) |
| `onboard [target]` | Refine | Design first-run flows, empty states, activation | [references/ui-critique-and-polish/reference-onboard.md](references/ui-critique-and-polish/reference-onboard.md) |
| `animate [target]` | Enhance | Add purposeful animations and motion | [references/ui-critique-and-polish/reference-animate.md](references/ui-critique-and-polish/reference-animate.md) |
| `colorize [target]` | Enhance | Add strategic color to monochromatic UIs | [references/ui-critique-and-polish/reference-colorize.md](references/ui-critique-and-polish/reference-colorize.md) |
| `typeset [target]` | Enhance | Improve typography hierarchy and fonts | [references/ui-critique-and-polish/reference-typeset.md](references/ui-critique-and-polish/reference-typeset.md) |
| `layout [target]` | Enhance | Fix spacing, rhythm, and visual hierarchy | [references/ui-critique-and-polish/reference-layout.md](references/ui-critique-and-polish/reference-layout.md) |
| `delight [target]` | Enhance | Add personality and memorable touches | [references/ui-critique-and-polish/reference-delight.md](references/ui-critique-and-polish/reference-delight.md) |
| `overdrive [target]` | Enhance | Push past conventional limits | [references/ui-critique-and-polish/reference-overdrive.md](references/ui-critique-and-polish/reference-overdrive.md) |
| `clarify [target]` | Fix | Improve UX copy, labels, and error messages | [references/ui-critique-and-polish/reference-clarify.md](references/ui-critique-and-polish/reference-clarify.md) |
| `adapt [target]` | Fix | Adapt for different devices and screen sizes | [references/ui-critique-and-polish/reference-adapt.md](references/ui-critique-and-polish/reference-adapt.md) · native: [references/ui-critique-and-polish/reference-adapt.native.md](references/ui-critique-and-polish/reference-adapt.native.md) |
| `optimize [target]` | Fix | Diagnose and fix UI performance | [references/ui-critique-and-polish/reference-optimize.md](references/ui-critique-and-polish/reference-optimize.md) |
| `live` | Iterate | Visual variant mode: pick elements in the browser, iterate on alternatives | [references/ui-critique-and-polish/reference-live.md](references/ui-critique-and-polish/reference-live.md) |
| `generate [n] [action] [element]` | Iterate | Variants, versions, or alternatives of a named element to choose from in the live browser; no manual picking | [references/ui-critique-and-polish/reference-generate.md](references/ui-critique-and-polish/reference-generate.md) |

Routing:

- **No argument:** read [routing.md](references/ui-critique-and-polish/reference-routing.md) and present its context-aware menu; never auto-run a command.
- **Explicit or clearly implied request to run a command:** load its reference (native variant on native platforms) and follow it. Ask once if two commands fit.
- **Workflow or command-selection question:** read [Workflow questions](references/ui-critique-and-polish/reference-routing.md#workflow-questions).
- **Otherwise:** treat the request as general design work. Missing PRODUCT.md routes a new surface or replacement world through init, then new-work; a narrow refinement of existing code proceeds on the incumbent implementation as `impeccable context` directs, offering init afterward rather than blocking on it.
- `teach` aliases `init`. `craft` is a deprecated alias for ordinary new-work and adds nothing. `shape` owns task discovery, then enters new-work only for visual-world and surface-concept decisions.

After init writes PRODUCT.md, resume without rerunning `impeccable context`; init loads the native platform reference itself when the platform it recorded is `ios`, `android`, or `adaptive`.

**Pin / Unpin:** `.hermes/skills/web-design/scripts/ui-polish-engine/impeccable pin <pin|unpin> <command>` creates or removes a standalone `/<command>` shortcut. Report the script's result concisely; relay stderr verbatim on error.

**Hooks:** `/impeccable hooks <on|off|status|ignore-rule|ignore-file|ignore-value|reset>` manages the design detector hook for this project (auto-runs the detector after UI file edits and surfaces findings). Load [references/ui-critique-and-polish/reference-hooks.md](references/ui-critique-and-polish/reference-hooks.md) when the user invokes it with any argument.

**Doctor:** `/impeccable doctor` reports and repairs drift between this project's Impeccable artifacts (PRODUCT.md, DESIGN.md and its sidecar, config, surface briefs, the hook) and what this version reads. Load [references/ui-critique-and-polish/reference-doctor.md](references/ui-critique-and-polish/reference-doctor.md) when the user invokes it, or when they ask what is out of date, stale, or needs refreshing. A `CONTEXT_STALE` directive in Setup's output is the cheap subset of the same report; act on it there per its own instructions rather than running doctor unasked.

**Never repair drift as a side effect of a design task.** A `CONTEXT_STALE` finding is reported, not acted on, unless the user asks. The one exception is a finding marked `auto`, which the next write to that file performs anyway.
