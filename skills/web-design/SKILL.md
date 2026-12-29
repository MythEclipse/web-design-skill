---
name: web-design
description: Design, build or audit web UI using 8B patterns.
version: 3.4.1
author: asepharyana, Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [web-design, frontend, html, css, animation, scroll-driven, typography, colour, layout, copy, accessibility, react, nextjs, vue, tailwind, gsap, p5js, browser-testing]
    related_skills: []
---

# Web Design

One umbrella for designing and building web pages and interfaces. It combines:

1. **A design method** distilled from 106 one-page sites at https://8b.com/templates/ (MIT, source-readable): decide type, colour, layout, one motion idea, section order and facts *before* writing code.
2. **The web-dev skills that used to live separately** in this Hermes (design process, design tokens, quality gates, platform guidance, frameworks, motion/creative code). Each is now `references/<name>.md`; its bundled files are under `references/<name>/`, `scripts/<name>/`, `templates/<name>/`, `assets/<name>/`.

Load `references/<name>.md` with `skill_view("web-design", "references/<name>.md")`.

Everything the skill teaches is in this folder: third-party skills are vendored under `references/third-party/` and their rules are read from the local files, never fetched from the network. When a reference file says "see the docs" or "fetch the guide", use the bundled copy named in that file; if no bundled copy exists, use the rules already in the file.

## When to Use

- Design or redesign a landing page, one-pager, portfolio, business site
- Build UI in React / Next.js / Vue / Nuxt / Angular / Vite / Leptos / Astro / Tailwind
- Critique, polish, or de-slop an existing interface; write DESIGN.md tokens
- Audit accessibility, metadata, click paths, or test the page in a browser
- Add scroll / GSAP / p5.js / Three.js motion
- Don't use for: backend APIs, project-specific frontends (GMW, MCPedia, Hermes desktop have their own skills)

## Design method (start here for any new page)

1. **Write the six decisions**: business + first action, typefaces by role, 3-5 colours with jobs, one motion idea in one sentence, section order + counts, facts to ask the owner. No hex/typeface/motion sentence yet → not ready to build. Details: `references/design-principles.md`.
2. **Study 2-3 sources** with a matching structure: `references/patterns.md` says which layout/motion pattern is idiomatic and lists example slugs; `references/examples.md` is the 106-template catalog (slug | trade | design idea | typefaces); full DESIGN.md study per slug in `references/examples/<slug>.md`; source via `scripts/fetch_example.py <slug> <dir>`. Take the mechanism, not the demo copy.
3. **Build static first** — tokens in `:root`, sections, mobile + desktop. Structure: `references/architecture.md`.
4. **Add the one motion idea** with CSS scroll-driven animation (`animation-timeline: view()`, `view-timeline`, `animation-range`), gated by `@supports` + `prefers-reduced-motion`. Recipes: `references/motion-patterns.md`.
5. **Write copy from facts** — a number, a place, a house rule; no words-in-threes, no unverifiable claims. Rules, brief/DESIGN.md/AGENTS.md/prompt templates: `references/copy-and-prompting.md`.
6. **Verify**: 375 and 1440 px, console clean, reduced-motion shows the full page, Tab reaches every control, forms wired, no demo facts left. Checklist in `references/design-principles.md`.

## Routing table — merged skills

### Design process, taste, critique
| skill | use when | load |
|---|---|---|
| claude-design | design a one-off HTML artifact (landing, deck, prototype), process + variants | `references/claude-design.md` |
| impeccable | design, critique, polish frontend interfaces; commands audit/polish/live/typeset; launcher `scripts/impeccable/impeccable` | `references/impeccable.md` |
| sketch | throwaway HTML mockups: 2-3 variants to compare | `references/sketch.md` |
| improve-ui | improve an existing UI design | `references/improve-ui.md` |
| anti-template-ui-composition | UI looks templated or card-heavy; reshape composition | `references/anti-template-ui-composition.md` |
| baseline-ui | opinionated UI baseline to prevent AI slop | `references/baseline-ui.md` |
| dashboard-rombak | rebuild a dashboard layout ground-up (Indonesian briefs) | `references/dashboard-rombak.md` |
| full-app-ui-rebuild | rebuild the UI of every page in an existing app on a semantic-token system (Tailwind v4), responsive sweep | `references/full-app-ui-rebuild.md` |
| popular-web-designs | 54 real design systems (Stripe, Linear, Vercel…) as tokens; templates in `templates/popular-web-designs/` | `references/popular-web-designs.md` |
| ui-skills-root | routing layer for UI skill categories (bundled table) | `references/ui-skills-root.md` |

### Tokens, design systems, theming
| skill | use when | load |
|---|---|---|
| design-md | author/validate/export Google DESIGN.md token specs | `references/design-md.md` |
| create-design-md | write a DESIGN.md in repository or URL mode | `references/create-design-md.md` |
| design-system | author, migrate or audit a design system; visual audit | `references/design-system.md` |
| tailwind-v4-theming | light/dark mode in a Tailwind v4 app | `references/tailwind-v4-theming.md` |

### Quality gates: a11y, metadata, motion perf, click paths, browser tests
| skill | use when | load |
|---|---|---|
| fixing-accessibility | fix UI accessibility issues | `references/fixing-accessibility.md` |
| fixing-metadata | fix title/meta/OG/SEO tags | `references/fixing-metadata.md` |
| fixing-motion-performance | fix janky or heavy motion | `references/fixing-motion-performance.md` |
| a11y-audit | audit web apps for WCAG/ARIA; scanner + contrast checker in `scripts/a11y-audit/` | `references/a11y-audit.md` |
| accessibility | build or audit accessible products | `references/accessibility.md` |
| click-path-audit | trace every user-facing button to its handler | `references/click-path-audit.md` |
| browser-qa | automate visual testing and UI QA | `references/browser-qa.md` |
| webapp-testing | test a web app of any stack (Playwright, decision tree) | `references/webapp-testing.md` |
| playwright-skill | create and run Playwright browser tests | `references/playwright-skill.md` |

### Platform guidance and extensions
| skill | use when | load |
|---|---|---|
| modern-web-guidance | modern HTML/CSS/JS best practices; 210 guides bundled in `references/modern-web-guidance/` | `references/modern-web-guidance.md` |
| chrome-extensions | build/debug/publish Chrome MV3 extensions | `references/chrome-extensions.md` |

### Frameworks and stacks
| skill | use when | load |
|---|---|---|
| frontend | frontend visual direction, React/Next patterns, SWR fetching, rebuild anti-patterns (umbrella) | `references/frontend.md` |
| nextjs | Next.js scaffold, CI, Turbopack, SSR live state, component vendoring | `references/nextjs.md` |
| react | React performance, testing, RN patterns, dashboard theming | `references/react.md` |
| vue-patterns | Vue 3 components and composition API | `references/vue-patterns.md` |
| nuxt4-patterns | Nuxt 4 routing, data, SSR | `references/nuxt4-patterns.md` |
| vite-patterns | Vite config, plugins, dev server, build, env/security | `references/vite-patterns.md` |
| angular-developer | Angular components, signals, forms, DI, routes | `references/angular-developer.md` |
| leptos-csr-dashboard | Leptos 0.6 CSR + Trunk + Tailwind dashboards | `references/leptos-csr-dashboard.md` |
| migrate-react-to-astro | migrate a React app to Astro islands | `references/migrate-react-to-astro.md` |
| ui-sdk | accessible React/Vue/Svelte/Solid interfaces with ui-sdk | `references/ui-sdk.md` |

### Motion and creative browser code
| skill | use when | load |
|---|---|---|
| gsap | GSAP tweens, timelines, ScrollTrigger, plugins, React/Vue | `references/gsap.md` |
| bang-motion | cinematic web motion graphics: explainer, opener, GSAP scenes | `references/bang-motion.md` |
| p5js | p5.js sketches: generative art, shaders, interactive, 3D | `references/p5js.md` |
| pretext | DOM-free text-layout browser demos | `references/pretext.md` |
| img2threejs | rebuild an image as a procedural Three.js model | `references/img2threejs.md` |

### Libraries and third-party skills
| skill | use when | load |
|---|---|---|
| libraries | what to reach for and when not to: motion, UI kits, icons, fonts, colour, charts, DnD, 3D, creative, state, testing — version/license/size/stars, verified 2026-12-18 | `references/libraries.md` |
| anthropic-frontend-design | Anthropic's `frontend-design`: visual direction, typography, avoiding templated defaults, writing in design | `references/third-party/anthropic-frontend-design/SKILL.md` |
| vercel-agent-skills | Vercel's `web-design-guidelines` (UI review rules), `react-best-practices` (70 rules), `composition-patterns`, `react-view-transitions`, `writing-guidelines` | `references/third-party/vercel-agent-skills/` |
| emilkowalski-skill | Emil Kowalski's design engineering: `emil-design-eng`, `animate`, `animate-expo`, `review-animations`, `improve-animations`, `find-animation-opportunities`, `remove-animations`, `learn-taste`, `gestures`, `interrupt-ui`, `fix-layout-shift`, `pick-ui-library`, `apple-design`, `animation-vocabulary`, `animation-performance`, `choreograph`, `break-ui`, `ui-research`, `prototype`, `ask-emil`, `ask-sonner`, `mobile-native`, `write-swift` | `references/third-party/emilkowalski-skill/` |
| taste-skill | `design-taste-frontend` 2.6: brief-specific art direction, references, library of palettes/directions/blocks/patterns, scripts, 43 references | `references/third-party/taste-skill/SKILL.md` |
| ui-ux-pro-max | searchable UI/UX data: 89 styles (80 searchable, 51 active), 194 palettes, 74 font pairings, 141 UX guidelines, 105 icons, GSAP presets, chart types, 23 stacks | `references/third-party/ui-ux-pro-max/SKILL.md` |
| sleek-design-mobile-apps | mobile app screens via Sleek API (needs `SLEEK_API_KEY`) | `references/third-party/sleek-design-mobile-apps/SKILL.md` |
| extract-design-system | extract tokens from a public website into starter files | `references/third-party/extract-design-system/SKILL.md` |
| jakubkrehel-skills | 17 review skills (8 `better-*` with exact values: better-typography, better-colors, better-motion, better-accessibility, better-layout, better-ui, better-interface, better-writing), plus interface-review, viewport-audit, build-design | `references/third-party/jakubkrehel-skills/` |
| addyosmani-agent-skills | frontend-ui-engineering, accessibility-engineering (+ audit-a11y.sh), performance-optimization, browser-testing-with-devtools | `references/third-party/addyosmani-agent-skills/` |
| gemini-demolab | Gemini frontend-design (3-size body, hero-or-not, colour beyond beige, verify visually) + nano-banana-parallax | `references/third-party/gemini-demolab/` |
| ibelick-skills | 15 UI Skills, including: extract-taste, refine-taste, improve-ui, create-design-md, device-frames, filming-software, photographing-software, component-canvas, session-reels | `references/third-party/ibelick-skills/` |
| iart-motion-skills | 9 motion craft skills for video/Remotion, including: animation-principles, motion-art-direction, color-motion, shot-composition, beat-sync-editing, logo-animation, remotion-video | `references/third-party/iart-motion-skills/` |
| mengto-web-design | 117 technique cards (dither-background, gooey-blob-system, threejs scroll worlds, editorial layouts, build-awwwards-quality-sites) + 9 `ui/` skills (no-ai-design-slop, audit-ai-design-slop, liquid glass) | `references/third-party/mengto-web-design/` |

### Study corpus (8B)
| file | contents |
|---|---|
| `references/design-principles.md` | six decisions in depth, type/colour/layout rules, 16 AI-slop tells, pre-launch checklist |
| `references/patterns.md` | **what the 106 sites actually do**: layout / section / type / colour / shape / component / motion patterns with counts and example slugs, plus anti-patterns |
| `references/motion-patterns.md` | 10 scroll-motion CSS recipes (+ kit), easing, the gate, inline kit |
| `references/architecture.md` | single-file structure: layers, tokens, `data-*` contract, measurement script, GSAP/Next variants |
| `references/copy-and-prompting.md` | copy rules, brief / DESIGN.md / AGENTS.md / prompt templates |
| `references/examples.md` | 106-template catalog + how to read the studies |
| `references/examples/<slug>.md` | full DESIGN.md per template (tokens, layout, motion per section) |
| `scripts/fetch_example.py <slug> <dir>` | optional: download one 8B template's source to study it (the 106 DESIGN.md studies are already local in `references/examples/`) |

Before building: `references/patterns.md` tells you which pattern is idiomatic for the trade and which examples to open; `references/motion-patterns.md` has the CSS for the motion one.

## Patterns at a glance (from the 106 studies; full tables in `references/patterns.md`)

**Layout**: full-bleed ground bands with a side gutter (66) or one max-width container (46); two-column section head — title left, lead right (16); asymmetric photo/text split 5:7 or 7:5 (45); alternating menu-board rows (23); sticky photo column beside a list (17); breakpoints ~900px then ~760px (95); fluid spacing `clamp(20px, 4.6vw, 72px)` (57); 8-10 sections per page (median 9, 74 studies).

**Type**: 2 faces is the default (60), 1 face 30, 3 faces 16; display ~100px median (up to 340px for one word) with line-height 0.9-1.0 and tracking −0.01 to −0.05em; body 17px; labels 13px caps only where informative; Inter is used 0 times. Top faces: Host Grotesk 26, TikTok Sans 15, Gabarito 13, Geist 12, Instrument Sans 9, Bricolage Grotesque 8.

**Colour**: 84 light grounds, 16 dark (of 100 studies with a hex `colors.surface` token); 8-10 tokens per page (`primary`, `secondary`, `surface`, `on-surface`, `neutral`, `tertiary`, `caption`, `hairline`, named `accent-*`); one saturated accent in small territory; 1px hairlines instead of cards.

**Shapes / components**: pill buttons (`rounded.full` = 999px, 89 studies) or square (0px); hard shadow or none (soft shadow in ~25 studies, usually one); `button-primary` + `input-field` (~48px high, 98 sites) on most sites; `nav-bar` 64px most common that hides on scroll down and returns on scroll up (59); cards only when the business's own shape is a card/cell/ticket.

**Motion (one idea, held)**: opening load animation (100); highlight / mark / ink / strike (96); draw a line or hairline (68); image scale-settle 1.1-1.3→1 (59); header hide on scroll (59); pile → deal / fan out (53); split words or letters (51); sticky stage + sideways track (50); cards stack and shrink (49); wipe / clip-path reveal (45); giant word fills screen then shrinks (10); headline lines rise (37); quarter turn / flip (34); sticky photo frame swapping per row (17); ground colour shift (10); endless CSS loop (~50; "marquee" appears in 0 studies).

## Pitfalls

- **Merged members are now references here, not standalone skills.** `skill_view("web-design", "references/<name>.md")` is how you load them; calling `skill_view` with an old member name (modern-web-guidance, nextjs, gsap, …) will fail.
- **"Full rombak" means every page.** When the user asks for a full UI rebuild, touch every page and shared component (auth, settings, admin tables, forms, empty states, error pages), not just the shell — and verify responsive overflow at 390 and 1440 px on every route. See `references/full-app-ui-rebuild.md`.
- **Adjectives are not decisions.** "Modern, clean, premium" → replace each with the fact behind it or cut it.
- **One motion idea, held.** Fade-up on everything is tell #11. Scroll motion must be optional: gate on `@supports` + `prefers-reduced-motion`; the finished layout must read without it.
- **Don't invent facts** (prices, hours, reviews, staff). Leave a TODO and ask.
- **Forms send nothing** until wired; links to `#` or the demo's business are unfinished.
- **Merged references use prefixed paths** (`references/<name>/…`, `scripts/<name>/…`) — resolve relative to this skill root. Impeccable's launcher lives at `scripts/impeccable/impeccable` (binary in `scripts/impeccable/bin/linux-x64/`).
- **modern-web-guidance guides** are bundled in `references/modern-web-guidance/` (210 files) — read them directly, no CLI or network needed.
- **Third-party pack index**: `references/third-party/README.md` maps job → local file and lists what each pack gives you. Every rule is bundled locally — never fetch rules from the network; if a vendored file mentions a doc URL, use the bundled copy named in the index.
- **Project-specific frontend skills stay separate**: `gmw-frontend-polish`, `gmw-frontend-design-system`, `mcpedia-frontend-patterns`, `dogfood`, `reticle` are not merged.
- **A single-column grid auto track overflows on mobile.** `grid` with only `lg:grid-cols-[200px_minmax(0,1fr)]` sizes its implicit column to max-content, so a long `<pre>`/curl line pushes the page past 390px (`documentElement.scrollWidth > clientWidth`). Always write the base `grid-cols-1` and put `min-w-0` on the content column (plus `overflow-x-auto` on the `<pre>`).
- **`pnpm add` inside one workspace package can leave sibling packages' `node_modules` stale.** The symptom is not an install error but cross-workspace inferred types collapsing to `{}` (e.g. an oRPC `queryOptions()` result) and sibling typechecks reporting missing modules. Run `pnpm install --frozen-lockfile` at the repo root before chasing those type errors.
- **Restyling a dashboard is not only tokens and typography.** If the dashboard is auto-generated, audit the generated panel list in the same pass: a 30-panel wall of identical raw-metric line charts still reads as garbage after a visual redesign. Curate it into overview stats, service sections, rates/p95/uptime/stat queries and a dense grid, and verify every panel query returns data through the query API. When browser auth blocks visual QA, fetch the dashboard API JSON and run each panel query over the last hour; do not claim the page is verified from build success alone.
- **Auth and error pages outside the main layout do not inherit shared layout props.** Pass props such as `version` and `storageMode` from the server for the login page, or guard them in the component; otherwise masthead/footer copy renders as `v` or `storage` with blank values. Check non-layout pages (login, error, welcome) after a shell rewrite, not only pages wrapped in `Layout`.
