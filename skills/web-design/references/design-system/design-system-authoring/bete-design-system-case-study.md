# Case Study: BETE Design System Overhaul

> *Concrete example from a real session — BETE project, Discord moderation dashboard*

## Context

**Project**: BETE — Discord moderation dashboard with voice recording, AI analysis, and real-time monitoring.
**Stack**: React 19 + TypeScript + Vite + Tailwind 4 + Framer Motion + GSAP + Three.js
**Previous state**: 19 fragmented documents across 3 folders (docs/, docs/superpowers/, services/*/)
**Goal**: Single cohesive `design/` folder with comprehensive, interconnected documentation

## Before: Fragmented Artifacts

| Location | Count | Content |
|----------|-------|---------|
| `docs/specs/` | 2 | "Frontend Major Refactor" (June 2026), "Anime UI Overhaul" (June 2026) |
| `docs/superpowers/plans/` | 16 | Scattered plans from May 2026 (aggressive-cleanup, media-music, selfbot-optimization, etc.) |
| `docs/superpowers/specs/` | 12 | Design specs matching the plans |
| `services/*/ARCHITECTURE.md` | 3 | Per-service architecture docs (backend, gateway, frontend DESIGN_TOKENS) |
| `services/frontend/DESIGN_TOKENS.md` | 1 | Token doc with known issues section listing 8+ hardcoded color problems |

**Problems identified:**
1. No single source of truth — designers had to read 5+ locations
2. HSL color space (not perceptually uniform)
3. Hardcoded Tailwind colors (emerald-100, amber-500, etc.)
4. Fragmented keyframes (some in CSS, some in tailwind.config.js)
5. Z-index values jumped from 50 to 9999 with no scale
6. No accessibility documentation
7. No sound design system
8. Light theme not supported

## After: 17-Document Hierarchy

### Structure
```
design/
├── _index.md           (161 lines — philosophy + dependency graph)
├── core/               (5 docs — foundation tokens)
├── patterns/           (5 docs — reusable patterns)
├── services/           (3 docs — per-service guidelines)
└── system/             (3 docs — cross-cutting systems)
```

### Key Improvements

| Aspect | Before | After |
|--------|--------|-------|
| Color space | HSL | OKLCH (perceptually uniform) |
| Font | Poppins (static) | Outfit (variable font) |
| Severity | 3 levels, hardcoded | 5 levels, OKLCH with backgrounds |
| Animations | Fragmented | Unified physics engine |
| Component arch | None | Atomic Design |
| State handling | Ternary nesting | Quad-state machine |
| Theme | Dark only | Dark/Light via CSS vars |
| Sound | None | Full sound design |
| A11y | Not documented | WCAG AA, keyboard, ARIA |
| Anti-patterns | None in docs | Every doc has anti-patterns |

### Anti-Patterns Discovered & Documented

1. **Hardcoded utility colors**: 10+ files using `bg-emerald-100`, `text-amber-700` directly
2. **`z-[9999]`**: Mascot chatbot at arbitrary z-index
3. **`bg-white` instead of `bg-card`**: Not theme-aware
4. **Glow-pulse keyframe in JS config only**: Not in styles.css
5. **Shimmer duration mismatch**: 1.5s in CSS vs 2s in Tailwind config
6. **3D charts**: In analytics section (removed per Tufte principles)
7. **Truncated Y-axis**: Would exaggerate differences
8. **Missing focus indicators**: Several interactive elements had `outline: none`

## Documents Created

| # | File | Lines | Focus |
|---|------|-------|-------|
| 01 | core/01-color-system.md | 383 | OKLCH palette, glass tokens, severity colors |
| 02 | core/02-typography.md | 371 | Outfit, fluid scale, vertical rhythm |
| 03 | core/03-spatial-system.md | 349 | 4px grid, breakpoints, z-index |
| 04 | core/04-motion-system.md | 552 | Physics, decision tree, reduced motion |
| 05 | core/05-component-architecture.md | 313 | Atomic design, component API |
| 06 | patterns/06-interaction-patterns.md | 151 | Micro-interactions, timing matrix |
| 07 | patterns/07-data-visualization.md | 171 | Chart types, color palette, drill-down |
| 08 | patterns/08-moderation-ui.md | 110 | Severity badges, queue, action confirmation |
| 09 | patterns/09-state-machines.md | 307 | Quad-state pattern, retry strategy |
| 10 | patterns/10-responsive-system.md | 288 | Mobile-first, container queries |
| 11 | services/11-frontend-ui.md | 327 | Tailwind config, glass utilities |
| 12 | services/12-backend-api-guidelines.md | 271 | REST patterns, error codes |
| 13 | services/13-gateway-event-design.md | 310 | Event schemas, Redis pub/sub |
| 14 | system/14-accessibility.md | 334 | WCAG AA, keyboard, ARIA patterns |
| 15 | system/15-theme-architecture.md | 282 | CSS vars, dark/light, switching |
| 16 | system/16-sound-design.md | 314 | Sound manager, preloading, settings |
| — | _index.md | 161 | Master index, dependency graph |

## Techniques Used

### Audit-first approach
Before writing any doc, every existing file was read to identify fragmentation patterns.

### Acyclic dependency graph
Each layer only depends on layers below it:
```
color → typography → spatial → motion → components → patterns → services → system
```

### Each doc follows same anatomy
1. Philosophy quote + 3 pillars
2. Technical implementation (real CSS/TSX)
3. Decision tree for complex choices
4. Anti-patterns section (⚠️ CRITICAL)
5. References section

### OKLCH color generation
Used `oklch(L C H)` format consistently. Primary hue = 255° (blue), neutral hue = 286°:
```css
--clr-primary-500: oklch(0.55 0.175 255);
--clr-neutral-500: oklch(0.62 0.015 286);
```

### Glassmorphism tokens
```css
--glass-bg:     oklch(0.15 0.015 286 / 0.6);
--glass-blur:   16px;
--glass-border: oklch(0.25 0.030 286 / 0.2);
```

### Quad-state machine
Replaced conditional ternary nesting with a standardized `DataState<T>` discriminated union type.
