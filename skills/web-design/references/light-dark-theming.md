---
name: light-dark-theming
description: "Runtime light/dark theming in Tailwind v4 and React."
---

# Tailwind CSS v4 & React Theming (runtime light/dark switching)

How to implement runtime light/dark mode in Tailwind v4 and React so a class or
`data-theme` swap on `<html>` actually re-skins the entire UI cleanly.

---

## 1. The #1 pitfall: `@theme inline` breaks runtime theme switching

In Tailwind v4, `@theme inline { ... }` **inlines the literal value into every
utility**. `bg-canvas` becomes `background-color: oklch(0.97 ...)` — NOT
`var(--color-canvas)`. Defining `.dark { --color-canvas: ... }` then has
**zero effect**: the toggle flips `.dark` on `<html>`, but computed styles never change.

Use plain **`@theme`** (no `inline`) for color tokens that switch at runtime:

```css
@import "tailwindcss";

/* Class-based dark variant in Tailwind v4 (:is() matches .dark and descendants) */
@custom-variant dark (&:is(.dark, .dark *));

/* Plain @theme (NOT @theme inline) so utilities reference var(--color-*) */
@theme {
  --color-canvas: oklch(0.97 0.005 250);
  --color-text-primary: oklch(0.25 0.02 250);
  --color-border: oklch(0.88 0.006 250);
}

.dark {
  --color-canvas: oklch(0.07 0.015 250);
  --color-text-primary: oklch(0.93 0.01 245);
  --color-border: oklch(0.25 0.008 286);
}
```

`@custom-variant dark (&:is(.dark, .dark *));` is equivalent to `(&:where(.dark, .dark *))`; `:is()` has broad support while `:where()` has zero specificity.

---

## 2. OKLCH Dual-Theme Tokens & Accent Split

OKLCH is perceptually uniform — lightness transitions stay smooth and chroma can be adjusted independently of lightness.

### Separate accent text from accent fill

A single accent token rarely works in both themes. A color that looks great as a button fill on a dark ground almost always fails contrast as text on a light ground. Split it into three roles:

| Token | Role | Dark | Light |
|---|---|---|---|
| `--signal` | Accent as **text**: links, status labels, focus ring, caret | `#c6f36b` | `#3d6606` |
| `--fill` | Accent as **fill**: buttons, swatches, selection | `#c6f36b` | `#c6f36b` |
| `--on-fill` | Ink placed on top of `--fill` | `#10120f` | `#10120f` |

### Per-item data accents on light grounds

When each item/bot/category carries a data-driven `--accent` chosen for dark grounds, mix it toward ink in light mode rather than overwriting the hue:

```css
:root[data-theme="light"] .item-accent-text {
  color: color-mix(in oklab, var(--accent, var(--signal)) 42%, var(--bone));
}
```

42% keeps the hue identity while hitting safe contrast (e.g., lime `#c6f36b` → 5.4:1, blue `#8ed8ff` → 6.1:1).

---

## 3. Stack-Aware Boot Script vs Client-Side Apply

**Non-Next SSR / Vite / Astro / Inertia / Rails / Django** — put a tiny blocking inline `<script>` in `<head>` before the bundle so there is zero flash (FOUC):

```html
<script>
  (function () {
    try {
      var theme = localStorage.getItem("app-theme");
      if (!theme) theme = matchMedia("(prefers-color-scheme: light)").matches ? "light" : "dark";
      var root = document.documentElement;
      root.dataset.theme = theme;
      root.classList.toggle("dark", theme === "dark");
      root.style.colorScheme = theme; // native scrollbars, date pickers, autofill
      var meta = document.querySelector('meta[name="theme-color"]');
      if (meta) meta.setAttribute("content", theme === "light" ? "#f7f9f1" : "#10120f");
    } catch (e) {}
  })();
</script>
```

Keep all three synchronized: `data-theme`/`.dark` class, `style.colorScheme`, and `<meta name="theme-color">`. Read the result inside React without re-deciding:

```ts
const initialTheme = (): Theme => (document.documentElement.dataset.theme === "light" ? "light" : "dark");
```

**Next.js App Router** — a `beforeInteractive` `<Script>` mutating `documentElement.classList` can break React hydration/event attachment (dev-mode clicks silently no-op). Do **not** let libraries like `next-themes` render `<script>` tags inside React 19's tree either (triggers `Encountered a script tag while rendering React component`). Apply the theme in a client `useEffect` instead and accept a brief FOUC:

```tsx
// layout.tsx: <html> WITHOUT hardcoded dark class, suppressHydrationWarning
"use client";
import { useEffect, useState } from "react";

const STORAGE_KEY = "app-theme";

export default function ThemeToggle() {
  const [dark, setDark] = useState(false);

  useEffect(() => {
    const stored = localStorage.getItem(STORAGE_KEY);
    const initial =
      stored === "dark" ||
      (stored === null && window.matchMedia("(prefers-color-scheme: dark)").matches);
    setDark(initial);
    document.documentElement.classList.toggle("dark", initial);
    document.documentElement.style.colorScheme = initial ? "dark" : "light";
  }, []);

  function toggle() {
    const next = !dark;
    setDark(next);
    localStorage.setItem(STORAGE_KEY, next ? "dark" : "light");
    document.documentElement.classList.toggle("dark", next);
    document.documentElement.style.colorScheme = next ? "dark" : "light";
  }

  return (
    <button
      onClick={toggle}
      aria-label="Toggle dark mode"
      className="text-sm border border-zinc-300 dark:border-zinc-700 rounded px-2 py-1 hover:bg-zinc-100 dark:hover:bg-zinc-800"
    >
      {dark ? "🌙" : "☀️"}
    </button>
  );
}
```

### `useTheme` Hook (`light` / `dark` / `system`)

```tsx
export type Theme = "light" | "dark";
export type ThemeMode = Theme | "system";

function applyTheme(theme: Theme) {
  const root = document.documentElement;
  root.setAttribute("data-theme", theme);
  root.classList.toggle("dark", theme === "dark");
  root.style.colorScheme = theme;
}

export function useTheme() {
  const [mode, setModeState] = useState<ThemeMode>(loadThemeMode);
  const theme = useMemo(() => (mode === "system" ? getSystemTheme() : mode), [mode]);

  useEffect(() => { applyTheme(theme); }, [theme]);

  useEffect(() => {
    if (mode !== "system") return;
    const mq = window.matchMedia("(prefers-color-scheme: dark)");
    const handler = () => applyTheme(resolveTheme("system"));
    mq.addEventListener("change", handler);
    return () => mq.removeEventListener("change", handler);
  }, [mode]);

  return { theme, mode, setMode: setModeState, isDark: theme === "dark" };
}
```

*(In repos that forbid React hooks, hold `{ mode, resolved }` in a TanStack `Store` and call `startTheme()` before `createRoot` to sync with `matchMedia` and cross-tab `storage` events.)*

---

## 4. Glass/Overlay Overrides, `::placeholder`, SVG & `@tailwindcss/typography`

- **Glass / overlays** need per-theme variants reading `var(--color-*)`:
  ```css
  .glass-intense {
    background: oklch(1 0 0 / 0.75);
    border: 1px solid oklch(0.2 0.02 250 / 0.12);
    box-shadow: 0 8px 32px oklch(0.2 0.02 250 / 0.12);
  }
  .dark .glass-intense {
    background: oklch(1 0 0 / 0.08);
    border: 1px solid oklch(1 0 0 / 0.12);
    box-shadow: none;
  }
  ```
- **Avoid `* { transition: ... }` globally** — it animates unrelated hovers and layout changes. Scope color transitions to surfaces or toggle a temporary `[data-theme-switching] *` attribute.
- **`::placeholder` does not inherit tokens**: set `::placeholder { color: var(--ink-quiet); opacity: 1 }` so it passes contrast in both themes.
- **SVG token colors belong in `style`**: use `style={{ stroke: "var(--color-border)" }}` instead of presentation attributes when switching themes dynamically.
- **`@tailwindcss/typography` in Tailwind v4**: ESM configs silently fail to load CommonJS `require('@tailwindcss/typography')`. Use the CSS directive instead:
  ```css
  @import "tailwindcss";
  @plugin "@tailwindcss/typography";
  ```
  For GFM tables in `react-markdown`, also install and pass `remark-gfm` (`<ReactMarkdown remarkPlugins={[remarkGfm]} ... />`). Verify with `grep -c "prose table" .next/static/chunks/*.css`.

---

## 5. Audit Checklist (Adding Light Mode to a Dark-Only App)

- `grep -rn "bg-white\|text-white\|oklch(1 0 0" src/` — white-alpha chips/rows vanish on light canvas; replace with semantic tokens.
- Charts (recharts/SVG): replace hardcoded `oklch(1 0 0 / 0.05)` grid lines with `var(--color-border)`.
- Fullscreen overlays (lightbox, search overlay, modal backdrops) staying dark in both modes is **correct**.
- **Measure contrast in BOTH themes**: `getComputedStyle` may return `oklab(...)` for `color-mix()` — convert to linear sRGB before calculating ratio (naive regex parsing reports fake 20:1 ratios).
- Check responsive widths (`320`/`360`/`390`/`768`/`1440`), `200%` text zoom, and `>=44px` touch targets on theme toggles.

## 6. Verify with a Static Build (Not Dev Mode)

```bash
cd out && python3 -m http.server 4401
# In browser: toggle theme -> verify class + colorScheme + localStorage change,
# reload keeps choice, clear storage and toggle OS prefers-color-scheme -> updates live.
getComputedStyle(document.body).backgroundColor
```

Also confirm both palettes exist in the shipped CSS (`--color-canvas` appears twice: light and dark values).

## Related References

- `references/ui-rebuild.md` — full-app semantic-token rebuild across every page
- `references/accessibility.md` — contrast ratio tooling (`scripts/accessibility/contrast_checker.py`)
