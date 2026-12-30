---
name: web-design
description: Design, build, and audit original, high-craft web UI.
version: 5.0.0
author: asepharyana, Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [web-design, frontend, html, css, animation, scroll-driven, typography, colour, layout, copy, accessibility, react, nextjs, vue, tailwind, gsap, p5js, browser-testing]
    related_skills: []
---

# Web Design

One unified, brand-free umbrella for designing, building, auditing, and shipping web interfaces. All guidance is bundled locally under purpose-named folders in `references/`, `scripts/`, `templates/`, and `assets/` — zero separate third-party silos, never fetched from the network. Upstream licenses and provenance live in `THIRD_PARTY_NOTICES.md`.

Load any guide with `skill_view("web-design", "references/<name>.md")`.

## When to Use

- Design or redesign a landing page, one-pager, portfolio, dashboard, or business site
- Build UI in React / Next.js / Vue / Nuxt / Angular / Vite / Leptos / Astro / Tailwind
- Critique, polish, or de-slop an existing interface; author/reconstruct `DESIGN.md` tokens
- Audit accessibility, SEO metadata, performance, click paths, or test in a real browser
- Add CSS scroll-driven, GSAP, UI animation craft, motion graphics/video, p5.js, canvas text, or procedural 3D
- Don't use for: backend APIs or project-specific frontends with their own skills

## Design method (start here for any new page)

1. **Write the six decisions**: business + first action, typefaces by role, 3–5 colours with jobs, one motion idea in one sentence, section order + counts, facts to ask the owner. Details: `references/design-principles.md`.
2. **Study 2–3 different code examples (then close them)**: inspect `references/patterns.md` and `references/examples.md` (106 code studies; optional source via `scripts/fetch_example.py <slug> <dir>`). Take *different* mechanisms from each — e.g., scroll/CSS math from one, typographic proportion from another, grid/information rhythm from a third. **Never clone one study 1-to-1** or repeat the same layout skeleton, palette, or font pair across projects; synthesize an original design from the brief.
3. **Build static first** — tokens in `:root`, sections, mobile + desktop. Structure: `references/architecture.md`.
4. **Add the one motion idea** with CSS scroll-driven animation (`animation-timeline: view()`, `view-timeline`, `animation-range`), gated by `@supports` + `prefers-reduced-motion`. Recipes + jank fixes: `references/motion-patterns.md`.
5. **Write copy from facts** — specific, plain, active voice; no filler. Rules, templates, and microcopy guides: `references/copy-and-prompting.md`.
6. **Verify**: 375 and 1440 px, console clean, reduced-motion shows the full page, Tab reaches every control, forms wired, no demo facts left.

## Routing table (35 purpose-named members + 5 core docs)

### Design direction, critique, prototypes & rebuild
| purpose | use when | load |
|---|---|---|
| visual-direction | art direction, design personas, type craft, taste extraction, style/palette/font DB (`references/visual-direction/style-database/scripts/search.py`), direction library | `references/visual-direction.md` |
| ui-critique-and-polish | interactive polish engine (`scripts/ui-polish-engine/impeccable`), 3-proof read-only audit, 15-dimension review & exact-value craft checks | `references/ui-critique-and-polish.md` |
| ui-baseline-and-review | anti-slop UI baseline, `file:line` review checklist, production UI engineering & anti-slop audits | `references/ui-baseline-and-review.md` |
| html-prototypes-and-decks | standalone HTML prototypes, slide decks, 2–3 sketch variants & product showcase tools | `references/html-prototypes-and-decks.md` |
| anti-template-layouts | escape card grids: data-driven UI forms, poster type, rules over containers | `references/anti-template-layouts.md` |
| ui-rebuild | full-app semantic-token rebuild, ground-up dashboard rombak, redesign planning (`scripts/ui-rebuild/deadcode-audit.py`) & anti-patterns | `references/ui-rebuild.md` |
| visual-techniques | 117+ self-contained visual effects, shaders, scroll worlds, parallax & UI technique cards | `references/visual-techniques.md` |

### Tokens, design systems & theming
| purpose | use when | load |
|---|---|---|
| design-tokens-spec | author, extract from live URL, reconstruct, lint, diff, and export Google `DESIGN.md` specs | `references/design-tokens-spec.md` |
| design-system | author, migrate, generate, or audit a design system (10-dimension rubric) | `references/design-system.md` |
| light-dark-theming | runtime light/dark mode in Tailwind v4 and React | `references/light-dark-theming.md` |
| reference-design-systems | 54 real-world site visual systems as HTML/CSS tokens (`templates/reference-design-systems/`) | `references/reference-design-systems.md` |

### Quality gates: a11y, SEO, performance, click paths & browser QA
| purpose | use when | load |
|---|---|---|
| accessibility | build, audit, and fix WCAG 2.2/ARIA issues; scripts in `scripts/accessibility/` | `references/accessibility.md` |
| seo-metadata | fix title/meta/canonical/OG/JSON-LD tags | `references/seo-metadata.md` |
| web-performance | Core Web Vitals, layout shift (CLS), asset & runtime optimization | `references/web-performance.md` |
| click-path-audit | trace every user-facing button to its handler and state side effects | `references/click-path-audit.md` |
| browser-qa | visual/functional browser QA, DevTools testing & local server helper (`scripts/browser-qa/with_server.py`) | `references/browser-qa.md` |
| playwright-testing | write, debug, and run Playwright browser test suites | `references/playwright-testing.md` |

### Platform, extensions & mobile
| purpose | use when | load |
|---|---|---|
| modern-web-platform | modern HTML/CSS/JS best practices (210 offline guides in `references/modern-web-platform/`) | `references/modern-web-platform.md` |
| chrome-extensions | build, debug, and publish Chrome MV3 extensions | `references/chrome-extensions.md` |
| mobile-ui-screens | design and implement mobile app screens via API workflow (requires `SLEEK_API_KEY`) | `references/mobile-ui-screens.md` |

### Frameworks & stacks
| purpose | use when | load |
|---|---|---|
| react | React patterns, 70 perf rules, composition, View Transitions, SWR/SSR seeding, WS/realtime, testing, RN, Astro migration | `references/react.md` |
| nextjs | Next.js scaffold, CI, Turbopack, SSR live state, component vendoring, hierarchical docs | `references/nextjs.md` |
| vue-nuxt | Vue 3 Composition API, Pinia, Router, and Nuxt 4 SSR/data/routeRules | `references/vue-nuxt.md` |
| vite | Vite config, plugins, HMR, env/security, build optimization | `references/vite.md` |
| angular | Angular components, signals, forms, DI, routes & testing | `references/angular.md` |
| leptos-dashboard | Leptos 0.6 CSR + Trunk + Tailwind dashboards | `references/leptos-dashboard.md` |
| headless-ui-components | unstyled accessible UI behavior primitives across React/Vue/Svelte/Solid/web | `references/headless-ui-components.md` |

### Motion, creative browser code & 3D
| purpose | use when | load |
|---|---|---|
| ui-animation-craft | UI animation decision framework, springs, gestures, choreography & review | `references/ui-animation-craft.md` |
| gsap | GSAP tweens, timelines, ScrollTrigger, plugins, React/Vue | `references/gsap.md` |
| motion-graphics-video | cinematic web motion graphics, explainers, openers & video/Remotion craft | `references/motion-graphics-video.md` |
| p5js-generative-art | p5.js sketches: generative art, shaders, interactive, 3D | `references/p5js-generative-art.md` |
| canvas-text-layout | DOM-free canvas text layout demos and obstacle reflow | `references/canvas-text-layout.md` |
| image-to-3d-procedural | rebuild a reference image as a procedural Three.js model | `references/image-to-3d-procedural.md` |

### Libraries & study corpus (8B)
| purpose | contents | load |
|---|---|---|
| web-libraries | what to reach for and when not to (motion, UI kits, icons, fonts, colour, charts, DnD, 3D, testing) | `references/web-libraries.md` |
| patterns | what the 106 sites actually do: layout, type, colour, shape, component & motion patterns | `references/patterns.md` |
| design-principles | six decisions in depth, type/colour/layout rules, 16 AI-slop tells, pre-launch checklist | `references/design-principles.md` |
| motion-patterns | 10 CSS scroll-driven motion recipes + animation jank performance fixes | `references/motion-patterns.md` |
| architecture | single-file structure: layers, tokens, `data-*` contract, GSAP/Next variants | `references/architecture.md` |
| copy-and-prompting | copy rules, brief/DESIGN.md/AGENTS.md templates & bundled writing/microcopy guides | `references/copy-and-prompting.md` |
| examples | 106 code & design studies (learn mechanisms, never clone; optional source via `scripts/fetch_example.py`) | `references/examples.md` |

## Pitfalls

- **Examples are code studies, never cookie-cutter templates.** Study how an example solves a CSS/motion/hierarchy problem, cross-pollinate ideas from 2–3 different sources, and author fresh code tailored to the brief — never copy a study's full layout, palette, or demo copy, and never reuse the same favorite example across projects.
- **Everything is local and brand-free.** All former separate/third-party packs are unpacked into purpose-named folders under `references/` — never fetch rules from the network, and see `THIRD_PARTY_NOTICES.md` for upstream licenses.
- **"Full rombak" means every page.** When the user asks for a full UI rebuild, touch every page and shared component (auth, settings, admin tables, forms, empty states, error pages), not just the shell — and verify responsive overflow at 390 and 1440 px on every route. See `references/ui-rebuild.md`.
- **Adjectives are not decisions.** "Modern, clean, premium" → replace each with the fact behind it or cut it.
- **One motion idea, held.** Fade-up on everything is tell #11. Gate scroll motion on `@supports` + `prefers-reduced-motion`.
- **Don't invent facts** (prices, hours, reviews, staff). Leave a TODO and ask.
- **A single-column grid auto track overflows on mobile.** Always write base `grid-cols-1` and put `min-w-0` on the content column (plus `overflow-x-auto` on `<pre>`).
- **`pnpm add` inside one workspace package can leave sibling packages' `node_modules` stale.** Run `pnpm install --frozen-lockfile` at the repo root before chasing `{}` cross-workspace type errors.
- **Auth and error pages outside the main layout do not inherit shared layout props.** Pass props explicitly or guard with fallbacks.
- **Treat static a11y scanner findings as leads, not verdicts.** Per-component scanners flag missing landmarks/skip-links on files that compose into a single layout, and `contrast_checker.py --batch` finds no pairs in token-based CSS; verify each finding in source and check actual resolved token pairs directly before editing. See `references/accessibility.md`.
- **Keep filter/tab state in the URL and re-apply it when page props change, not only on query-string changes.** Back/forward, shared deep links, and revisits otherwise show stale results while the URL claims otherwise.
- **Finish or kill intro GSAP timelines before live-data tweens start.** Intro tweens that write `textContent` overwrite newer React values when realtime props arrive mid-animation; gate every subsequent GSAP block on `prefers-reduced-motion`.
