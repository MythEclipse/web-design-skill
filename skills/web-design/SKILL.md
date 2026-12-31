---
name: web-design
description: Design, build, review, and rebuild high-craft, original web UIs — covering visual direction, anti-slop composition, DESIGN.md tokens, light/dark theming, purposeful motion, WCAG 2.2 accessibility, full-app UI rebuilds, and browser QA.
license: MIT
metadata:
  version: "6.2.0"
  author: asepharyana
---

# Web Design

A lean, universal, contradiction-free skill for designing, building, reviewing, and rebuilding original, high-craft web interfaces. Everything is local, self-contained, and uses standard relative paths.

## When to Use

- Design or redesign a landing page, portfolio, editorial site, tool, or dashboard
- Author, extract, lint, or export `DESIGN.md` tokens; implement runtime light/dark theming
- Escape generic card-grid templates with data-driven composition and clear typographic hierarchy
- Add purposeful UI micro-interactions or native CSS scroll-driven motion
- Audit or fix WCAG 2.2 accessibility, SEO metadata, layout shifts (CLS), or click-path bugs
- Execute a full-app semantic-token UI rebuild or dashboard overhaul
- **Not for:** backend APIs, native mobile app toolchains, 3D modeling, or video editing

## Core Design Method (6 Steps)

1. **Write the six decisions** before coding: business + first action, typefaces by role, 3–5 colors with jobs, one motion idea, section order + counts, and missing owner facts (`references/design-process.md`).
2. **Study 2–3 different examples, then close them:** inspect `references/patterns.md`, `references/examples.md` (106 8B studies), or `references/reference-design-systems.md` (54 token studies). Borrow *different* mechanisms from each; never clone one verbatim.
3. **Build static first** with semantic CSS tokens, responsive mobile + desktop layout, and real hierarchy (`references/seo-and-architecture.md`, `references/design-tokens.md`).
4. **Choreograph motion matched to surface mode:** use **GSAP 3.13+ (`ScrollTrigger`, `SplitText`, `Flip`, `Observer`) + Lenis** for rich multi-scene choreography on Persuade/Experience sites (or native CSS scroll-driven for zero-JS static HTML), always gated on `prefers-reduced-motion` (`references/motion-and-interaction.md`).
5. **Write copy from real facts** — active voice, specific CTAs, zero invented prices/stats/reviews (`references/design-process.md`).
6. **Verify in a real browser** at `390px` and `1440px`: zero horizontal overflow, clean console, visible focus, reduced-motion shows full content, and real DOM contrast (`references/browser-qa-and-perf.md`, `references/accessibility.md`).

## Fast Path by Task

| If the user asks to… | Open first | Run (if applicable) |
|---|---|---|
| **Design a new landing page / site** | `references/design-process.md`, `references/patterns.md` | `scripts/fetch_example.py --list` |
| **Build a dashboard / data console** | `references/anti-template-layouts.md`, `references/design-tokens.md` | `scripts/contrast_checker.py` |
| **Review or polish existing UI** | `references/ui-review-and-polish.md`, `references/motion-and-interaction.md` | `scripts/a11y_scanner.py` |
| **Rebuild / redesign a multi-page app** | `references/ui-rebuild.md`, `references/design-tokens.md` | `scripts/deadcode-audit.py` |
| **Create / extract `DESIGN.md` or dark mode** | `references/design-tokens.md`, `templates/design-tokens-spec/starter.md` | `npx -y @google/design.md lint DESIGN.md` |
| **Add complex animation / scroll choreography (GSAP)** | `references/motion-and-interaction.md` | — (`gsap`, `@gsap/react`, `lenis`) |
| **Audit a11y, QA, SEO, or CLS** | `references/accessibility.md`, `references/browser-qa-and-perf.md`, `references/seo-and-architecture.md` | `scripts/with_server.py`, `scripts/audit-a11y.sh` |

## Reference Modules (12 Core Guides)

| Module | Use when | Path |
|---|---|---|
| **Design Process** | Pre-code decisions, surface modes, type/color craft, 35 AI-slop anti-patterns, copy rules, briefs & pre-launch check | `references/design-process.md` |
| **Anti-Template Layouts** | Escaping card grids on dashboards/consoles: form-from-question, poster type, rules over containers, honest charts | `references/anti-template-layouts.md` |
| **Design Tokens & Theming** | Authoring/extracting/linting `DESIGN.md`, Tailwind v4 plain `@theme` dark/light switching, OKLCH accent split | `references/design-tokens.md` |
| **Motion & Interaction** | GSAP 3.13+ (`ScrollTrigger`, `SplitText`, `Flip`, `Observer`) + Lenis, surface-mode motion posture, CSS scroll-driven recipes & jank fixes | `references/motion-and-interaction.md` |
| **UI Review & Polish** | Audit & Fix vs. Read-Only 3-proof mode, exact-value craft thresholds, baseline red flags, 15-dimension review | `references/ui-review-and-polish.md` |
| **UI Rebuild** | Full-app semantic-token rebuilds, dashboard overhaul modes, redesign planning, migration anti-patterns | `references/ui-rebuild.md` |
| **Accessibility** | WCAG 2.2 Level A/AA remediation, ARIA patterns, scanner verification rules, manual testing checklist | `references/accessibility.md` |
| **Browser QA & Perf** | Smoke tests, DOM measurements, click-path behavioral audits, Core Web Vitals, and fixing CLS | `references/browser-qa-and-perf.md` |
| **SEO & Architecture** | Single-file layered CSS architecture, 8-priority metadata/OG/JSON-LD checklist, curated library picks | `references/seo-and-architecture.md` |
| **Patterns Corpus** | Empirical layout, type, color, shape, component, and motion counts across 106 real-world sites | `references/patterns.md` |
| **Examples Catalog** | Index of 106 8B `DESIGN.md` studies (`references/examples/<slug>.md`) | `references/examples.md` |
| **Reference Design Systems** | Index of 54 real-world site CSS token studies (`templates/reference-design-systems/<site>.md`) | `references/reference-design-systems.md` |

## Bundled Portable Scripts (6 Tools)

| Script | Purpose |
|---|---|
| `scripts/a11y_scanner.py` | Static WCAG 2.2 scanner across HTML/JSX/TSX/Vue/Svelte/CSS (text or JSON output) |
| `scripts/contrast_checker.py` | WCAG 2.2 AA/AAA contrast checker (`#fg #bg`, `--batch` CSS, `--suggest`) |
| `scripts/audit-a11y.sh` | Automated live URL/file accessibility wrapper (`@axe-core/cli` + `pa11y` via `npx`) |
| `scripts/deadcode-audit.py` | Declared-vs-consumed audit for unused CSS classes, components, deps, and API types |
| `scripts/with_server.py` | Starts one or more local dev servers, waits for ports, runs a test command, cleans up |
| `scripts/fetch_example.py` | Fetches source HTML/AGENTS/DESIGN.md for an 8B study slug from `references/examples.md` |

## Non-Negotiable Craft Floor

1. **Examples are code studies, never templates.** Cross-pollinate 2–3 sources and close them before writing code.
2. **Adjectives are not decisions.** Replace "modern, clean, premium" with concrete type, color, layout, and spacing choices.
3. **Never invent facts** (prices, hours, reviews, stats, logos). Leave a visible `TODO` and ask the owner.
4. **Use plain `@theme` (not `@theme inline` with raw literals)** in Tailwind v4 so runtime `.dark` switching works.
5. **Choreograph motion — never ship flat static Persuade/Experience pages or lazy fade-up slop:** reach for **GSAP 3.13+ (`ScrollTrigger`, `SplitText`, `Flip`) + Lenis** for multi-scene choreography (gated on `prefers-reduced-motion`), while keeping keyboard and 100+/day UI actions instant.
6. **Prevent mobile overflow by default:** base `grid-cols-1`, `min-w-0` on flex/grid content children, and `overflow-x-auto` on tables and `<pre>`.
7. **Keep filter/tab/pagination state in the URL** and re-apply it when page props change, not only on query-string changes.
8. **Treat static a11y scanner findings as leads, not verdicts:** verify composed layout landmarks and resolve CSS custom properties before editing.
9. **Measure DOM numbers before trusting visual guesses:** compute contrast, overflow, and element counts in the browser.
10. **Match ambition to surface mode:** dashboards and tools open straight into usable content, not behind a 100vh marketing hero.
11. **Reject AI grid & layout slop by default:** no cookie-cutter 3-column icon-card grids, fake bento boxes, card-in-card nesting, icon-in-squircle filler, centered sparkle-pill heroes, or hover-lift on static cards (`references/design-process.md`, `references/anti-template-layouts.md`).
