
# Next.js production scaffold — wiring a blank create-next-app into a starter

Turning a fresh `create-next-app` (Next 16, App Router, Tailwind v4, Bun) into
an opinionated production template: deps, providers, toolchain, auth, typed API
client, syntax highlighting, CI, Docker, E2E. Version-verified 2026-09.

## Sequence (order matters — each step unblocks the next)

1. **Install deps.** `bun add` the runtime set (react-query, react-hook-form+zod,
   zustand, ky, openapi-fetch, better-auth, react-markdown, shiki, recharts,
   next-themes, nuqs, sonner, cmdk, vaul, embla, motion, date-fns, tailwind-merge,
   clsx, cva, lucide-react) and `bun add -d` (vitest, testing-library incl.
   jest-dom, jsdom — vitest needs it, @playwright/test, prettier +
   prettier-plugin-tailwindcss, husky, lint-staged).
2. **Wire providers** in a client `components/providers.tsx` mounted in
   `app/layout.tsx`: QueryClientProvider + ThemeProvider (next-themes,
   `suppressHydrationWarning` on `<html>`) + `NuqsAdapter` (nuqs 2 exports
   `nuqs/adapters/next/app`) + TooltipProvider + Sonner `<Toaster>`. React Query
   client: one shared browser client, fresh per request on server (`isServer`).
3. **Toolchain configs**: vitest.config.ts (jsdom, setupFiles, `@` alias),
   playwright.config.ts, .prettierrc.json, lint-staged in package.json, husky
   pre-commit. Activate strictness: `noUnusedLocals` + `noUnusedParameters`.
4. **Auth (better-auth)**: server `lib/auth.ts` + route handler
   `app/api/auth/[...all]/route.ts` + `lib/auth-client.ts`. See pitfalls for the
   required-database gotcha; keep the adapter swappable.
5. **Typed API**: `app/api/health` + `app/api/openapi` (static doc),
   `openapi-typescript` codegen to `types/api.ts`, `createClient<paths>` (openapi-
   fetch) + ky `lib/http.ts`. Commit the generated `types/api.ts` — user-level,
   unlike Next's own generated types.
6. **Shiki code blocks**: server component with `codeToHtml(code, {lang, theme})`
   (shiki 4; output is escaped → `dangerouslySetInnerHTML` is safe).
7. **CI + Docker**: GitHub Actions (setup-bun pinned to local Bun, frozen-
   lockfile, lint/typecheck/test/build/format gates); multi-stage Dockerfile with
   `output: "standalone"` (see nextjs-ci-build for no-DB-at-build rules).
8. **E2E**: dedicated port for playwright's webServer (see pitfall), spec on
   home page + an API route.

## Pitfalls (all verified; version-check before trusting newer majors)

- **ky 2.x renamed `prefixUrl` → `prefix`**. `prefixUrl` is a TS error (2561)
  under ky 2; retry options became `methods`/`statusCodes`/`afterStatusCodes`.
- **better-auth 1.7 `betterAuth()` REQUIRES a database adapter** — no default
  DB. Use `better-auth/minimal` + `memoryAdapter({})` (takes a `MemoryDB`
  object; `{}` works) so build/runtime work without a DB; comment marks the
  swap point to drizzle/kysely. `toNextJsHandler` is from `better-auth/next-js`.
- **Playwright browser download times out against cdn.playwright.dev** (30s
  default) even though the host is reachable — the zip is ~200MB. Fix: curl the
  zip directly from `https://storage.googleapis.com/chrome-for-testing-public/
  <ver>/linux64/...` (follow the 307), unzip into
  `~/.cache/ms-playwright/chromium-<rev>/chrome-linux64/` and
  `chromium_headless_shell-<rev>/chrome-headless-shell-linux64/`. Read the rev
  from `node_modules/playwright-core/browsers.json`. Then e2e works.
- **Playwright webServer on port 3000 collides** if anything else holds 3000
  (common on shared boxes); `reuseExistingServer` then reuses the WRONG server.
  Use a dedicated port (3100) + `PORT=` prefix; add `allowedDevOrigins:
  ["127.0.0.1", "localhost"]` to next.config so the HMR cross-origin warning
  disappears.
- **`next dev` on a shell that exports `NODE_ENV=production`** (env leak from
  other services; check `printenv NODE_ENV`) warns about non-standard env and
  misbehaves. Pin the script: `"dev": "NODE_ENV=development next dev"`.
- **Generated root `types/` (Next 16)**: committed create-next-app route types
  break tsc + build — see nextjs-ci-build Failure 5. Do NOT ignore the whole
  dir: your own `types/api.ts` is real source.
- **prettier-plugin-tailwindcss 0.8.1**: only v4 option is `tailwindStylesheet`
  (point at app/globals.css); `stylesheetPath`/`configPath` are unknown-option
  warnings.
- **Auto-merged dependency bumps break the lint gate in a CHAIN — fix by peer
  ranges, not latest versions.** An `eslint@^10` bump (dependabot auto-merge)
  crashes `eslint-plugin-react` at load with `TypeError: Error while loading
  rule 'react/display-name': contextOrFilename.getFilename is not a function`
  (plugin 7.x peers cap at `eslint ^9.7`, and ESLint 10 dropped
  `context.getFilename()`). A `typescript@^7` bump separately crashes
  `typescript-eslint` with "typescript-eslint does not support TS 7.0" (peer
  `>=4.8.4 <6.1.0`). The gate exits 2 with the crash under an "Oops! Something
  went wrong!" block that `grep -E "error"` does NOT match — always read the
  full tail, greps lie here. Fix: pin inside the supported windows
  (`eslint@^9`, `typescript@^6`) and check the peerDependencies of the whole
  chain (eslint ↔ plugin ↔ typescript-eslint ↔ TS) before bumping any link.
- **Vendored overlay components (loader/modal) must never hardcode the
  visibility prop in a gallery/showcase.** `<MultiStepLoader loading />` (loading
  literal `true`) renders `fixed inset-0 z-[100] backdrop-blur` over the whole
  viewport forever — a user sees an all-black page, not a component demo. Wrap in
  a `useState` demo with a trigger button + `setTimeout` auto-reset; the overlay
  may appear only while loading. Search gallery files for `loading`/`open`
  literals after adding any overlay-component demo.
- **Vendoring registry UI components (Aceternity-style)**: see
  `references/nextjs/nextjs-app-scaffold/registry-component-vendoring.md` — registry JSON endpoint,
  @tsparticles major pin, motion/react + cn import fixes, scoped eslint
  override for the vendored dir, and the re-run-gate-after-every-add rule.

## Verification checklist

- lint / typecheck / test / build all clean; prettier --check clean (format
  first — new files always drift).
- `next build` succeeds and `.next/standalone/` exists (server.js) — proves the
  Dockerfile runner stage is valid.
- e2e green on the dedicated port.
- `app/layout.tsx` metadata is no longer the create-next-app default — use a
  title template plus a description stating the real stack.
- README documents the vendored set: source registry, count, file renames,
  deliberate skips, and the gallery route.
- `git status` clean after commit (watch playwright-report/, test-results/ —
  add to .gitignore).

## References

- `references/nextjs/nextjs-app-scaffold/auth-and-api-starter.md` — exact file skeletons: providers.tsx,
  lib/auth.ts, auth route, openapi route, Dockerfile stages, CI yml, e2e spec.

---

## Original frontmatter (pre-merge)

```yaml
name: nextjs-app-scaffold
description: Use when setting up a production Next.js app starter.
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux]
metadata:
  hermes:
    tags: [nextjs, bun, scaffold, better-auth, openapi, shiki, playwright, docker, ci]
    related_skills: [nextjs-ci-build, frontend-data-fetching, bun-runtime]
```
