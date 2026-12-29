---
name: ui-critique-and-polish
description: "UI critique, polish engine, 3-proof audit & exact reviews."
---

# UI Critique, Polish & Exact-Value Review

Unified hub combining three complementary review and refinement workflows:
1. **Mode A — Interactive Critique & Polish Engine** (`scripts/ui-polish-engine/impeccable`)
2. **Mode B — Read-Only Surface Audit (3-Proof Gate & 15-Dimension Review)**
3. **Mode C — Exact-Value Craft & Interface Review**

---

## Mode A — Critique & Polish Engine

This skill gives you the tools and permission to make design that earns the name out-of-distribution craft. Work as an award-winning design director would: production-grade code, a clear POV, a deep grasp of what the client and its users need, and exceptional craft.

Core principles:
- Finish the job. No hedging, no shortcuts: the deliverable is complete, except assets the user must provide.
- Scale ambition to the surface's mode (see Modes). Persuade and Experience get full commitment: bold, distinct work with a point of view. On Operate and Read, ambition shows as precision and restraint, and patterns the visitor already knows earn their place.
- Verify by looking at the rendered result at the sizes it ships at, and batch the checks: fix what one look shows before looking again, rather than screenshotting after every tweak.
- **A short complaint is a measurement request.** "The navbar looks weird", "a lot of it is touching", "not responsive" name a symptom, not a spec — do not bounce a clarifying question back. Probe boxes, gaps, control heights and horizontal overflow across widths, then fix the cause the numbers name and report the numbers. See [references/ui-critique-and-polish/chrome-and-nav.md](references/ui-critique-and-polish/chrome-and-nav.md) and [references/ui-critique-and-polish/spacing-and-breaks.md](references/ui-critique-and-polish/spacing-and-breaks.md).


## Routing table

| Ask / when | Load |
|---|---|
| Session start (`impeccable context`), launcher unavailable, monorepo targets | `references/ui-critique-and-polish/setup.md` |
| Brief conflicts, data honesty, refinement vs redesign, DESIGN.md ramp, themes/locales | `references/ui-critique-and-polish/how-to-design.md` |
| Choosing the surface mode (Persuade / Operate / Read / Experience) | `references/ui-critique-and-polish/modes.md` |
| Any named sub-command (`critique`, `audit`, `polish`, `live`, `hooks`, `doctor`, ...), pin/unpin | `references/ui-critique-and-polish/commands.md` |
| Critique scoring hygiene | `references/ui-critique-and-polish/assessment-hygiene.md` |
| Header/nav geometry, router-hash anchors, fold-into-landing-page | `references/ui-critique-and-polish/chrome-and-nav.md` |
| "Is this made up?" data-honesty sweep | `references/ui-critique-and-polish/data-honesty-audit.md` |
| Detector rule name -> the fix that clears it | `references/ui-critique-and-polish/detector-findings.md` |
| Touching / not-responsive gaps, page rhythm, auto-fill vs auto-fit | `references/ui-critique-and-polish/spacing-and-breaks.md` |
| A second theme or a second locale | `references/ui-critique-and-polish/theming-and-locale.md` |
| Per-command playbooks and native variants | `reference/<command>.md` (indexed in `references/ui-critique-and-polish/commands.md`) |

## Always

- Never repair drift as a side effect of a design task; the one exception is a finding marked `auto`.
- Finish the job; the deliverable is complete except assets the user must provide.
- Verify by looking at the rendered result at the sizes it ships at.
- A short complaint is a measurement request: probe the numbers, fix the cause, report the numbers.

---

## Mode B — Read-Only Surface Audit & Visual Refinement

# Improve UI

Audit one coherent product surface against the system that actually governs it. Preserve the product's identity, reuse existing owners, and prefer no finding to an unsupported one. Write plans only for changes the user selects; another agent executes them.

## Boundaries

- Never modify product source. Create or edit files only under `design-plans/`.
- Do not install dependencies, run formatters, commit, push, or otherwise mutate the working tree.
- Do not update design documentation. Record accepted documentation changes in the plan for its executor.
- Use rendered evidence only when the user provides it or explicitly requests visual inspection.
- Make every plan self-contained; its executor has no context from the audit or conversation.

## 1. Select the surface

Honor the user's scope. If the request is broad, select one deployable application and one coherent surface family representing a primary product task. State the selection; do not synthesize the whole repository into one product.

Start from the surface's routes and layouts. Trace the rendered path through compositions, shared components, variants, resolved tokens, and styles. Do not begin with a repository-wide search for inconsistencies.

A connection exists only when it is proven through rendering, imports, props, resolved configuration, CSS inheritance, or a generated artifact loaded by the surface. Shared names, similar tokens, repository proximity, and conceptual relationships do not establish a connection. Exclude other applications, previews, configurators, generated registries, legacy systems, and enterprise variants unless they participate in the traced path.

## 2. Reconstruct the local system

Check for `DESIGN.md`, repository guidance, and surface-local design documentation. Use a source only after proving it is current and governs the selected surface; drafts, proposals, migrations, and task lists describe future intent unless explicitly accepted and current. Absence of design documentation is not a finding.

Inspect only the tokens, variables, themes, primitives, variants, and compositions relevant to the traced path. Resolve aliases and variants to their definitions. Classify an implementation as local or legacy only when the repository says so.

Record:

```markdown
## Design language
- Audited surface:
- Design sources:
- Documented decisions:
- Governing owners and consumers:
- Explicit exceptions:
```

Write `None documented` under `Explicit exceptions` unless a cited source explicitly identifies the exception.

## 3. Prove findings

Before applying the proof gate, inspect every traced surface's user-facing labels, active-state presentation, responsive branches, and sibling variants for internal contradictions. Treat the results only as candidates.

A finding is in scope only when its correction primarily changes visual presentation, interface copy, layout, component styling, or conformance to a documented design rule. If the correction primarily changes whether product behavior works, reject it.

Search results, repetition, and implementation differences produce candidates, not findings. Keep a candidate only when all three proofs exist:

1. **Contract** — Cite a binding design decision for this property and scope, or a direct contradiction in user-facing presentation or content within the same task. “Prefer,” “generally,” names, omissions, repetition, and absence of an exception do not establish a contract.
2. **Runtime** — Prove that the cited owner, value, or behavior reaches the affected surface through the traced runtime path. Do not compare separate ownership layers or lifecycle states.
3. **Correction** — State one change required by the evidence. If it depends on an existing token, variant, primitive, or exemplar, name it exactly. If the evidence cannot determine the correct choice, the intended condition is ambiguous, the proposal contains alternatives, or the correction requires inventing product intent, reject the candidate.

Source can prove token, typography, color, spacing, layout, copy, component-variant, responsive-presentation, and explicit design-contract violations. It cannot turn functional behavior, state management, or interaction correctness into design findings. Hierarchy, prominence, density, clarity, discoverability, usability, and perceived coherence require rendered or user evidence.

Discard accessibility and HTML/ARIA semantic findings unless the user explicitly requests them. Discard broken routes, redirects, data wiring, action failures, metadata, package API, performance, architecture, and code-quality findings unless the user requested them or a product-specific design contract governs them.

Assign confidence only after all proofs pass. Reuse an existing owner when the evidence supports it; do not create a shared primitive from repetition alone.

## 4. Vet findings

Before reporting, re-open every cited source and try to falsify each candidate. Delete it when:

- The problem does not exactly match the cited implementation.
- The rule does not govern that property and surface.
- Counterevidence shows the difference is valid or deliberate.
- The evidence supports multiple corrections.
- The correction invents product intent.
- Another finding describes the same root problem.

Only findings that survive this pass may enter the table.

## 5. Report

Order surviving findings by confidence, user impact, reach, and correction cost. Stop at three.

Use this structure:

```markdown
## Design language
- Audited surface:
- Design sources:
- Documented decisions:
- Governing owners and consumers:
- Explicit exceptions:

## Findings
| # | Problem | Evidence | Proposed change | Scope | Confidence |
| --- | --- | --- | --- | --- | --- |

## Improve first
<Highest-leverage finding and why, or no supported recommendation.>
```

Evidence must establish the contract, runtime relationship, and deterministic interface consequence. Proposed change must contain one correction. Delete unsupported or overlapping rows before returning.

Delete any finding that does not include every required column, including Confidence.

Under `Improve first`, select one surviving finding with the strongest evidence and highest leverage. Never combine findings.

If no candidate survives, write `No supported findings were found.` under `## Findings` and `No supported recommendation.` under `## Improve first`.

If findings survive, stop and ask which to turn into plans. If the user already selected a finding or explicitly requested a plan for a described improvement, continue with that scope. If asked to fix or improve directly, offer a plan; never implement it.

## 6. Specify selected changes

Read [references/ui-critique-and-polish/plan-template.md](references/ui-critique-and-polish/plan-template.md). Write one plan per selected change, never one per symptom.

Before writing, re-open every cited source, record the current commit when available, identify exact reusable primitives and exemplars, and trace affected surfaces. Reconcile an existing plan instead of duplicating it.

Do not invent values when the repository provides a token or component contract. Introduce a primitive only after proving why the existing system cannot express the decision and which consumers should share it.

If asked to reconcile, recheck existing plans against current source and documented decisions; update stale evidence, affected surfaces, and status.

---

## Mode B: 15-Dimension Visual Audit & Reduction Filter

Use when the user asks for a broader visual polish audit ("audit a UI", "make it look better", "design review", "visual refinement") without requiring strict 3-proof contract citations. Purely visual — does not touch functionality, logic, or backend code.

### Before starting
Read all existing context first: `DESIGN.md` / design tokens, frontend guidelines, app flow/routes, PRD, tech stack, progress/lessons notes, and the live rendered app across mobile → tablet → desktop.

### Step 1: Evaluate all 15 dimensions

| Dimension | What to evaluate |
|---|---|
| **Visual Hierarchy** | Does the eye land in the right place? Primary action obvious within 2 seconds? |
| **Spacing & Rhythm** | Consistent, intentional whitespace and vertical rhythm? |
| **Typography** | Clear size hierarchy? Too many competing weights? Calm or noisy? |
| **Color** | Restraint and purpose? Guides attention or scatters it? Accessible contrast? |
| **Alignment & Grid** | Consistent grid? Anything off by 1–2px? |
| **Components** | Identical styling across screens? All states covered (hover, focus, active, disabled)? |
| **Iconography** | Consistent style, weight, size? One cohesive icon set? |
| **Motion** | Natural and purposeful? Any gratuitous animation? |
| **Empty States** | Intentional and guiding the user to their first action? |
| **Loading States** | Consistent skeletons/spinners? |
| **Error States** | Consistently styled, helpful, non-hostile? |
| **Dark Mode** | Actually designed or naively inverted? Tokens/shadows/contrast hold up? |
| **Density** | Anything redundant or removable? Does every element earn its space? |
| **Responsiveness** | Fluid adaptation across viewports? Comfortable thumb targets? |
| **Accessibility** | Keyboard nav, focus states, ARIA labels, contrast ratios, screen-reader flow? |

### Step 2: 4-Question Reduction Filter
For every element on every screen:
1. Can it be removed without losing meaning? → Remove it.
2. Does the user need to be told this element exists? → Redesign until obvious.
3. Does it feel inevitable? → If not, it is not finished.
4. Is visual weight proportional to functional importance? → If not, fix hierarchy.

### Step 3: Compile a 3-Phase Plan & Wait for Approval
- **Phase 1 — Critical**: hierarchy, usability, responsiveness, and consistency actively hurting UX
- **Phase 2 — Refinement**: spacing, typography, color, alignment, and iconography
- **Phase 3 — Polish**: micro-interactions, transitions, empty/loading/error states, dark mode, fine details

If a fix requires functional/logic/API changes, flag it as out of scope rather than editing behavior:
> "This design improvement would require [functional change]. Outside my scope. Flagging for the build agent."

---

## Mode C — Exact-Value Craft & Interface Review

Load the targeted checklist for concrete numerical thresholds (radius math, icon stroke weights, hit areas, focus ring contrast, animation durations by element size):

| Check | Load |
|---|---|
| `afk` | `references/ui-critique-and-polish/exact-value-review/afk/SKILL.md` |
| `better-accessibility` | `references/ui-critique-and-polish/exact-value-review/better-accessibility/SKILL.md` |
| `better-colors` | `references/ui-critique-and-polish/exact-value-review/better-colors/SKILL.md` |
| `better-interface` | `references/ui-critique-and-polish/exact-value-review/better-interface/SKILL.md` |
| `better-layout` | `references/ui-critique-and-polish/exact-value-review/better-layout/SKILL.md` |
| `better-motion` | `references/ui-critique-and-polish/exact-value-review/better-motion/SKILL.md` |
| `better-typography` | `references/ui-critique-and-polish/exact-value-review/better-typography/SKILL.md` |
| `better-ui` | `references/ui-critique-and-polish/exact-value-review/better-ui/SKILL.md` |
| `break` | `references/ui-critique-and-polish/exact-value-review/break/SKILL.md` |
| `build-design` | `references/ui-critique-and-polish/exact-value-review/build-design/SKILL.md` |
| `explain-interface` | `references/ui-critique-and-polish/exact-value-review/explain-interface/SKILL.md` |
| `interface-review` | `references/ui-critique-and-polish/exact-value-review/interface-review/SKILL.md` |
| `state-machine` | `references/ui-critique-and-polish/exact-value-review/state-machine/SKILL.md` |
| `upskill` | `references/ui-critique-and-polish/exact-value-review/upskill/SKILL.md` |
| `variant` | `references/ui-critique-and-polish/exact-value-review/variant/SKILL.md` |
| `viewport-audit` | `references/ui-critique-and-polish/exact-value-review/viewport-audit/SKILL.md` |
