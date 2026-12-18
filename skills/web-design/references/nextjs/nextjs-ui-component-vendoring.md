
# Vendoring UI Registry Components into Next.js

Adding "many components from ui.aceternity.com" (or any shadcn-style registry) to a
Next.js + Tailwind v4 + motion template, verbatim, then keeping the template's gate
zero-warning and green.

## Procedure

1. **Source per-component JSON**: `https://ui.aceternity.com/registry/<slug>.json`
   returns `{ files: [{ path, content }] }`. Fetch one per component; some slugs 404
   (renamed upstream) — skip those, guard `d.get('files')` in batch scripts.
2. **Write `components/ui/<name>.tsx` verbatim** from `files[].content`. Batch with a
   python script; dedupe by basename (the registry has duplicate slugs, e.g. two
   `sparkles`).
3. **Normalize imports to the template's stack**: `@/lib/utils` (cn), `motion/react`
   (not framer-motion), sibling `@/components/ui` refs.
4. **Collision handling**: when `components/ui/<name>.tsx` already exists (e.g. Radix
   `tabs.tsx`), give the new file a distinctive prefix — `animated-tabs.tsx`.
5. **Kill the three.js family**: skip `@react-three/fiber`-requiring components
   (canvas-reveal-effect, 3d-card-effect, 3d-globe) or stub with CSS — don't add a
   heavy 3D dep to a template.
6. **Add registry deps pinned to the API the registry code targets**: `@tsparticles/*`
   MUST be v3 (`SparklesCore` uses v3 `initParticlesEngine` / `IEffect` / `IMove` API —
   v4 breaks typecheck); `@tabler/icons-react`, `mini-svg-data-uri`, `simplex-noise`.
7. **Fix TS on vendored refs**: explicit ref generics (`useRef<SVGPathElement>()`,
   `React.RefObject<HTMLDivElement | null>`), misspelled motion props (`delay` not
   `delay2`), unused map params.
8. **Run the whole gate, not just the new files**: lint, typecheck, test, build,
   format. One broken file fails the entire tsc run and CI.

## Pitfalls

- **ESLint React-Compiler advisories on vendored animation code are intentional**: the
  components legitimately use set-state-in-effect (stagger triggers), inline
  `Math.random()` decoration (purity), and ref-during-render. A scoped override for
  `components/ui/**` turning off the `react-hooks/*` compiler rules (and
  `no-explicit-any`, `no-var`, `@next/next/no-img-element`) keeps the gate at 0 errors
  without editing vendor behavior. Fix real bugs (hoisting/TDZ, `Function` callbacks)
  in vendor code; don't override those.
- **`@tsparticles` major bumps break the vendored SparklesCore even after install** —
  pin ALL `@tsparticles/*` to the SAME `~` range (e.g. `~3.9.0`), not `^3`. Mixing
  versions (engine 3.0.x pinned via `~3.0.0` while slim carries a nested engine 3.9.x)
  leaves TWO `Engine` types in node_modules → TS2345 "Engine not assignable to Engine"
  (top-level vs nested). Same-range pins let bun hoist a single copy.
- **Dependabot auto-merge re-lands the breaking majors even with `ignore` rules and a
  CI check-run guard** — the merged PR rewrites package.json itself (eslint `^9` →
  `^10`, tsparticles `^3` → `^4`) and re-breaks lint/typecheck. The reliable defense
  is a version-range cap the PR cannot satisfy, e.g. `eslint: ">=9.24.0 <10"`,
  `@tsparticles/*: "~3.9.0"`. Re-verify CI (`gh run watch`) after every push: a green
  local gate does not survive a dependabot merge that lands between your run and the push.
- **`eslint/config` subpath export does not exist before eslint 9.24** — a `~9.0.0` or
  `~9.20.0` pin resolves to a version that crashes `eslint.config.mjs` at load with
  `ERR_PACKAGE_PATH_NOT_EXPORTED: Package subpath './config' is not defined by "exports"`.
  Use `>=9.24.0 <10` (bare `~9` also lets major 10 in).
- **Next.js file-convention deprecations are renames, not warnings to suppress**: when
  `next build` warns a file convention is deprecated, read
  `node_modules/next/dist/docs/01-app/03-api-reference/03-file-conventions/` for the
  new name. Next 16 renamed `middleware` → `proxy`: `git mv middleware.ts proxy.ts` +
  rename the export `middleware` → `proxy` (matcher config unchanged); the suggested
  codemod `npx @next/codemod@canary middleware-to-proxy .` does exactly that. Verify by
  re-building — the warning must disappear from the output.
- **Showcase demos of stateful components must never hardcode the active state** —
  e.g. `<MultiStepLoader loading />` in a gallery renders a `fixed inset-0 z-[100]
  backdrop-blur` overlay that covers the whole viewport forever; the page reads
  "full black/blank" while the real content is trapped underneath. Same for any
  component whose active render is a full-screen layer (loaders, modals,
  onboarding). Demo pattern: local `useState(false)` + a trigger button +
  `setTimeout` auto-reset; verify in the browser that the overlay appears on click
  and disappears after the reset.
- **Flat `dark:bg-black` full-page backgrounds read as "all black" on the end
  user's monitor** — in dark mode use a slightly-lifted neutral
  (`dark:bg-zinc-950`) plus a subtle top radial gradient
  (`dark:bg-[radial-gradient(ellipse_at_top,rgba(255,255,255,0.06),transparent_60%)]`)
  so the page has depth and it is clear the app actually rendered.

## References

- `references/nextjs/nextjs-ui-component-vendoring/serving-publicly.md` — blank-white-page debugging when the vendored
  template is served publicly: dev-mode HMR WebSocket behind Caddy/Cloudflare proxy,
  hydration-probe diagnostics, DNS-only record fix, and the production-build
  workaround.

---

## Original frontmatter (pre-merge)

```yaml
name: nextjs-ui-component-vendoring
description: "Use when adding Aceternity UI components to a Next.js app."
version: 1.0.0
author: Hermes Agent
platforms: [linux]
metadata:
  hermes:
    tags: [frontend, nextjs, tailwind, aceternity, shadcn, motion, registry]
    related_skills: []
```
