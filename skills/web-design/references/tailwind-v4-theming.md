---
name: tailwind-v4-theming
title: Tailwind CSS v4 theming (light/dark mode switching)
category: tech-stack
description: Use when adding light/dark mode to a Tailwind v4 app.
trigger: User wants light mode, dark mode toggle, theme switching, or runtime re-skinning in a Tailwind v4 (or v3 with @theme) app.
---

# Tailwind CSS v4 Theming (runtime light/dark switching)

How to add runtime light/dark mode to a Tailwind v4 project so a class swap on
`<html>` actually re-skins the whole UI.

## The #1 pitfall: `@theme inline` breaks runtime theme switching

In Tailwind v4, `@theme inline { ... }` **inlines the literal value into every
utility**. `bg-canvas` becomes `background-color: oklch(0.97 ...)` — NOT
`var(--color-canvas)`. So defining a `.dark { --color-canvas: ... }` override has
**zero effect**: utilities already carry the hardcoded light value. Symptom: toggle
adds/removes the `.dark` class on `<html>`, computed style never changes.

Use plain **`@theme`** (no `inline`) for color tokens you need to switch at runtime.
With `@theme`, utilities reference `var(--color-*)`, and a `.dark` class override of
the custom property re-skins the whole subtree instantly.

```css
/* Light = :root defaults (Tailwind emits these from @theme) */
@theme {
  --color-canvas: oklch(0.97 0.005 250);
  --color-text-primary: oklch(0.25 0.02 250);
  /* ... */
}

/* Dark overrides — must be CSS custom-property assignments, works because
   utilities reference var(--color-*) */
.dark {
  --color-canvas: oklch(0.07 0.015 250);
  --color-text-primary: oklch(0.93 0.01 245);
}
```

`@custom-variant dark (&:is(.dark *));` stays as-is — it controls which utilities
get a `dark:` variant, separate from the variable swap above.

## Layout: inline theme script vs client-side apply

> See `references/tailwind-v4-theming/theme-toggle-component.md` for a complete, production-ready
> `ThemeToggle` component + `@custom-variant` CSS pattern (Next.js App Router
> + Tailwind v4).

The "no inline script" rule below is **Next.js App Router hydration-specific**.
In a server-rendered non-Next stack (Inertia/Laravel, Rails, Django) the opposite is
better: put a tiny blocking inline script in the `<head>` before the bundle that
adds `.dark` to `document.documentElement` from `localStorage.theme` or
`prefers-color-scheme`, plus `<meta name="color-scheme" content="light dark">`.
No FOUC, no hydration issue because there is no React hydration of `<html>`.
The React toggle then only reads `document.documentElement.classList.contains('dark')`
in an effect and flips class + localStorage. Do not apply either rule blindly —
pick by stack. See `references/full-app-ui-rebuild.md`.

In Next.js App Router, a `beforeInteractive` `<Script>` that touches `document.documentElement` classList can
make React skip hydration/event attachment (dev-mode nav buttons go dead; hard to
diagnose — no console errors, `window.next` exists but clicks do nothing). Apply the
theme in a client `useEffect` instead:

```tsx
// layout.tsx: <html> WITHOUT hardcoded dark class, suppressHydrationWarning
// top-nav / theme component:
const [theme, setTheme] = useState<"light" | "dark">("light");
useEffect(() => {
  const stored = localStorage.getItem("theme");
  const initial = stored === "dark" ? "dark" : "light";
  setTheme(initial);
  document.documentElement.classList.remove("light", "dark");
  document.documentElement.classList.add(initial);
}, []);
const toggle = () => {
  const next = theme === "dark" ? "light" : "dark";
  setTheme(next);
  localStorage.setItem("theme", next);
  document.documentElement.classList.remove("light", "dark");
  document.documentElement.classList.add(next);
};
```

Accept a brief FOUC (flash of default theme) — correctness of hydration beats it.
Persist to `localStorage` so reload keeps the choice.

## Glass / overlay utilities need per-theme variants

Custom utility classes (`.glass`, `.glass-intense`, etc.) should read `var(--color-*)`
for background/border/shadow, and get a `.dark .glass-intense { ... }` override when
the light default (e.g. near-white card) reads wrong on dark.

```css
.glass-intense {
  background: oklch(1 0 0 / 0.75);          /* light: white card */
  border: 1px solid oklch(0.2 0.02 250 / 0.12);
  box-shadow: 0 8px 32px oklch(0.2 0.02 250 / 0.12);
}
.dark .glass-intense {
  background: oklch(1 0 0 / 0.08);           /* dark: translucent white */
  border: 1px solid oklch(1 0 0 / 0.12);
  box-shadow: none;
}
```

## Audit checklist for adding light mode to a dark-only app

- `grep -rn "bg-white\|text-white\|oklch(1 0 0" src/` — white-alpha chips/rows are
  invisible on light canvas; swap to `bg-glass-bg`/`var(--color-...)` tokens.
- Charts (recharts/SVG): grid lines hardcoded `oklch(1 0 0 / 0.05)` vanish in light;
  use `var(--color-border)`.
- Fullscreen overlays (lightbox, search overlay, modal backdrops) staying dark in
  both modes is CORRECT — don't "fix" them.
- Components already carrying `dark:` variants (badges, selects) are fine; verify
  the non-dark default reads well on light.

## Verify with a static build, not dev mode

Dev mode under some headless/CDP browser setups does NOT hydrate (nav buttons dead,
click handlers no-op) even though scripts load — this is an environment artifact, not
an app bug. Verify theming against a real static export / production build:

```bash
# static export already built: serve it and check computed styles
cd out && python3 -m http.server 4401
# in browser: set class on <html>, then read computed style:
getComputedStyle(document.body).backgroundColor   # light: lab(96.5…) / dark: lab(0.3…)
```

Also confirm both palettes exist in the shipped CSS (`--color-canvas` appears twice:
light hex + dark hex).

## Related

- `references/tailwind-v4-theming/theme-toggle-component.md` — complete `ThemeToggle`
  component + `@custom-variant` pattern (Next.js App Router; `layout.tsx` drops the
  inline theme script, the top-nav applies the class client-side).
- Nix deployments → the `nix-deployment` skill (its `nix-flake-path-source-leaks.md` guide) — if the themed
  frontend is built via Nix, filter build artifacts from `path:` sources so old
  chunks/UI stop being served.

- `references/tailwind-v4-theming/typography-plugin-registration.md` — `@tailwindcss/typography`
  plugin registration in v4 (`@plugin` directive vs `tailwind.config.js` plugins
  array), plus `remark-gfm` for GFM table rendering. Essential when the markdown
  prose content (tables, headings, code) renders unstyled.
