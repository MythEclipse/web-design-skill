---
name: migrate-react-to-astro
description: Use when migrating React apps to Astro islands.
version: 1.0.0
---
# Migrate React → Astro (Islands Pattern)

## When to use

A project currently uses React (Vite/Next.js/CRA) with complex interactivity (WebSocket, AudioContext, streaming, heavy animations) and you want to adopt Astro for its static shell optimization, better CSS handling, and gradual adoption path — without rewriting any React code.

## The key insight

**Astro Islands** let you delegate 100% of client-side interactivity to React via `client:only="react"`. The React bundle hydrates on load just like a normal SPA, but Astro handles:
- The HTML shell (layouts, meta tags, anti-FOUC scripts, font preloading)
- CSS processing (Tailwind v4, PostCSS)
- Static asset optimization
- Routing at the static page level

You keep **every existing React component**, hook, and state management pattern. No rewrites.

## Migration steps

### 1. Install Astro + React integration

```bash
pnpm add astro @astrojs/react
# Remove old Vite-specific dependencies
pnpm remove @vitejs/plugin-react vite
```

### 2. Create `astro.config.mjs`

```js
import { defineConfig } from "astro/config";
import react from "@astrojs/react";

export default defineConfig({
  integrations: [react()],
  output: "static",
  server: { host: "0.0.0.0", port: 3000 },
  vite: {
    // Pass through any needed Vite config here
    server: { allowedHosts: [...] },
  },
});
```

### 3. Create layout shell (`src/layouts/BaseLayout.astro`)

The layout handles:
- HTML boilerplate: DOCTYPE, lang, charset, viewport
- Meta tags (OG, Twitter, theme-color)
- Font preconnect + stylesheet
- **Anti-FOUC inline script** (read localStorage, set `data-theme` before hydration; see the snippet below)
- `<slot />` for the React island content

```astro
---
const FONT_HREF = "https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&display=swap";
---
<!doctype html>
<html lang="id">
  <head>
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link href={FONT_HREF} rel="stylesheet" />
    <script is:inline>
      // Anti-FOUC: read localStorage, apply data-theme before hydration
    </script>
  </head>
  <body>
    <slot />
  </body>
</html>
```

### 4. Create page entry (`src/pages/index.astro`)

```astro
---
import BaseLayout from "../layouts/BaseLayout.astro";
import AppClient from "../App.client";
---
<BaseLayout>
  <AppClient client:only="react" />
</BaseLayout>
```

### 5. Create React island entry (`src/App.client.tsx`)

This replaces `main.tsx`. A named export function that wraps `<App />` with providers.

```tsx
import React from "react";
import App from "./App";
import { ToastProvider } from "./shared/ui";

export default function AppClient() {
  return (
    <React.StrictMode>
      <ToastProvider>
        <App />
      </ToastProvider>
    </React.StrictMode>
  );
}
```

### 6. Remove old Vite files

```
rm index.html vite.config.ts src/main.tsx
```

### 7. Update `package.json` scripts

```json
{
  "scripts": {
    "dev": "astro dev --host 0.0.0.0",
    "build": "astro build",
    "preview": "astro preview --host 0.0.0.0 --port 3000"
  }
}
```

### 8. Update `tsconfig.json`

- Set `"types": ["astro/client"]`
- Remove `"types": ["vite/client"]`

## Tailwind v4 with Astro

**Do not use `@astrojs/tailwind`** — it's designed for Tailwind v3. For Tailwind v4:

1. Keep your existing `postcss.config.js` with `@tailwindcss/postcss` plugin
2. CSS stays as `@import "tailwindcss"` in your stylesheet
3. Astro's Vite automatically picks up PostCSS from the project root
4. Import the CSS in your React island entry or layout

```css
/* src/styles.css */
@import "tailwindcss";

@layer base {
  /* your theme variables here */
}
```

## Anti-FOUC pattern (critical)

Astro renders the full HTML shell synchronously before React hydrates. For dark mode / theme persistence, use an inline `<script is:inline>` in the layout that runs BEFORE the page paints:

```html
<script is:inline>
  (function() {
    try {
      var stored = localStorage.getItem("your-theme-key");
      var theme = stored === "dark" ? "dark" : "light";
      document.documentElement.setAttribute("data-theme", theme);
      if (theme === "dark") document.documentElement.classList.add("dark");
    } catch (e) {}
  })();
</script>
```

## Common pitfalls

### Pitfall: Dev server port conflicts
The old Vite dev server and Astro both default to port 3000. Use `server: { port: 4321 }` if you need to run both alongside.

### Pitfall: CSS not applying
Tailwind v4 with PostCSS: ensure `postcss.config.js` exists with `@tailwindcss/postcss` plugin. Astro does NOT auto-inject `@import "tailwindcss"` — import it explicitly in your entry CSS.

### Pitfall: `client:only` hydration timing
`client:only="react"` means **no server rendering** — the component tree mounts entirely on the client. This is correct for SPA-heavy apps but means:
- No SSR benefit for SEO (acceptable for dashboard/admin apps)
- The React bundle is still large (~330KB gzipped for a full SPA)
- hydration happens after all scripts load, so show a loading state if needed

### Pitfall: Path aliases
If your project uses `@/` or `~/*` path aliases, register them in both `tsconfig.json` AND `astro.config.mjs` under `vite.resolve.alias`.

### Pitfall: `import.meta.env`
Astro supports `import.meta.env` for environment variables. Your existing `VITE_*` prefixed vars work if you add them to a `.env` file — Astro reads them automatically.

## Verification checklist

- [ ] `pnpm astro dev` starts without errors
- [ ] `pnpm astro build` produces `dist/` directory
- [ ] All tabs/panels render (Messages, Live, Dashboard, Settings)
- [ ] WebSocket connection establishes
- [ ] Theme toggling works without FOUC
- [ ] Font loads correctly (Outfit/Poppins/etc.)
- [ ] Animations (framer-motion) play correctly
- [ ] Audio context initializes (for voice/media features)
- [ ] Old Vite artifacts removed (index.html, vite.config.ts, main.tsx)
