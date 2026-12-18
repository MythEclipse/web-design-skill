# Third-party skills (vendored, studied, attributed)

Skills written by other people, kept here as reference because they say something the corpus and the merged skills do not. Each keeps its upstream license; the list below records source repo, commit, license and what was changed. Nothing here is authored by us.

| folder | upstream | commit (2026-12-18) | license | what it is | changes made |
|---|---|---|---|---|---|
| `anthropic-frontend-design/` | [anthropics/skills](https://github.com/anthropics/skills) `skills/frontend-design` | main @ 2026-12-17 | Apache-2.0 (LICENSE.txt) | Anthropic's frontend-design: ground in the subject, typographic restraint, 5 current AI-design clusters, plan → review → build → critique, writing in design | none (SKILL.md + LICENSE.txt only) |
| `vercel-agent-skills/web-design-guidelines/` | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) `skills/web-design-guidelines` | main @ 2026-12-11 | MIT (per skill frontmatter) | Vercel Web Interface Guidelines review: a11y, focus, forms, animation, typography, content, images — terse `file:line` findings | none; `references/command.md` is the pinned upstream snapshot (sha256 d246b026…) |
| `vercel-agent-skills/react-best-practices/` | same repo `skills/react-best-practices` | main @ 2026-12-11 | MIT | 70 React/Next performance rules in 8 priority categories, one file per rule in `rules/` | none |
| `vercel-agent-skills/composition-patterns/` | same repo `skills/composition-patterns` | main @ 2026-12-11 | MIT | React composition patterns: compound components, lifting state, no boolean prop proliferation, React 19 APIs | none |
| `vercel-agent-skills/react-view-transitions/` | same repo `skills/react-view-transitions` | main @ 2026-12-11 | MIT | React `<ViewTransition>`: shared element, Suspense reveal, list identity, state change, route change | REFERENCE.md links re-pointed to `references/…` |
| `vercel-agent-skills/writing-guidelines/` | same repo `skills/writing-guidelines` | main @ 2026-12-11 | MIT | review docs/prose against Vercel Writing Guidelines | none |
| `emilkowalski-skill/` | [emilkowalski/skill](https://github.com/emilkowalski/skill) | 82d613b (2026-12-17) | MIT | Emil Kowalski's 23 design-engineering skills: `emil-design-eng`, `animate`, `animate-expo`, `choreograph`, `review-animations`, `improve-animations`, `find-animation-opportunities`, `remove-animations`, `learn-taste`, `gestures`, `interrupt-ui`, `fix-layout-shift`, `pick-ui-library`, `apple-design`, `animation-vocabulary`, `animation-performance`, `break-ui`, `ui-research`, `prototype`, `ask-emil`, `ask-sonner`, `mobile-native`, `write-swift` | none (each skill keeps its SKILL.md + RECIPES/CATALOG/API files) |
| `taste-skill/` | [leonxlnx/taste-skill](https://github.com/leonxlnx/taste-skill) `skills/taste-skill` | bada7b7 (2026-12-17) | MIT | `design-taste-frontend` 2.6: brief-specific art direction, 43 references, 15 subskills, a library of directions/palettes/patterns/blocks/sites, 63 scripts, 46 MB of HTML/CSS demo assets (photos dir dropped: 65 MB) | `assets/photos/` excluded (65 MB stock photos, fetched on demand upstream) |
| `ui-ux-pro-max/` | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) `.claude/skills/ui-ux-pro-max` | 33026f9 (2026-12-18) | MIT | searchable UI/UX data + `scripts/search.py`: 80 styles, 194 palettes, 74 font pairings, 141 UX guidelines, 105 icons, GSAP presets, chart types, 23 stacks | none |
| `sleek-design-mobile-apps/` | [sleekdotdesign/agent-skills](https://github.com/sleekdotdesign/agent-skills) `skills/design-mobile-apps` | main @ 2026-11-30 | MIT | design mobile app screens via the Sleek REST API (needs `SLEEK_API_KEY`) | sibling guides (`designing.md`, `endpoints.md`, `implementing.md`, `styling/`) copied alongside |
| `extract-design-system/` | [arvindrk/extract-design-system](https://github.com/arvindrk/extract-design-system) | main @ 2026-09-05 | MIT | extract tokens from a public website into starter files | none |

## What to take from each (the rest is context)

- **anthropic-frontend-design**: the five "AI design cluster" tells (cream + serif + terracotta; near-black + acid green; broadsheet hairline; SaaS card kit; template chrome) and the "plan → review against brief → build → critique" pass. Overlaps our `design-principles.md`; theirs is terser and stronger on typography restraint and copy.
- **vercel web-design-guidelines**: the concrete review checklist (focus-visible, `transition: all`, curly quotes, tabular-nums, `min-w-0`, `autocomplete`, `text-wrap: balance`). Use as the code-review pass before launch.
- **vercel react-best-practices / composition-patterns / react-view-transitions**: performance rules (waterfalls, bundle, RSC, re-render) and the React View Transition pattern table (shared element → Suspense → list → state → route).
- **emilkowalski**: the animation decision framework — frequency gate (100+/day: never animate), purpose, easing direction (ease-out on enter), `scale(0)` ban, interruptibility, `transform-origin` from trigger, reduced-motion and hover gating shipping with the animation, tokens not invented curves. `pick-ui-library` and `learn-taste` are also useful.
- **taste-skill**: a working reference library for "distinctive direction": `library/directions.json`, `palettes.json`, `patterns.json`, `moves.json`, `sites.json`; `references/motion.md`, `effects-*.md`, `backgrounds.md`, `copy-tells.md`; runnable demo pages in `assets/` (sections, moments, moves, scenes).
- **ui-ux-pro-max**: the searchable CSVs (`data/ux-guidelines.csv`, `styles.csv`, `colors.csv`, `typography.csv`, `motion.csv`, `charts.csv`) and `scripts/search.py --domain <ux|style|color|typography|gsap|chart|stack>`.
- **sleek-design-mobile-apps / extract-design-system**: workflow examples for API-driven screen design and token extraction from a live URL.

## License note

All vendored skills are MIT or Apache-2.0; each folder carries its upstream LICENSE (or the license field in SKILL.md). Keep the license file when copying any of these out.
