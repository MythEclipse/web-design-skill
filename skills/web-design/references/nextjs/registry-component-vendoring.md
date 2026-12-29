# Vendoring registry UI components (Aceternity-style) into a Next.js template

Verified 2026-09 (ui.aceternity.com registry, Tailwind v4, motion 13, Next 16, Bun).

## The registry source

- Component index: `https://ui.aceternity.com/components` (use `web_extract` to
  get the slug list).
- Each component's full source is served as JSON at
  `https://ui.aceternity.com/registry/{slug}.json` — `files[].path` +
  `files[].content`. Curl it and write verbatim; no npm install needed, no
  version drift between components.
- Cross-component imports inside the registry reference other registry slugs
  (e.g. `card-spotlight` → `canvas-reveal-effect`). Check each pulled file's
  imports; skip/patch the three.js family (needs `@react-three/fiber`) or
  replace with a plain CSS-gradient div rather than adding a heavy dep.

## Required deps (from registry metadata)

- `bun add motion mini-svg-data-uri simplex-noise @tabler/icons-react`
  (motion may already be installed; registry code uses `motion/react` imports).
- **@tsparticles/{react,engine,slim} MUST be pinned to the registry target — ^3,
  NOT latest.** The registry's `SparklesCore` is written against the v3 API
  (named `initParticlesEngine` export, `IEffect.fill`, `IMove.attract`,
  `IShape.fill`). `bun add` without a range pulls v4, which renamed those → 5
  TS2353/TS2614/TS7006 errors. `bun add @tsparticles/react@^3 @tsparticles/engine@^3 @tsparticles/slim@^3` (engine 3.9.x).
- **Pin all @tsparticles packages to the SAME minor — partial `^` pins silently
  split the engine.** `^3.0.0` on engine + slim resolving to 3.9.1 = bun nests a
  second engine copy inside `node_modules/@tsparticles/slim/node_modules/`;
  `initParticlesEngine(engine)` then fails TS2345 because the two `Engine` types
  are distinct. Verify with `ls node_modules/@tsparticles/slim/node_modules/`
  (empty = clean hoist) and `cat node_modules/@tsparticles/engine/package.json`
  version — all three (react/engine/slim) must agree. `react` caps at 3.0.x
  today, so `~3.0.0` + `~3.9.0` + `~3.9.0` is the fix.
- **Semver-pinned toolchain deps also need a FLOOR, not just a ceiling.**
  `~9.0.0` / `~9.20.0` on eslint installs a version BEFORE the `eslint/config`
  subpath existed (`ERR_PACKAGE_PATH_NOT_EXPORTED` from `eslint.config.mjs` at
  lint time). Use a range with a floor that has the feature: `>=9.24.0 <10` for
  eslint. Same rule applies to any pinned major: verify the minimum version you
  floor at actually exports what your config imports.

## Import/type adaptations (all verified)

- `@/lib/utils` `cn` — matches the template; registry imports stay verbatim.
- `motion/react` — registry assumes it; keep. `delay2={...}` occurs in some
  registry sources (cover) — that's a typo for `delay`; motion 13 rejects it,
  so rename to `delay`.
- Ref types: registry uses `useRef<any>()` / `useRef(null)` / `Function` —
  typecheck (strict) fails. Fix: `useRef<HTMLDivElement>(null)`,
  `useRef<SVGPathElement>(null)` (or the actual element: a `<rect>` ref is
  `SVGRectElement`), `(event: MouseEvent | TouchEvent) => void` for callbacks,
  `event.target as Node` in contains() checks.
- Unused map params: registry maps `(item, idx)` / `(_path => …)` while using
  only the first — drop the unused param.

## Scoped eslint override for the vendored dir

Vendored animation code trips the React-compiler lint rules (purity,
set-state-in-effect, refs) plus `no-explicit-any` / `no-var` / `no-img-element`
/ `exhaustive-deps` — intentional animation patterns. Add a scoped override in
`eslint.config.mjs` for `components/ui/**` turning those off, so the app's own
code stays warning-clean while the vendored dir stays warning-clean:

```js
{
  files: ["components/ui/**"],
  rules: {
    "@typescript-eslint/no-explicit-any": "off",
    "no-var": "off",
    "@next/next/no-img-element": "off",
    "react-hooks/exhaustive-deps": "off",
    "@typescript-eslint/no-unused-expressions": "off",
  },
}
```

## Workflow order

1. Curl all registry JSONs to /tmp, dedupe writes (two slugs map to
   `sparkles.tsx` — dedupe or the batch script overwrites).
2. Write all `components/ui/*.tsx`. Rename on collision with existing files
   (Aceternity `tabs` → `animated-tabs.tsx`).
3. `bun run typecheck` → fix the ref/any/delay adaptations above.
4. `bunx eslint --fix components/ui/` (prefer-const etc.), then add the scoped
   override, then `bun run lint` → 0 errors 0 warnings.
5. **Adding components is NOT done until the showcase uses them**: build a
   `app/ui/page.tsx` + `components/showcase/*` gallery proving each in use.
   Derive every count claim in copy (hero badge, gallery intro, layout
   description, README) from the gallery's real import list
   (`grep -o '@/components/ui/[a-z0-9-]*' gallery | sort -u | wc -l`), never
   from the plan estimate — plan numbers, registry yield, and pre-existing
   files sharing the dir all differ, so remembered totals drift in every
   direction at once. Name the sets separately in copy ("N registry effects
   + the shadcn set, M files total") rather than one ambiguous total.
6. Re-run the FULL gate (lint/typecheck/test/build/format) after EVERY added
   dep or fix — a component added with a wrong prop (`id` on a Card that
   doesn't accept it) only surfaces in tsc.

## The gate re-run matters

- The vendored `sparkles.tsx` type-errored only AFTER `bun add` pulled
  @tsparticles v4 — a dep bump silently broke a file that was green before.
- Registry `card-stack`/`infinite-moving-cards` hoist `interval`/`addAnimation`
  before declaration — that's a runtime TDZ bug, not just a lint nit; rewrite
  with the hook declaring first.
