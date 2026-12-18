---
title: "Tailwind v4 + @tailwindcss/typography: plugin registration pitfall"
category: tech-stack
skill: tailwind-v4-theming
---

## Symptom

Markdown-rendered content (via `react-markdown`) renders without any `prose`
styles — tables have no borders/padding, headings lack spacing, paragraphs
have no margin, code blocks aren't styled. The `prose` / `prose-lg` classes
in the component's `className` produce no CSS output.

## Root cause

Two compounding issues:

1. **`@tailwindcss/typography` not installed or not registered.** The package
   must be explicitly added to `package.json`:
   ```bash
   bun add @tailwindcss/typography@latest
   ```

2. **Plugin registration differs in Tailwind v4.** In v3, you'd add it to
   `tailwind.config.js` → `plugins: [require('@tailwindcss/typography')]`.
   In v4, the `@tailwindcss/postcss` processor reads `tailwind.config.js`
   plugins array, BUT when the config uses ESM `export default {}` (no
   `require`), the typography plugin (which is CommonJS `module.exports`)
   fails to load silently.

   The **reliable v4 approach** is the `@plugin` CSS directive:
   ```css
   @import "tailwindcss";
   @plugin "@tailwindcss/typography";
   ```
   This is resolved at CSS parse time by the Tailwind v4 PostCSS processor
   and does not depend on the config file's module format.

## Fix (verified)

1. Install: `bun add @tailwindcss/typography@latest`
2. In `app/globals.css`, add `@plugin "@tailwindcss/typography";` at the top
   (after `@import "tailwindcss";`).
3. Remove any stale `tailwind.config.js` that tries to `require()` the plugin
   in an ESM context.
4. Optionally add custom dark-theme overrides:
   ```css
   .prose table {
     width: 100%;
     border-collapse: collapse;
     margin: 1.5rem 0;
     font-size: 0.9rem;
   }
   .prose th, .prose td {
     border: 1px solid var(--color-border);
     padding: 0.5rem 0.75rem;
     text-align: left;
   }
   .prose th {
     background: var(--color-elevated);
     color: var(--color-text-primary);
     font-weight: 600;
   }
   ```

## Related pitfall: remark-gfm for GFM tables

Even with `prose` styles active, `react-markdown` does NOT parse
GitHub-Flavored Markdown tables (`| col | col |`) unless `remark-gfm` is
installed and passed to `remarkPlugins`:

```bash
bun add remark-gfm@latest
```
```tsx
import remarkGfm from "remark-gfm";
<ReactMarkdown remarkPlugins={[remarkGfm]} rehypePlugins={[rehypeSlug]}>
  {source}
</ReactMarkdown>
```

Without `remark-gfm`, tables render as plain-text pipe characters inside
`<p>` tags — a confusing non-error.

## Verification

Check the built CSS for `prose table` selectors:
```bash
grep -c "prose table" .next/static/chunks/*.css
# Should be >= 1
```

Use browser DevTools to confirm `<table>` elements inside `.prose` have
`border-collapse`, `width`, `margin` styles applied.
