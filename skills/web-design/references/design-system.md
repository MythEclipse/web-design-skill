---
name: design-system
description: "Author, migrate, and audit design systems and tokens."
---

# Design System — Author, Migrate & Audit

Unified guide for generating, auditing, authoring, and migrating design systems and their tokens.

## Deep Guides

| task | load |
|---|---|
| Author a design system doc hierarchy from scratch | [design-system-authoring.md](references/design-system/design-system-authoring.md) |
| Migrate an existing React + Tailwind frontend bottom-up | [design-system-migration.md](references/design-system/design-system-migration.md) |
| Copy-paste `solid-ui` registry install into SolidJS + Vite | [solid-ui-registry-install.md](references/design-system/solid-ui-registry-install.md) |
| Worked case study (19 scattered docs → cohesive `design/`) | [bete-design-system-case-study.md](references/design-system/design-system-case-study.md) |

---

## Mode 1: Generate Design System

Analyzes your codebase and produces a cohesive design system:

1. Scan CSS/Tailwind/styled-components for existing patterns
2. Extract colors, typography, spacing, border-radius, shadows, breakpoints
3. Research 3 comparable sites for inspiration (if appropriate)
4. Propose a design token set (JSON + CSS custom properties)
5. Generate `DESIGN.md` with rationale for each decision (see `references/design-tokens-spec.md`)
6. Create a self-contained HTML preview page (no deps)

Output: `DESIGN.md` + `design-tokens.json` + `design-preview.html`.

## Mode 2: Visual Audit (10-Dimension Rubric)

Score the UI across 10 dimensions (`0–10` each), citing specific examples and fixes with exact `file:line`:

1. **Color consistency** — using palette tokens or random hex values?
2. **Typography hierarchy** — clear `h1 > h2 > h3 > body > caption`?
3. **Spacing rhythm** — consistent scale (`4px`/`8px`/`16px`) or arbitrary?
4. **Component consistency** — do similar elements look and behave alike?
5. **Responsive behavior** — fluid adaptation or broken breakpoints?
6. **Dark mode** — complete or half-done?
7. **Animation** — purposeful or gratuitous?
8. **Accessibility** — contrast ratios, focus states, touch targets (see `references/accessibility.md`)
9. **Information density** — cluttered or clean?
10. **Polish** — hover, focus, active, loading, error, and empty states

## Mode 3: AI Slop Detection

Flag generic AI-generated design patterns:
- Gratuitous gradients on everything
- Purple-to-blue defaults
- "Glass morphism" cards with no real depth system
- Rounded corners on elements that should be sharp
- Excessive scroll animations
- Generic centered hero over a stock gradient
- Sans-serif font stack with no personality

## Related References

- `references/design-tokens-spec.md` — formal Google `DESIGN.md` spec, linting, and export
- `references/light-dark-theming.md` — runtime light/dark switching in Tailwind v4 & React
- `references/ui-rebuild.md` — full-app semantic-token rebuild across every page
