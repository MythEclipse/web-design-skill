
# Next.js CI Build — make `next build` pass without a live database

When you add CI (GitHub Actions, etc.) to a Next.js App Router app, the build
step (`next build` / `turbo run build`) frequently fails in CI even though it
passes locally. The root cause is almost always that **`next build` does static
data collection at build time**, which imports your modules and renders pages —
and your code assumes a database / secrets are present at module load.

## The mental model

`next build` is NOT just a compile. For every route it runs "data collection":
- SSG pages (`export const dynamic = "force-static"`) and any
  `generateStaticParams()` are pre-rendered → their page components and
  `generateStaticParams()` results execute at build time.
- Any module imported by those pages is evaluated at build time (top-level
  code runs when the module is first imported).
- If that code queries Postgres, calls an embedding API, or throws when an env
  var is missing, the build aborts in CI (where there is no DB / no `.env`).

Local `next build` often "passes" only because your `.env` is present and the
DB is reachable. CI has neither → it fails. **CI is the source of truth for
build correctness**, not your local machine.

## Rules that prevent CI build failures

1. **Never throw at import / module-eval time.** Config guards like
   `if (!DATABASE_URL) throw new Error(...)`, or an embedding-provider
   constructor that throws when `EMBED_*` is unset, will crash `next build`.
   - The DB driver (postgres.js / drizzle) connects *lazily* on first query —
     so don't validate at import; let the connection fail with a clear error at
     request time if it's genuinely missing.
   - Move provider / env validation into the function that actually uses it
     (e.g. validate inside `embed()`, not in the constructor).
2. **DB-backed pages must be dynamic.** Any page that calls
   `getDocument` / `listDocuments` / `searchDocuments` at render time should set
   `export const dynamic = "force-dynamic"` so Next renders it on request, not at
   build. Drop `generateStaticParams()` if it forces a build-time DB query.
   - At small corpus scale request-time rendering is instant; you lose almost
     nothing and gain a build that needs no DB.
3. **`turbo run typecheck` compiles MORE than `next build`.** Turbo's typecheck
   task runs `tsc --noEmit` against the package tsconfig `include` (typically
   `**/*.tsx`), which covers files OUTSIDE `app/` (e.g. a stray `layout.tsx`
   left by `create-next-app` at the project root). `next build` ignores such
   files, so a broken stray file passes locally but fails CI.
   - Watch Next-version drift: `LayoutProps<"/">` (a Next 15 type) is GONE in
     Next 16 — a leftover scaffold using it breaks `tsc` / CI.

## A working Bun + GitHub Actions workflow

See `templates/nextjs/nextjs-ci-build/ci-bun-nextjs.yml` for a copy-and-modify starter. Key points:
- `oven-sh/setup-bun@v2` with a pinned `bun-version` (match the repo's local
  Bun version — mismatch causes subtle failures).
- `bun install --frozen-lockfile` then `bun run typecheck && bun run build`.
- Add an in-memory smoke test (needs no external services) as a third gate,
  e.g. `bun --cwd apps/mcp run smoke` for an MCP server.

## Verification loop (do this BEFORE pushing)

1. Reproduce CI locally by building WITH NO `.env` present:
   `mv .env /tmp/x && bun run build ; mv /tmp/x .env`.
   If it fails there, it will fail in CI — fix before pushing.
2. Push and `gh run watch <id>` to confirm green. Treat a red CI as a real bug,
   not a CI quirk.

## Pitfalls
- "It builds locally" is NOT evidence it builds in CI. Differing `.env` /
  reachable DB / stale turbo cache all mask build failures.
- `actions/checkout@v4` now warns about deprecated Node 20 (auto-forced to Node
  24) — harmless; bump to `@v5` only if you want the warning gone.
- Don't add a Postgres service to CI just to satisfy SSG — making pages dynamic
  is simpler and decouples deploy from build-time data.
- Beware the redirect loop when testing Next route handlers: a route at
  `app/api/x/route.ts` is served at the NO-trailing-slash canonical URL; posting
  to the trailing-slash variant 308s. A stale `next start` can also 308-loop
  between `/x` and `/x/` — restart the server after every `next build`.

## References
- `references/nextjs/nextjs-ci-build/next16-build-traps.md` — a condensed real-world reproduction
  (4 distinct CI failures + fixes) showing each rule above in practice.

---

## Original frontmatter (pre-merge)

```yaml
name: nextjs-ci-build
description: "Use when setting up CI for a Next.js app."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
```
