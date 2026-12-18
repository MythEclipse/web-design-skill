# solid-ui Registry Install (no-CLI recipe)

For SolidJS + Vite + pnpm projects where the interactive `solidui-cli init`
does not fit (existing project, non-standard CSS location, CI-managed lockfile).

## 1. Clone as reference only (never as dependency)

```bash
cd /tmp && git clone --depth 1 https://github.com/stefan-karger/solid-ui solid-ui-ref
```

## 2. Install runtime deps in the app

```bash
corepack pnpm add tailwindcss@3 postcss autoprefixer @kobalte/core \
  class-variance-authority clsx tailwind-merge tailwindcss-animate
corepack pnpm add -D @types/node
```

## 3. Extract component sources from the registry JSON

Each component lives at `apps/docs/public/registry/ui/<name>.json` with a
`files[]` array (`name` + `content`). Dump the needed set and write them to
`src/components/ui/`. Not every name exists — `input` and `textarea` have no
registry files; use `text-field` instead (it exports TextField, TextFieldInput,
TextFieldLabel, etc.). Probe with a MISS-tolerant loop before assuming names.

## 4. Rewrite imports on copy

- `~/lib/utils` → relative path to the app's `cn()` helper
  (`clsx` + `tailwind-merge`).
- `~/registry/ui/label` → `./label` (or `./text-field` where the label
  actually lives — check the target file's exports first).
- `progress.tsx` imports `Label` from `./label`, and Kobalte's
  `ProgressPrimitive.Label` takes no `as` prop — drop it.

## 5. Kobalte API details that differ from React shadcn

- `Switch` has NO `SwitchInput` export: compose
  `<Switch><SwitchControl><SwitchThumb/></SwitchControl><SwitchLabel/…></Switch>`.
  Import only `{ Switch, SwitchControl, SwitchThumb, SwitchLabel, … }`.
- Dark mode is a `.dark` class on `<html>` (same convention as shadcn);
  define light tokens in `:root` and dark overrides under `.dark`.
- `tailwind.config.ts` maps every token both ways: `hsl(var(--…))` colors
  plus `borderRadius` from `--radius`, `darkMode: ["class"]`.

## 6. Foundation files to create by hand

- `tailwind.config.ts` (content: `./index.html`, `./src/**/*.{ts,tsx}`)
- `postcss.config.js` (`tailwindcss: {}`, `autoprefixer: {}`)
- `src/styles/globals.css` (`@tailwind base/components/utilities` + `@layer base`
  token blocks + `* { @apply border-border; }` + body base styles)
- `src/lib/utils.ts` (`cn()` via clsx + tailwind-merge)
- `tsconfig.json` needs no alias when all imports are relative.

## 7. Verify

`tsc --noEmit` clean, `vite build` clean, then grep `src/` for leftover
old-style class prefixes to confirm the migration is complete.
