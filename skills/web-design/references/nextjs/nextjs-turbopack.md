
# Next.js and Turbopack

Next.js 16+ uses Turbopack by default for local development: an incremental bundler written in Rust that significantly speeds up dev startup and hot updates.

## When to Use

- **Turbopack (default dev)**: Use for day-to-day development. Faster cold start and HMR, especially in large apps.
- **Webpack (legacy dev)**: Use only if you hit a Turbopack bug or rely on a webpack-only plugin in dev. Disable with `--webpack` (Next.js 16) or `--no-turbopack` (earlier 15.x canaries).
- **Production**: In Next.js 16 `next build` uses Turbopack by default; Next.js 15 uses webpack unless `--turbopack` is passed.

Use when: developing or debugging Next.js 16+ apps, diagnosing slow dev startup or HMR, or optimizing production bundles.

## How It Works

- **Turbopack**: Incremental bundler for Next.js dev. Uses file-system caching so restarts are much faster (e.g. 5–14x on large projects).
- **Default in dev**: From Next.js 16, `next dev` runs with Turbopack unless disabled.
- **File-system caching**: Restarts reuse previous work; cache is typically under `.next`; no extra config needed for basic use.
- **Bundle Analyzer (Next.js 16.1+)**: Experimental Bundle Analyzer to inspect output and find heavy dependencies; enable via config or experimental flag (see Next.js docs for your version).

## Examples

### Commands

```bash
next dev
next build
next start
```

### Usage

Run `next dev` for local development with Turbopack. Use the Bundle Analyzer (see Next.js docs) to optimize code-splitting and trim large dependencies. Prefer App Router and server components where possible.

## Middleware File Naming

Next.js 16 introduced `proxy.ts` as the middleware filename, replacing the older `middleware.ts` convention:

- **Next.js 16+**: use `proxy.ts` at the project root
- **Pre-Next.js 16**: use `middleware.ts` at the project root

The filename change is tied to the **Next.js version**, not to which bundler (Turbopack or webpack) is in use. Check the installed `next` version in `package.json` (or `node_modules/next/package.json`) to pick the right filename.

**Do not flag `proxy.ts` as a misnamed or missing middleware file in Next.js 16 projects.** The file is correct and intentional. Suggesting a rename to `middleware.ts` will break middleware execution.

The `proxy.ts` file exports a default function that runs on every matched request; see `references/nextjs/` for the middleware patterns (auth redirects, header injection, rewrite/redirect).

## Best Practices

- Stay on a recent Next.js 16.x for stable Turbopack and caching behavior.
- If dev is slow, ensure you're on Turbopack (default) and that the cache isn't being cleared unnecessarily.
- For production bundle size issues, use the official Next.js bundle analysis tooling for your version.
- Server components must NOT reference `window` during render (e.g. `window.location.href` in `onKeyDown`). Doing so causes a SSR crash with 500 on the page. Use `<Link>` from `next/link` for client-side navigation instead.

### Tailwind v4 + `@tailwindcss/typography` (markdown content)

When rendering Markdown with `react-markdown` and the `prose` class for typography styling:

1. **Install both the plugin + remark-gfm:**
   ```bash
   bun add @tailwindcss/typography
   bun add remark-gfm
   ```

2. **Register the plugin in `globals.css` (NOT `tailwind.config.js`):**
   Tailwind v4 ignores `tailwind.config.js` by default. Use the `@plugin` directive directly in CSS:
   ```css
   @plugin "@tailwindcss/typography";
   ```
   **The plugin name is `@tailwindcss/typography`** (with a hyphen and slash), NOT `tailwindcss-typography` (which causes `Can't resolve 'tailwindcss-typography'`).

3. **Add `remarkGfm` to `ReactMarkdown`:**
   Without `remark-gfm`, GFM tables render as plain-text pipe characters instead of `<table>` HTML:
   ```tsx
   import remarkGfm from "remark-gfm";
   <ReactMarkdown remarkPlugins={[remarkGfm]}>{body}</ReactMarkdown>
   ```

4. **Wrap tables in `overflow-x-auto` for responsive scrolling:**
   Use a custom `components` render override for `table` to wrap it:
   ```tsx
   const components = {
     table: ({ node, ...props }) => <div className="overflow-x-auto"><table {...props} /></div>,
   };
   ```

### Dynamic server-rendered pages that fetch from a database

When a page fetches data from a database at request time (not available at build time), set:
```ts
export const dynamic = "force-dynamic";
```
This disables static rendering/SSG — without it, `next build` attempts to prerender the route at build time and crashes if the DB isn't available in CI.

### Server component + Client component boundary

Server components cannot use `useState`, `useEffect`, or `window`. For interactive UI (search input with keyboard handling), either:
- Use `<Link href="/search">` for navigation instead of client-side JS.
- Move interactive logic into a `use client` child component.

### `prose-lg` vs `prose`

Use `prose` (not `prose-lg`) with `@tailwindcss/typography` — `prose-lg` requires the plugin to be properly loaded. If you see tables not styling or a 500 error, check that the plugin directive is in `globals.css` and the import name is correct.

---

## Original frontmatter (pre-merge)

```yaml
name: nextjs-turbopack
description: Use when developing Next.js apps with Turbopack.
metadata:
  origin: ECC
```
