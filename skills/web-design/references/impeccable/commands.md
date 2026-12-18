# Commands

## Commands

| Command | Category | Description | Reference |
|---|---|---|---|
| `craft [feature]` | Build | Deprecated alias for an ordinary new-work request | [references/impeccable/reference/craft.md](references/impeccable/reference/craft.md) |
| `shape [feature]` | Build | Plan UX/UI before writing code | [references/impeccable/reference/shape.md](references/impeccable/reference/shape.md) |
| `init` | Build | Capture durable product context in PRODUCT.md | [references/impeccable/reference/init.md](references/impeccable/reference/init.md) |
| `document` | Build | Generate DESIGN.md from existing project code | [references/impeccable/reference/document.md](references/impeccable/reference/document.md) |
| `extract [target]` | Build | Pull reusable tokens and components into design system | [references/impeccable/reference/extract.md](references/impeccable/reference/extract.md) |
| `critique [target]` | Evaluate | UX design review with heuristic scoring | [references/impeccable/reference/critique.md](references/impeccable/reference/critique.md) · [assessment hygiene](references/impeccable/assessment-hygiene.md) |
| `audit [target]` | Evaluate | Technical quality checks (a11y, perf, responsive) | [references/impeccable/reference/audit.md](references/impeccable/reference/audit.md) · native: [references/impeccable/reference/audit.native.md](references/impeccable/reference/audit.native.md) |
| `polish [target]` | Refine | Final quality pass before shipping | [references/impeccable/reference/polish.md](references/impeccable/reference/polish.md) · [detector findings](references/impeccable/detector-findings.md) |
| `bolder [target]` | Refine | Amplify safe or bland designs | [references/impeccable/reference/bolder.md](references/impeccable/reference/bolder.md) |
| `quieter [target]` | Refine | Tone down aggressive or overstimulating designs | [references/impeccable/reference/quieter.md](references/impeccable/reference/quieter.md) |
| `distill [target]` | Refine | Strip to essence, remove complexity | [references/impeccable/reference/distill.md](references/impeccable/reference/distill.md) |
| `harden [target]` | Refine | Production-ready: errors, i18n, edge cases | [references/impeccable/reference/harden.md](references/impeccable/reference/harden.md) |
| `onboard [target]` | Refine | Design first-run flows, empty states, activation | [references/impeccable/reference/onboard.md](references/impeccable/reference/onboard.md) |
| `animate [target]` | Enhance | Add purposeful animations and motion | [references/impeccable/reference/animate.md](references/impeccable/reference/animate.md) |
| `colorize [target]` | Enhance | Add strategic color to monochromatic UIs | [references/impeccable/reference/colorize.md](references/impeccable/reference/colorize.md) |
| `typeset [target]` | Enhance | Improve typography hierarchy and fonts | [references/impeccable/reference/typeset.md](references/impeccable/reference/typeset.md) |
| `layout [target]` | Enhance | Fix spacing, rhythm, and visual hierarchy | [references/impeccable/reference/layout.md](references/impeccable/reference/layout.md) |
| `delight [target]` | Enhance | Add personality and memorable touches | [references/impeccable/reference/delight.md](references/impeccable/reference/delight.md) |
| `overdrive [target]` | Enhance | Push past conventional limits | [references/impeccable/reference/overdrive.md](references/impeccable/reference/overdrive.md) |
| `clarify [target]` | Fix | Improve UX copy, labels, and error messages | [references/impeccable/reference/clarify.md](references/impeccable/reference/clarify.md) |
| `adapt [target]` | Fix | Adapt for different devices and screen sizes | [references/impeccable/reference/adapt.md](references/impeccable/reference/adapt.md) · native: [references/impeccable/reference/adapt.native.md](references/impeccable/reference/adapt.native.md) |
| `optimize [target]` | Fix | Diagnose and fix UI performance | [references/impeccable/reference/optimize.md](references/impeccable/reference/optimize.md) |
| `live` | Iterate | Visual variant mode: pick elements in the browser, iterate on alternatives | [references/impeccable/reference/live.md](references/impeccable/reference/live.md) |
| `generate [n] [action] [element]` | Iterate | Variants, versions, or alternatives of a named element to choose from in the live browser; no manual picking | [references/impeccable/reference/generate.md](references/impeccable/reference/generate.md) |

Routing:

- **No argument:** read [routing.md](references/impeccable/reference/routing.md) and present its context-aware menu; never auto-run a command.
- **Explicit or clearly implied request to run a command:** load its reference (native variant on native platforms) and follow it. Ask once if two commands fit.
- **Workflow or command-selection question:** read [Workflow questions](references/impeccable/reference/routing.md#workflow-questions).
- **Otherwise:** treat the request as general design work. Missing PRODUCT.md routes a new surface or replacement world through init, then new-work; a narrow refinement of existing code proceeds on the incumbent implementation as `impeccable context` directs, offering init afterward rather than blocking on it.
- `teach` aliases `init`. `craft` is a deprecated alias for ordinary new-work and adds nothing. `shape` owns task discovery, then enters new-work only for visual-world and surface-concept decisions.

After init writes PRODUCT.md, resume without rerunning `impeccable context`; init loads the native platform reference itself when the platform it recorded is `ios`, `android`, or `adaptive`.

**Pin / Unpin:** `.hermes/skills/web-design/scripts/impeccable/impeccable pin <pin|unpin> <command>` creates or removes a standalone `/<command>` shortcut. Report the script's result concisely; relay stderr verbatim on error.

**Hooks:** `/impeccable hooks <on|off|status|ignore-rule|ignore-file|ignore-value|reset>` manages the design detector hook for this project (auto-runs the detector after UI file edits and surfaces findings). Load [references/impeccable/reference/hooks.md](references/impeccable/reference/hooks.md) when the user invokes it with any argument.

**Doctor:** `/impeccable doctor` reports and repairs drift between this project's Impeccable artifacts (PRODUCT.md, DESIGN.md and its sidecar, config, surface briefs, the hook) and what this version reads. Load [references/impeccable/reference/doctor.md](references/impeccable/reference/doctor.md) when the user invokes it, or when they ask what is out of date, stale, or needs refreshing. A `CONTEXT_STALE` directive in Setup's output is the cheap subset of the same report; act on it there per its own instructions rather than running doctor unasked.

**Never repair drift as a side effect of a design task.** A `CONTEXT_STALE` finding is reported, not acted on, unless the user asks. The one exception is a finding marked `auto`, which the next write to that file performs anyway.
