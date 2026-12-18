---
name: vite-patterns
description: Use when configuring Vite builds, plugins, or dev server.
metadata:
  origin: ECC
---

# Vite Patterns

Build tool and dev server patterns for Vite 8+ projects. Covers configuration, environment variables, proxy setup, library mode, dependency pre-bundling, and common production pitfalls.

## Routing table

| ask / when | load |
|---|---|
| When to use this skill; how dev/build/pre-bundling/plugins/env work | `references/vite-patterns/overview.md` |
| `vite.config.ts` structure, key options, essential and custom plugins | `references/vite-patterns/config-and-plugins.md` |
| HMR API (`import.meta.hot`), `server.proxy`, `optimizeDeps` pre-bundling | `references/vite-patterns/dev-server.md` |
| `.env` files, `VITE_` prefix, `loadEnv('')` trap, source maps, `.gitignore` | `references/vite-patterns/env-and-security.md` |
| Manual chunks, library mode (`build.lib`), SSR externals | `references/vite-patterns/build-optimization.md` |
| Dev-server speed: barrel files, import extensions, warmup, `vite --profile` | `references/vite-patterns/dev-performance.md` |
| Dev≠build, stale chunks, Docker, monorepo file access | `references/vite-patterns/pitfalls.md` |
| Anti-patterns (config and process) | `references/vite-patterns/anti-patterns.md` |
| Quick reference table and related skills | `references/vite-patterns/quick-reference.md` |

## Non-negotiables (always apply)

- `VITE_` prefix is NOT a security boundary — anything `VITE_`-prefixed is inlined into the client bundle; secrets stay server-side. Never `envPrefix: ''` or `loadEnv(mode, cwd, '')`.
- `vite build` transpiles but does NOT type-check — add `vite-plugin-checker` or run `tsc --noEmit` in CI.
- `vite preview` is not a production server; deploy `dist/` to a real static host.
- Library mode: externalize every peer dependency and emit types (`vite-plugin-dts` or `tsc --emitDeclarationOnly`).
- Always verify with `vite build && vite preview` before deploying; source maps off in production by default.
