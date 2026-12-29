# Design System Authoring

> *"A design system is not a collection of components. It's a collection of decisions."*

## When to Load This Skill

Load this skill when the user asks you to:
- "Buat design system documentation" / "Create design docs"
- "Deklarasikan folder design dengan full .md documentation"
- "Rombak design docs yang ada" / "Overhaul existing design docs"
- "Buat comprehensive design tokens"
- "Document design patterns and guidelines"
- Any task involving creating or restructuring design documentation for a project

## Phase 1: Codebase Audit

**Always start here.** Don't write a single design doc before understanding what exists.

```bash
# 1. Scan for existing design artifacts
find /path/to/project -type f \( -name "*.md" -o -name "DESIGN*" -o -name "*token*" -o -name "*theme*" \) | sort

# 2. List all directories to understand project structure
find /path/to/project -maxdepth 1 -type d | sort

# 3. Read ALL existing design/spec docs
# Use read_file to understand what's already documented and what's missing
```

**Key questions during audit:**
- Where are design docs currently? (docs/, services/*/, scattered?)
- Are they fragmented across multiple folders?
- Is there an existing DESIGN_TOKENS.md? What color space does it use?
- Are there hardcoded Tailwind colors instead of CSS variables?
- What animation libraries are in play? (Framer Motion, GSAP, CSS-only?)
- Is there a theme system? (dark mode? light mode?)

## Phase 2: Document Structure

Use a **hierarchical dependency graph** — each layer depends only on layers below it:

```
design/
├── _index.md                    # Master index + philosophy + dependency graph
├── core/                        # Foundation tokens (no dependencies on other docs)
│   ├── 01-color-system.md       # OKLCH/HCT, palette, semantic tokens, glass effects, severity
│   ├── 02-typography.md         # Fluid type scale, variable fonts, vertical rhythm
│   ├── 03-spatial-system.md     # 4px/8px grid, spacing scale, z-index, breakpoints
│   ├── 04-motion-system.md      # Timing/easing tokens, choreography, decision tree
│   └── 05-component-architecture.md  # Atomic design, component API, state management
├── patterns/                    # Reusable UI patterns
│   ├── 06-interaction-patterns.md
│   ├── 07-data-visualization.md
│   ├── 08-moderation-ui.md
│   ├── 09-state-machines.md     # Quad-state: idle→loading→success/error/empty
│   └── 10-responsive-system.md
├── services/                    # Per-service guidelines
│   ├── 11-frontend-ui.md        # Tailwind config, CSS architecture, WebSocket
│   ├── 12-backend-api-guidelines.md
│   └── 13-gateway-event-design.md
└── system/                      # Cross-cutting systems
    ├── 14-accessibility.md      # WCAG AA, keyboard, ARIA
    ├── 15-theme-architecture.md # CSS variable dark/light, data-theme attribute
    └── 16-sound-design.md       # Audio feedback manager
```

### _index.md Structure

Every design system needs a master index containing:
1. **Philosophy** — 2-3 core pillars that define the design approach (e.g., Glass & Light, Fluid Motion, Spatial Memory)
2. **Folder structure** — Complete layout with descriptions
3. **Dependency graph** — ASCII art showing reading order (must be acyclic)
4. **Design principles table** — Each principle with description and example
5. **Token quick reference** — CSS prefix mapping (e.g., `--clr-*`, `--sp-*`, `--fs-*`)
6. **Status table** — Every document with status (✅/🔄/❌) and priority (P0/P1/P2)

## Phase 3: Each Document's Anatomy

Every design doc should contain these sections in order:

### 1. Philosophy / Intro
```markdown
> *"Quote that captures the essence."*
— Author

## 🎯 Filosofi [Topic]

1. **Pillar one** — Detail
2. **Pillar two** — Detail
3. **Pillar three** — Detail
```

### 2. Technical Implementation
- **Use real CSS/TSX/TS code**, not pseudo-code
- CSS custom properties with OKLCH values
- TypeScript interfaces for component props
- CSS class definitions with variants
- Animation keyframes with easing curves

### 3. Decision Trees (for complex choices)

Use ASCII decision trees when there are multiple valid approaches:

```
Butuh warna untuk...
├── Surface → Gunakan --clr-surface-*
├── Text → Gunakan --clr-text-*
├── Interactive → 
│   ├── Button utama → --clr-primary
│   └── Button danger → --clr-ruby-500
└── Status indicator →
    ├── Success → --clr-emerald-*
    └── Error → --clr-ruby-*
```

### 4. Anti-Patterns Section (⚠️ CRITICAL)

Every doc MUST include an anti-patterns section. This is what separates good design docs from great ones. Use comparison format:

```markdown
### ❌ [Anti-Pattern Name]
```tsx
// ❌ JANGAN — reason why
<Badge className="bg-emerald-100" />

// ✅ Gunakan
<Badge variant="success" />
```
```

**Common anti-patterns to always check:**
- Hardcoded HEX/RGB/Tailwind colors instead of CSS variables
- Inline styles for dynamic values
- Color-only indicators (not accessible for color blindness)
- Missing focus indicators (`outline: none`)
- Truncated Y-axis on charts
- 3D charts
- Conditional ternary nesting > 2 levels
- Fixed-width containers
- Props drilling > 3 levels

### 5. References Section

```markdown
## 🔗 Referensi

| Sumber | Konsep |
|--------|--------|
| [OKLCH Color Picker](https://oklch.com/) | Color space visualization |
| [WCAG Contrast Checker](https://webaim.org/) | Verify contrast |
```

## Phase 4: Color System Architecture

Always use **OKLCH** color space — it's perceptually uniform:

```css
--clr-primary-500: oklch(0.55 0.175 255);  /* L C H */
```

### Color scale generation (50–950)

Generate 11-step scales using consistent L/C/H manipulation:
- L = lightness (0.18–0.985), C = chroma/saturation, H = hue
- Keep H constant within a palette, vary L and C
- 500 is the "base" color

### Semantic token mapping

Always map raw palette colors to semantic tokens:

```css
--clr-surface-base:     oklch(0.11 0.010 286);  /* Dark background */
--clr-text:             oklch(0.95 0.005 286);  /* Primary text */
--clr-primary:          var(--clr-primary-500);  /* Brand accent */
```

### Severity scale for moderation UIs

5 levels: `safe` → `low` → `medium` → `high` → `critical`
Each with: main color + background variant (15% opacity)

### Glassmorphism effects

```css
.glass {
  background: oklch(from var(--clr-surface-elevated) l c h / 0.6);
  backdrop-filter: blur(16px);
  border: 1px solid oklch(from var(--clr-border) l c h / 0.2);
}
```

## Phase 5: Typography System

- **Variable fonts preferred** (Outfit, Inter, JetBrains Mono) — single file for all weights
- **Fluid modular scale** using `clamp()`:
  ```css
  --fs-base: clamp(0.94rem, 0.94rem + 0.03vw, 1.00rem);
  --fs-h2:   clamp(1.50rem, 1.50rem + 0.12vw, 1.88rem);
  ```
- **Line height tokens**: tight(1.15), normal(1.5), relaxed(1.65), compact(1.25)
- **Font weight tokens**: light(300) through extrabold(800)
- **Vertical rhythm** on 4px baseline grid

### Type scale rationale

- 1.25 major third for desktop
- 1.125 minor third for mobile
- `clamp()` bridges between these smoothly

## Phase 6: Spatial / Grid System

- **4px base grid unit** with exponential scale
- **8px for layout, 4px for fine-tuning** (hybrid approach)
- **Z-index formal registry** — no arbitrary values like `z-[9999]`
- **Border radius scale**: none(0) → xs(4) → sm(6) → md(8) → lg(12) → xl(16) → full(9999)
- **Responsive breakpoints**: sm(640), md(768), lg(1024), xl(1280), 2xl(1536)

### Grid patterns

```css
.card-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
  gap: var(--sp-4);
}
```

## Phase 7: Motion System

### Timing tokens
```css
--dur-instant:  0ms;
--dur-fast:     150ms;   /* Hover, active */
--dur-normal:   250ms;   /* Default */
--dur-slow:     350ms;   /* Panel enter/exit */
--dur-glacial:  500ms;   /* Modal, drawer */
```

### Easing curves
```css
--ease-out: cubic-bezier(0.16, 1, 0.3, 1);
--ease-out-quint: cubic-bezier(0.22, 1, 0.36, 1);
--ease-in-out: cubic-bezier(0.65, 0, 0.35, 1);
```

### Motion decision tree
```
Elemen apa?
├── Hover/Interaksi → dur-fast + --ease-out + translateY(-2px)
├── Masuk halaman → dur-slow + stagger (40ms per item)
├── Keluar halaman → dur-normal + ease-in-out
├── Loading → infinite loop (shimmer 1.5s, glow-pulse 2s)
└── State change → dur-normal + --ease-out
```

### Reduced motion
```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```

## Phase 8: Component Architecture (Atomic Design)

```
Atoms → Molecules → Organisms → Templates
Button    Card        MessageCard   DashboardLayout
Badge     Modal       AudioViz      Sidebar
Input     Toast       StatsCard     Header
```

### Component API pattern
```tsx
interface ComponentProps {
  variant: 'default' | 'secondary' | 'destructive' | 'outline' | 'ghost';
  size: 'sm' | 'default' | 'lg' | 'icon';
  loading?: boolean;
  disabled?: boolean;
  children: ReactNode;
}
```

### State per component
Every component manages: Normal → Hover → Active/Focus → Disabled
± Loading, Error, Empty (data-dependent states via quad-state machine)

## Phase 9: State Machine Pattern

The **Quad-State Pattern** for all data-driven components:

```typescript
type DataState<T> =
  | { status: 'idle' }
  | { status: 'loading'; progress?: number }
  | { status: 'success'; data: T; timestamp: number }
  | { status: 'error'; error: Error; retryCount?: number }
  | { status: 'empty'; message?: string };
```

Transition: idle → loading → success | error | empty → (retry → loading) → idle

### Component state map
Predefine what each component shows for each state:
| Component | Loading | Error | Empty | Success |
|-----------|---------|-------|-------|---------|
| MessageFeed | Card skeletons | ErrorState + retry | Mascot | Message list |
| VoiceCards | Card skeletons | ErrorState | "No channels" | VoiceCard list |

## Phase 10: Theme Architecture

### CSS variable approach (not Tailwind dark: variants alone)

```css
[data-theme="dark"] {
  --clr-surface-base: oklch(0.11 0.010 286);
}
[data-theme="light"] {
  --clr-surface-base: oklch(0.97 0.002 286);
}
```

**Priority:** data-theme attribute > prefers-color-scheme > default

### Theme switching hook
```tsx
// Check localStorage first, then system preference
// Apply data-theme attribute to document.documentElement
// Components are theme-unaware — they just use CSS variables
```

⚠️ **CRITICAL**: Components must NEVER check the current theme. CSS variables handle all theme-specific rendering automatically.

## Pitfalls & Troubleshooting

### ❌ Starting to write without auditing
The most common mistake. Always read every existing design artifact first — you'll discover fragmented tokens, hardcoded colors, and inconsistencies that inform your architecture.

### ❌ Writing abstract documentation without code
Design docs without CSS/TSX/TS code examples are useless. Every concept must have a concrete implementation example.

### ❌ Skipping anti-patterns
Anti-patterns are where the real value lives. They document institutional knowledge that would otherwise take months to rediscover.

### ❌ Flat document structure
Core→Patterns→Services→System ensures acyclic dependencies. A flat list of 17 docs without hierarchy means readers don't know where to start.

### ❌ HSL over OKLCH
HSL is not perceptually uniform — a lightness of 50% in HSL does not correspond to 50% perceived brightness. OKLCH fixes this. Always use OKLCH for new design systems.

### ❌ Forgetting color-blind accessibility
Never use red-green as the sole differentiator. Always add icons/patterns/labels as secondary encoding.

### ❌ Overwriting old docs instead of creating new structure
Keep old docs for reference history but mark `design/` as the canonical source. This allows rollback if needed.

## Related Skills

- `references/design-system/design-system-authoring/bete-design-system-case-study.md` — worked example of this workflow (BETE: 19 scattered docs → one cohesive `design/` folder)
- `react-dashboard-theming` — Theme system implementation (narrower scope, covers the triple-bind pattern)
- `excalidraw` — Visual diagram creation (complementary for architecture diagrams)
- `design-md` — Google's DESIGN.md token spec format (different format, less comprehensive)
