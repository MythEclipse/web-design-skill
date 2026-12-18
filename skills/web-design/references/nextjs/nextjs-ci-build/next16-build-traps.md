# Next 16 / Bun monorepo — `next build` CI failures & fixes

Condensed reproduction from a real session (MCPedia: Next 16.3.1 App Router,
Bun 1.3.14 monorepo, postgres.js + drizzle, OpenRouter embeddings via 9router).
`next build` passed locally (`.env` present, DB reachable, turbo cache warm)
but CI (no `.env`, no DB) failed 4 times. Each failure + the fix that held.

## Failure 1 — stray `create-next-app` layout uses removed Next type
- Symptom: `apps/web/layout.tsx(20,50): error TS2304: Cannot find name 'LayoutProps'`.
- Cause: a `layout.tsx` at the **project root** (outside `app/`) from the
  `create-next-app` scaffold used `RootLayout({ children }: LayoutProps<"/">)`.
  `LayoutProps` was removed in Next 16 ("This is NOT the Next.js you know" —
  the agent-rules block in `AGENTS.md` warns about this).
- Why local passed: `next build` only compiles `app/`; the stray file is
  ignored. But `turbo run typecheck` runs `tsc --noEmit` over `**/*.tsx`
  (whole package), so it compiles the stray file → CI fails.
- Fix: delete the stray `apps/web/layout.tsx` (the real layout is
  `apps/web/app/layout.tsx`). Dead, unreferenced file.

## Failure 2 — `DATABASE_URL` import-time throw
- Symptom: `Error: DATABASE_URL is not set` at module eval of `config/index.ts`
  during `next build` SSG data collection.
- Cause: `@mcpedia/config` threw `if (!DATABASE_URL) throw new Error(...)` at
  import. `next build` imports the module while collecting page data, before
  any `.env` exists.
- Fix: removed the throw. postgres.js connects lazily on first query, so a
  missing DATABASE_URL surfaces as a clear connect error at request time, not a
  build crash. (Also better for 12-factor: env is injected at runtime.)

## Failure 3 — embedding provider constructor throw
- Symptom: `OpenRouterEmbeddingProvider: missing EMBED_BASE_URL / EMBED_API_KEY / EMBED_MODEL`
  at module eval of `packages/search` (imported by `app/page.tsx`).
- Cause: the provider's **constructor** validated `EMBED_*` and threw. Same
  import-time-throw class as #2.
- Fix: moved the validation into `embed()` (runtime). Constructor no longer
  throws; build is safe. A missing config still errors clearly when a semantic
  search actually runs.

## Failure 4 — SSG page hits Postgres at build time
- Symptom: `Failed to collect page data for /[section]/[...slug]` →
  `AggregateError: ECONNREFUSED ::1:5432` (no DB in CI). Also `/` and `/search`.
- Cause: the doc page used `generateStaticParams()` + `getDocument`/`listDocuments`
  (SSG pre-render queries Postgres); home + search pages queried DB at render.
  `next build` runs these at build time.
- Fix: mark all three pages `export const dynamic = "force-dynamic"` and drop
  `generateStaticParams()` from the doc page. They now render at request time
  (instant at this scale) and need no DB at build. After this, `next build`
  with NO `.env` generates only `_not-found` + shell as static; everything
  else is `ƒ` (Dynamic).

## The verification that caught all of these
```bash
# Reproduce CI locally (no .env):
mv .env /tmp/x && bun run build ; mv /tmp/x .env
# If it fails there, it fails in CI. Fix before pushing.
```
Push + `gh run watch <id>` to confirm green. Treat red CI as a real bug.

## Local-pass / CI-fail gap summary
| Local passed because… | CI failed because… |
|---|---|
| `.env` present (DATABASE_URL/EMBED_* set) | no `.env` → import-time throws fire |
| Postgres reachable (imrnes :6432) | no DB → SSG data collection ECONNREFUSED |
| `next build` ignores stray `layout.tsx` | `tsc` (turbo typecheck) compiles it |
| warm turbo cache | fresh CI cache |
