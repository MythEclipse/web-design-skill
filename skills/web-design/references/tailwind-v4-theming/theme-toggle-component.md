# ThemeToggle Component (Next.js 16 App Router + Tailwind v4)

## Context

Production pattern for a dark-mode toggle in a Next.js 16 App Router project.
The skill's main body covers the `@theme inline` pitfall and the client-side
apply pattern (no inline `<Script>` in layout). This reference is the concrete
component + CSS used in the MCPedia web app (commit `1dd16eb`).

## CSS (`globals.css`)

```css
@import "tailwindcss";

/* Class-based dark variant in Tailwind v4: */
@custom-variant dark (&:is(.dark, .dark *));

/* Plain @theme (NOT @theme inline) so utilities reference var(--color-*). */
:root {
  --background: #ffffff;
  --foreground: #171717;
}
```

> `@custom-variant dark (&:is(.dark, .dark *))` is equivalent to
> `(&:where(.dark, .dark *))` (both match `.dark` and descendants). Use `:is()`
> for broad browser support; `:where()` has zero specificity.

## Component (`components/ThemeToggle.tsx`)

```tsx
"use client";

import { useEffect, useState } from "react";
import Link from "next/link";

const STORAGE_KEY = "mcpedia-theme";

export default function ThemeToggle() {
  const [dark, setDark] = useState(false);

  useEffect(() => {
    // Persist preference; default to system preference on first visit.
    const stored = localStorage.getItem(STORAGE_KEY);
    const initial =
      stored === "dark" ||
      (stored === null &&
        window.matchMedia("(prefers-color-scheme: dark)").matches);
    setDark(initial);
    document.documentElement.classList.toggle("dark", initial);
  }, []);

  function toggle() {
    const next = !dark;
    setDark(next);
    localStorage.setItem(STORAGE_KEY, next ? "dark" : "light");
    document.documentElement.classList.toggle("dark", next);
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

## Usage in layout

- Do **not** hardcode `dark` or `light` class on `<html>` in the root layout.
- Let `ThemeToggle`'s `useEffect` apply it client-side.
- Accept a brief FOUC (the skill notes this is preferable to hydration issues
  from inline theme scripts).

## Gotchas

- **FOUC**: The first render (SSR) has no `.dark` class → light theme. The
  `useEffect` applies `.dark` on mount. This is a brief flash, not a bug.
- **`matchMedia`**: Only works in browser (not SSR). Guard with `useEffect`.
- **Cookie banner overlap**: If a cookie consent banner overlaps the toggle,
  ensure z-index is sufficient.
- **Persisted class**: `localStorage` + `classList.toggle` on `<html>` is the
  canonical pattern; avoid `document.documentElement.setAttribute("data-theme", ...)`.
