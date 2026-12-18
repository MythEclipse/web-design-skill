# Design System Migration

## When to Use

- You need to rebrand an existing React + Tailwind UI from generic/legacy styling to a specific brand design system
- A design system spec exists (colors, typography, spacing, elevation, radius tokens)
- The project uses Tailwind CSS v3/v4 with CSS variables or OKLCH color tokens
- You're working bottom-up: tokens → utilities → primitives → composites → pages

**Do NOT use for**: greenfield projects (start from the design system directly), or when only adding a single component set (use component-specific skills).

**Framework-port mapping (check before committing):** shadcn-family libraries are framework-specific, not interchangeable. `shadcn-cssinjs` is React-only (StyleX + Base UI) — it cannot be installed into a SolidJS app. For SolidJS + Vite, use `solid-ui` (stefan-karger/solid-ui: Kobalte + corvu + Tailwind, same copy-paste ownership philosophy, shadcn token names). Verify the library's framework support from its repo/docs before planning the migration; a name containing 'shadcn' does not imply framework universality.

## Methodology — Bottom-Up Token Injection

The core principle: **never style a page before you've styled the atoms.** The correct order is:

```
CSS Custom Properties (foundation)
  → Tailwind @theme / config (utility bridge)
    → Shared UI Primitives (button, card, badge, input)
      → Widget-level Composites (header, sidebar, layout)
        → Feature Panels (dashboard, messages, live)
          → App shell (routing, providers)
```

Each layer relies on the one below it. Skipping a layer means inlining values, which defeats the purpose of a design system.

---

## Step-by-Step Workflow

### Step 1 — Token Audit

1. Read the design system spec (YAML/JSON/markdown) — extract:
   - Color palette (surface, primary, secondary, tertiary, semantic)
   - Typography scale (family, size, weight, line-height, letter-spacing)
   - Spacing rhythm (unit, xs, sm, md, lg, xl)
   - Radius hierarchy (sm, DEFAULT, md, lg, xl, full)
   - Elevation/shadows (sm, DEFAULT, md, lg)
   - Transition timing (duration + easing curve)
2. Read all existing UI primitives (`shared/ui/`) for the current color/token references.
3. Read `tailwind.config.*` to understand the current tailwind mapping.
4. Read `styles.css` or root CSS for `:root` variables.

### Step 2 — CSS Foundation (`styles.css`)

Create or rewrite `:root` with the design system's exact values.

**Key rules:**
- Use **hex values** (or HSL/OKLCH) directly — not references to other variables
- Each color role gets: DEFAULT, foreground/hover/active/soft variants
- Group by category: `/* ─── Primary — Brand Blue ─────────────────── */`
- Export a `@theme` block for Tailwind v4 utility mapping

**Example structure:**
```css
@layer base {
  :root {
    --primary: #23a1eb;
    --primary-foreground: #ffffff;
    --primary-soft: #e1f0fd;
    --primary-hover: #1a8fd9;
    /* ... */
    --radius-sm: 0.25rem;
    --radius: 0.5rem;
    /* ... */
  }
}

@theme {
  --color-primary: #23a1eb;
  --color-primary-foreground: #ffffff;
  /* ... */
}
```

### Step 3 — Tailwind Config Bridge

For Tailwind v3: extend `theme.colors`, `theme.borderRadius`, `theme.boxShadow`, `theme.fontFamily`, `theme.animation`, `theme.keyframes`.

For Tailwind v4: the `@theme` block in your CSS file does this — verify `@config` is at the top of `styles.css`.

**Critical mapping:** Ensure every design token is accessible both as a CSS variable (`var(--primary)`) AND as a Tailwind utility (`bg-primary`, `text-primary-foreground`).

### Step 4 — Shared UI Primitives

Update these files **one at a time** in dependency order:

1. `button.tsx` — map variant/style maps to hex values; ensure hover/active/focus states match the DS
2. `card.tsx` — radius, shadow, border color, hover elevation transition
3. `badge.tsx` — all variant colors (primary, secondary, tertiary, success, warning, error, outline)
4. `input.tsx` — background, border, focus glow (use `box-shadow` for the glow ring, not `outline`)
5. `tabs.tsx` — bg-muted, active-state white card, text colors
6. `select.tsx` — same pattern as input
7. `status-badge.tsx` — semantic status colors (flagged, clean, error, etc.)
8. `scroll-area.tsx` — thumb accent color
9. `skeleton.tsx` — shimmer background color
10. `toast.tsx` — type-specific border-left colors and icons

**IMPORTANT:** Remove any direct OKLCH/HCL color function calls — replace with the design system's exact hex values. Tailwind's `@theme` mapping ensures utilities still work.

### Step 5 — Widget-Level Composites

Update layout components that compose primitives:

- `Header.tsx` — brand logo, gradient text, status indicators with DS colors
- `Sidebar.tsx` — nav items with DS accent colors, active state styling, mascot/chat integration
- `DashboardLayout.tsx` — background, grid pattern opacity, max-width container
- Background/particle components — glow orb colors matching brand palette

### Step 6 — Feature Panels

Update feature-level code (`features/dashboard/`, `features/messages/`, etc.):

- Replace hardcoded color classes with DS equivalents
- Update page headers with DS typography classes
- Ensure card grids, tab panels, and loading states use DS primitives

---

## Pitfalls

- **Over-rounding:** `rounded-full` is for badges and pills ONLY. Buttons → `rounded-lg (1rem)`, Cards → `rounded-xl (1.5rem)`, Inputs → `rounded-lg (0.75rem)`. Over-rounding dilutes the professional-friendly balance.
- **Black text shortcut:** Never use `#000000` — use `#1a1a1a` (on-surface) or the DS equivalent. Pure black creates harsh contrast against brand colors.
- **Inconsistent transitions:** All interactive elements (button hover, card hover, input focus, nav link active) should share the same timing curve. Signature timing: `150ms cubic-bezier(0.4, 0, 0.2, 1)`.
- **Skipping @theme mapping:** If you only set `:root` CSS variables but forget to extend Tailwind's `@theme`, `bg-primary` and `text-foreground` will silently fall back to Tailwind defaults. Every token must be bridged.
- **Monofamily violations:** If the DS specifies a single typeface (e.g. Poppins), do NOT mix in other fonts. Apply `font-family: 'Poppins', sans-serif` globally, and override only where the DS explicitly allows.
- **Forgetting reduced-motion:** Always include `@media (prefers-reduced-motion: reduce)` block that kills animation durations. The DS's playful animations must not cause discomfort.
- **Icon color assumptions:** Lucide icons inherit `currentColor` — if a button icon disappears after rebranding, the parent's text color is likely `transparent` or unset. Explicitly set icon colors in interactive states.

---

## Verification

1. `npm run typecheck` — TS imports haven't broken (especially if you changed re-exports in `index.ts`)
2. `npm run build` — Vite/Rolldown bundle succeeds
3. Visual scan of each page: every interactive element has hover/focus/active states matching the DS
4. Contrast check: primary-foreground (#fff) on primary (#23a1eb) = 4.8:1 minimum
5. Search for leftover old color references:
   ```bash
   grep -rn "oklch(" src/  # should be zero
   grep -rn "#000" src/    # should only be in shadow rgba()
   ```

---

## Related Skills

- `references/design-system/design-system-migration/solid-ui-registry-install.md` — no-CLI copy-paste recipe for solid-ui into an existing SolidJS + Vite + pnpm app (registry JSON extraction, import rewrites, Kobalte API differences).

- `react-dashboard-theming` — dark mode theming with CSS variables (complementary; use on top of this when the DS requires dark mode)
- `refraktor` — larger architectural refactoring (use when the migration is bundled with a code restructure)
