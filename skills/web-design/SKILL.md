---
name: web-design
description: Design, build, review, and rebuild complex, high-craft, original web UIs — anti-monotony layouts, GSAP 3.13+ choreography, DESIGN.md tokens, light/dark theming, WCAG 2.2 accessibility, full-app rebuilds, and browser QA.
license: MIT
metadata:
  version: "6.7.0"
  author: asepharyana
---

# Web Design

A lean, universal, contradiction-free skill for designing, building, reviewing, and rebuilding original, high-craft web interfaces. Everything is local, self-contained, and uses standard relative paths.

## When to Use

- Design or redesign a landing page, portfolio, editorial site, tool, or dashboard
- Author, extract, lint, or export `DESIGN.md` tokens; implement runtime light/dark theming
- Escape generic card-grid templates with data-driven composition and clear typographic hierarchy
- Build complex GSAP 3.13+ choreography, interactive brand worlds, and multi-layered scroll motion
- Audit or fix WCAG 2.2 accessibility, SEO metadata, layout shifts (CLS), or click-path bugs
- Execute a full-app semantic-token UI rebuild or dashboard overhaul
- **Not for:** backend APIs, native mobile app toolchains, 3D modeling, or video editing

## Core Design Method (6 Steps)

1. **Write the six decisions & Pre-Build Complexity Budget** before coding: business + first action, typefaces by role, 3–5 colors with jobs, multi-scene motion choreography, section order + counts, missing owner facts, plus budget (`≥ 4` layouts, `≥ 1` polarity shift, `≥ 1` live artifact, `≥ 3` motion mechanics, `≥ 3.5x` type scale) (`references/design-process.md`).
2. **Study 2–3 different examples, then close them:** inspect `references/patterns.md`, `references/examples.md` (106 8B studies), or `references/reference-design-systems.md` (54 token studies). Borrow *different* mechanisms from each; never clone one verbatim.
3. **Build rich structure first** — multi-band varied layout, architectural rails/hairlines, ground-polarity shifts, semantic CSS tokens, and real embedded interactive artifacts, never a sparse static stub (`references/seo-and-architecture.md`, `references/design-tokens.md`).
4. **Choreograph multi-scene motion matched to surface mode:** use **GSAP 3.13+ (`ScrollTrigger`, `SplitText`, `Flip`, `Observer`, `quickTo`) + Lenis** across chapters on Persuade/Experience sites (or native CSS scroll-driven for zero-JS static HTML), always gated on `prefers-reduced-motion` (`references/motion-and-interaction.md`).
5. **Write copy from real facts** — active voice, specific CTAs, zero invented prices/stats/reviews (`references/design-process.md`).
6. **Verify in a real browser** across `360px`/`390px` mobile, `768px` tablet, and `1440px`/`1920px` full-screen desktop: zero horizontal overflow, unboxed desktop bands, clean console, visible focus, reduced-motion shows full content, and real DOM contrast (`references/browser-qa-and-perf.md`, `references/accessibility.md`).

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
| **Design Process** | Pre-code decisions, 18 complex design rules, complexity budget, surface modes, 39 AI-slop anti-patterns & pre-launch check | `references/design-process.md` |
| **Anti-Template Layouts** | Escaping card grids on dashboards/consoles: form-from-question, poster type, rules over containers, honest charts | `references/anti-template-layouts.md` |
| **Design Tokens & Theming** | OKLCH 5-step bg/card/surface color architecture, alpha borders, status triads, `DESIGN.md` & Tailwind v4 dark/light theming | `references/design-tokens.md` |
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

1. **Never ship a simple, flat, or monotonous website** *(applies to full pages, sites, and overhauls; keep targeted single-component bugfixes minimal and strictly scoped)*. Do not oversimplify, stub out complex sections, repeat the same layout grid across consecutive sections, or omit GSAP choreography for brevity. Maximize structural variety, typographic drama (`3.5x–6x` scale contrast), layered visual depth, real interactive artifacts, and multi-scene motion — only cut slop, never craft.
2. **Examples are code studies, never templates.** Cross-pollinate 2–3 sources and close them before writing code.
3. **Adjectives are not decisions.** Replace "modern, clean, premium" with concrete type, color, layout, and spacing choices.
4. **Never invent facts** (prices, hours, reviews, stats, logos). Leave a visible `TODO` and ask the owner.
5. **Use plain `@theme` (not `@theme inline` with raw literals)** in Tailwind v4 so runtime `.dark` switching works.
6. **Choreograph motion — never ship flat static Persuade/Experience pages or lazy fade-up slop:** reach for **GSAP 3.13+ (`ScrollTrigger`, `SplitText`, `Flip`) + Lenis** for multi-scene choreography (gated on `prefers-reduced-motion`), while keeping keyboard and 100+/day UI actions instant.
7. **Full-screen desktop & zero-overflow mobile across all devices:** desktop bands span `width: 100%` with fluid gutters (never box/frame the page; constrain only prose to `65–75ch`). On mobile (`320–430px`), enforce `grid-cols-1`/`minmax(0, 1fr)`, `min-w-0`, `overflow-x: clip`, `overflow-x-auto` on tables/`<pre>`, `≥ 44px` tap targets, and `≥ 16px` inputs.
8. **Keep filter/tab/pagination state in the URL** and re-apply it when page props change, not only on query-string changes.
9. **Treat static a11y scanner findings as leads, not verdicts:** verify composed layout landmarks and resolve CSS custom properties before editing.
10. **Measure DOM numbers before trusting visual guesses:** compute contrast, overflow, and element counts in the browser.
11. **Match ambition to surface mode:** dashboards and tools open straight into usable content, not behind a 100vh marketing hero.
12. **Cards are not banned — they must match the design system and content.** Use cards deliberately for discrete objects, live interactive artifacts, media/product tiles, or themed metaphors with calibrated OKLCH surfaces; only reject lazy default 3-column icon-in-squircle card grids, fake bento boxes, card-in-card nesting, centered sparkle-pill heroes, and hover-lift on static cards (`references/design-process.md`, `references/design-tokens.md`, `references/anti-template-layouts.md`).
