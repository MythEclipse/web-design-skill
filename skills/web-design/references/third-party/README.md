# Third-party skills — what is integrated here and where the rules live

All the skills written by other people are copied into this folder in full; their rules are read from these local files, not from the network. This page is the index: what each pack contains, and which file to open for a given job. Provenance (source repo, commit, license) is kept at the bottom for attribution; each folder also carries its upstream LICENSE.

## Which pack for which job

| you need | open |
|---|---|
| one visual technique with code (dither background, gooey blob, scroll worlds, editorial layouts, marquee, liquid glass, no-AI-slop gate) | `mengto-web-design/<slug>/SKILL.md` — 117 technique cards + 9 under `ui/` |
| exact-value review pass: type, colour, motion, a11y, layout, icons, shadows, hit areas | `jakubkrehel-skills/better-*/SKILL.md` (typography, colors, motion, accessibility, layout, ui, interface, writing), `interface-review/`, `viewport-audit/` |
| animation decision framework + recipes (frequency gate, easing, duration, springs, interruption) | `emilkowalski-skill/emil-design-eng/SKILL.md`, `animate/SKILL.md`, `animate/RECIPES.md`, `choreograph/`, `review-animations/`, `improve-animations/`, `fix-layout-shift/`, `gestures/`, `pick-ui-library/`, `learn-taste/` |
| UI code review checklist (a11y, focus, forms, animation, typography, content, images) | `vercel-agent-skills/web-design-guidelines/SKILL.md` + `references/command.md` |
| React/Next performance (70 rules), composition, View Transitions | `vercel-agent-skills/react-best-practices/SKILL.md` + `rules/`, `composition-patterns/`, `react-view-transitions/SKILL.md` + `references/` |
| docs/prose review rules | `vercel-agent-skills/writing-guidelines/SKILL.md` + `references/command.md` |
| frontend visual direction, typography restraint, writing in design | `anthropic-frontend-design/SKILL.md` |
| Gemini-style frontend design (3-size body, hero-or-not, colour beyond beige) + parallax | `gemini-demolab/gemini-frontend-design.md`, `gemini-demolab/nano-banana-parallax/` |
| searchable UI/UX data: 89 styles (80 searchable, 51 active), 194 palettes, 74 font pairs, 141 UX guidelines, 105 icons, 23 stacks | `ui-ux-pro-max/SKILL.md`, `data/*.csv`, `scripts/search.py` |
| distinctive-direction library: palettes, directions, blocks, patterns, moves, sites + 43 references + scripts + demo HTML | `taste-skill/SKILL.md`, `library/*.json`, `references/`, `subskills/`, `scripts/`, `assets/` |
| production UI engineering, a11y audit script, perf patterns, DevTools testing | `addyosmani-agent-skills/frontend-ui-engineering/`, `accessibility-engineering/` (+ `scripts/audit-a11y.sh`), `performance-optimization/`, `browser-testing-with-devtools/` |
| taste extraction → refine; improve-ui; DESIGN.md reconstruction; device frames; filming/photographing software; canvases; session reels | `ibelick-skills/<name>/SKILL.md` |
| video/Remotion motion craft: animation principles, art direction, colour motion, shot composition, beat sync, logo animation, backgrounds | `iart-motion-skills/<name>/SKILL.md` |
| mobile screens via Sleek API (needs `SLEEK_API_KEY`) | `sleek-design-mobile-apps/SKILL.md` + `endpoints.md`, `designing.md`, `implementing.md`, `styling/`, `spec.json` |
| extract tokens from a live website | `extract-design-system/SKILL.md` (runs the in-page snippet, no CLI) |

## What each pack gives you (the integrated rules)

- **anthropic-frontend-design** — five "AI design cluster" tells (cream + serif + terracotta; near-black + acid green; broadsheet hairline; SaaS card kit; template chrome) and the plan → review against brief → build → critique pass. Strong on typography restraint and copy.
- **vercel-agent-skills** — the concrete review checklist (focus-visible, `transition: all`, curly quotes, `tabular-nums`, `min-w-0`, `autocomplete`, `text-wrap: balance`); 70 React/Next performance rules by impact (waterfalls, bundle, RSC, re-render, JS); composition patterns (compound components, lift state, no boolean prop proliferation, React 19 APIs); View Transitions pattern table (shared element → Suspense → list → state → route); writing rules (active voice, banned words easy/simple/quick/very/just/really, sentences under 20 words).
- **emilkowalski-skill** — animation decision framework: frequency gate (100+/day: never animate; keyboard-initiated actions never animate), purpose, ease-out on enter, `scale(0)` banned (start 0.95 + opacity), interruptibility, `transform-origin` from trigger, reduced-motion and hover gating ship with the animation, tokens not invented curves. Plus `pick-ui-library`, `learn-taste`, `review-animations`, `improve-animations`.
- **taste-skill** — reference library for "distinctive direction": `library/directions.json`, `palettes.json`, `patterns.json`, `moves.json`, `sites.json`, `stories.json`, `studied-moves.json`, `norms.json`; references on motion, effects, backgrounds, copy-tells, layouts, cards; runnable demo pages under `assets/`; 63 scripts.
- **ui-ux-pro-max** — searchable CSVs (`data/ux-guidelines.csv`, `styles.csv`, `colors.csv`, `typography.csv`, `motion.csv`, `charts.csv`, `ui-reasoning.csv`) and `scripts/search.py --domain <ux|style|color|typography|gsap|chart|stack>`.
- **jakubkrehel-skills (better-\*)** — the most exact review layer: outer radius = inner + padding, `oklch(0 0 0 / 0.1)` image outline, icon stroke 1.5px at 400 → 2.5px at 700, hit area 24×24 AA (44 touch / 40 desktop), `@media (hover: hover)`, `overscroll-behavior: contain`, focus ring 3:1, transitions not keyframes for reversible state, duration by size (tooltip 150ms → modal 350-450ms). Entry points: `better-interface/`, `interface-review/`, `viewport-audit/`.
- **addyosmani-agent-skills** — `frontend-ui-engineering` (production UI, WCAG, responsive), `accessibility-engineering` (+ `scripts/audit-a11y.sh`), `performance-optimization` (`references/optimization-patterns.md`, `references/shared/performance-checklist.md`), `browser-testing-with-devtools`.
- **gemini-demolab** — three-size body discipline (only h1 + wordmark exempt), ≤2 font families, no text <13px above the fold, sentence case for labels, ≤65ch prose, skip-the-hero rule for news/blogs/dashboards/docs, "explore colours beyond beige", verify the rendered page visually.
- **ibelick-skills** — taste extraction (`extract-taste` → a real-code taste canvas; `refine-taste`), `improve-ui` (audit → implementation plan, read-only), `create-design-md` (DESIGN.md reconstruction), `device-frames`, `filming-software`, `photographing-software`, `component-canvas`, `session-reels`, `create-canvas`, `ui-skills-root` (bundled routing table at `references/ui-skills-root.md`).
- **iart-motion-skills** — timing/easing vocabulary for motion design (`animation-principles`: emotional intent → visual narrative → physical weight, easing curves, 12 principles), `motion-art-direction`, `color-motion`, `shot-composition`, `beat-sync-editing`, `logo-animation`, `motion-background`, `remotion-video`, `after-effects`.
- **mengto-web-design** — 117 technique cards, each a self-contained recipe + demo for one effect (`dither-background` Bayer matrix, `gooey-blob-system` SVG filter blur + colormatrix, `build-threejs-scroll-worlds`, `scroll-scrubbed-*`, `progressive-blur`, `css-border-gradient`, `noise`/`paper` textures, `editorial-*` layouts, `build-awwwards-quality-sites` art-direction bar) and 9 `ui/` skills — `no-ai-design-slop` / `audit-ai-design-slop` (passive design gate + evidence-backed audit), liquid glass, segmented-field-menu. Open the one matching your pattern.
- **sleek-design-mobile-apps / extract-design-system** — API-driven screen design (OpenAPI spec bundled at `sleek-design-mobile-apps/spec.json`) and local token extraction from a live URL.

## Local-only rule

These packs are copied in whole. Where an upstream file told the agent to fetch rules or install a skill, the copy here carries the content inline: `modern-web-guidance` is 210 offline guides under `references/modern-web-guidance/`; `ui-sdk` docs are bundled flat at `references/ui-sdk/`; the Vercel review rules are `references/command.md` files; `extract-design-system` runs an in-page snippet instead of a CLI. Nothing in this folder asks the agent to download its own rules.

## Provenance (attribution only — the content is local)

| folder | upstream | commit (2026-12-18) | license |
|---|---|---|---|
| `anthropic-frontend-design/` | anthropics/skills `skills/frontend-design` | main @ 2026-12-17 | Apache-2.0 |
| `vercel-agent-skills/` | vercel-labs/agent-skills (web-design-guidelines, react-best-practices, composition-patterns, react-view-transitions, writing-guidelines) | main @ 2026-12-11 | MIT |
| `emilkowalski-skill/` | emilkowalski/skill (23 skills) | 82d613b (2026-12-17) | MIT |
| `taste-skill/` | leonxlnx/taste-skill `skills/taste-skill` (photos dir excluded: 65 MB) | bada7b7 (2026-12-17) | MIT |
| `ui-ux-pro-max/` | nextlevelbuilder/ui-ux-pro-max-skill | 33026f9 (2026-12-18) | MIT |
| `sleek-design-mobile-apps/` | sleekdotdesign/agent-skills `skills/design-mobile-apps` | main @ 2026-11-30 | MIT |
| `extract-design-system/` | arvindrk/extract-design-system | main @ 2026-09-05 | MIT |
| `jakubkrehel-skills/` | jakubkrehel/skills (17 skills, 8 `better-*`) | f8457b0 (2026-12-12) | MIT |
| `addyosmani-agent-skills/` | addyosmani/agent-skills (4 of 26 skills) | 57d90c8 (2026-12-02) | MIT |
| `gemini-demolab/` | google-gemini/demolab | 482f4ef (2026-12-08) | Apache-2.0 |
| `ibelick-skills/` | ibelick/skills (15 skills) | 9cbc21e (2026-12-11) | MIT |
| `iart-motion-skills/` | iart-ai/motion-design-skills (9 skills) | 1af5229 (2026-12-08) | MIT |
| `mengto-web-design/` | mengto/skills `agent-skills/web-design/` + `agent-skills/ui/` (demo media + bundled three.js not copied) | main @ 2026-12-17 | MIT |

Changes made on import: install instructions and "fetch the rules" steps removed (rules bundled locally); links between bundled skills re-pointed to local paths; `aiforui.dev` promo lines dropped; READMEs trimmed to the content index. Keep the upstream LICENSE file when copying any of these out.

License files: 10 of the 13 packs ship the upstream `LICENSE`. `vercel-agent-skills` declares `license: MIT` in each bundled skill's frontmatter instead of a single file; `sleek-design-mobile-apps` and `extract-design-system` ship no license file upstream — their license is recorded in the provenance table above and applies to the copies here.
