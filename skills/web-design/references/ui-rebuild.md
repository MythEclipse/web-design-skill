---
name: ui-rebuild
description: "Full-app semantic rebuild, dashboard rombak, and planning."
---

## Rebuild Modes

| Need | Load |
|---|---|
| **Plan & audit before rebuilding** (dead-code gap, history mining, risk register) | [redesign-planning.md](references/ui-rebuild/redesign-planning.md) (uses `scripts/ui-rebuild/deadcode-audit.py`) |
| **Full-app semantic-token rebuild** (every page, Tailwind v4, responsive QA) | Inline below |
| **Ground-up dashboard layout rombak** (anti-Holy-Trinity, layperson variant, ambient field) | [dashboard-rombak.md](references/ui-rebuild/dashboard-rombak.md) |
| **Rebuild & migration anti-patterns** (SSR snapshot freeze, stripped lib imports, etc.) | [rebuild-anti-patterns.md](references/ui-rebuild/rebuild-anti-patterns.md) |

---

# Full-app UI rebuild (semantic-token migration across every page)

Use when the user asks for a **full UI rebuild of an existing multi-page app** —
"full rombak ui", "rombak semua halaman", "redesign the whole app", "responsif di
semua device", "UX mudah" — where the scope is every page, not one screen.
For a single dashboard layout use `references/ui-rebuild/dashboard-rombak.md`; for just light/dark
switching use `references/light-dark-theming.md`.

## Scope rule (non-negotiable)

"Full" means **every page and shared component**: auth, settings, admin tables,
repo pages, forms, empty states, error pages, welcome/landing — not just the
layout and the top pages. The user will say "wajib semua jangan cuma sebagian" and
"jangan mengsimplifikasi perintah" if you trim.

- Count the page files before starting: `find resources/js -name '*.tsx' | wc -l`.
- Touch all of them; report the touched count at the end.
- Do not substitute a plan/proposal for the work.

## Order of work

1. **Inventory** the old palette and variants: `grep -rhoE '#[0-9a-fA-F]{6}'`,
   count `dark:` variants, list which class strings repeat most. The old palette
   usually appears as `bg-[#161615] dark:bg-[#...]` pairs that must collapse to
   one token class.
2. **Define semantic tokens** in `resources/css/app.css` with plain `@theme`
   (never `@theme inline` — it freezes the light value) and flip them with a
   `.dark { --color-*: ... }` block. Add `@custom-variant dark (&:where(.dark, .dark *));`.
3. **Bulk-migrate** old colours to token classes with a scripted longest-first
   replacement; drop `dark:` twins; verify zero hex / zero `dark:` remain
   outside illustrations.
4. **Rebuild the shell** once: layout (header/nav/mobile drawer/theme toggle/
   footer), settings layout, auth layout, and the form primitives.
5. **Rebuild page by page** in batches; run formatter + typecheck + build after
   each batch so a bad bulk replacement is caught in the batch that made it.
6. **Verify in a real browser**: route sweep at 390 and 1440 px for horizontal
   overflow, screenshots + vision review, interaction tests, dark-mode spot check.
7. **Commit once and push**; if rejected, `git fetch && git rebase origin/main`,
   re-run checks, push.

## Token set that works (Tailwind v4)

```css
@import 'tailwindcss';
@custom-variant dark (&:where(.dark, .dark *));

@theme {
  --font-sans: 'Host Grotesk', ui-sans-serif, system-ui, sans-serif;
  --font-mono: 'Geist Mono', ui-monospace, monospace;
  --color-ground: #f7f6f3;   --color-panel: #ffffff;  --color-sunken: #efede8;
  --color-line: #e0ddd5;     --color-line-strong: #c9c5ba;
  --color-ink: #16150f;      --color-muted: #6a675c;   --color-faint: #8f8c80;
  --color-accent: #b93a1c;   --color-accent-hover: #9c2f15; --color-accent-soft: #fbeee8;
  --color-on-accent: #ffffff;
  --color-ok: #1f7a4a; --color-ok-soft: #e6f3eb;
  --color-warn: #8a5a00; --color-warn-soft: #fbf1d9;
  --color-danger: #b3261e; --color-danger-soft: #fbeae8;
  --color-info: #2f5fa8; --color-info-soft: #e9f0fb;
  --radius-sm: .25rem; --radius-md: .375rem; --radius-lg: .5rem;
}
.dark { /* same names, dark values */ }
```

Names must be `--color-<name>` to produce `bg-ground`, `text-ink`, `border-line`,
`divide-line`, `bg-ok-soft` … utilities. `--font-*` gives `font-sans`/`font-mono`.

Base layer: `color-scheme` light/dark on `html`, one `:focus-visible` outline
(2px accent, offset 2), `@media (max-width: 639px) { input, textarea, select { font-size: 16px } }`
to stop iOS zoom, and a `prefers-reduced-motion` reset. Component layer: a
`.gf-scroll` strip (overflow-x auto, hidden scrollbar) for tab bars, and `.md`
styles for server-rendered README/comment HTML (typography plugin is usually
absent — style headings, code, pre, tables, blockquote directly with tokens).

## No-flash theme script

For server-rendered non-Next stacks (Inertia/Laravel, Rails, Django) put a tiny
blocking inline script in the HTML `<head>` before the bundle that adds `.dark`
to `documentElement` from `localStorage.theme` or `prefers-color-scheme`, plus
`<meta name="color-scheme" content="light dark">`. The React toggle only reads
`document.documentElement.classList.contains('dark')` in an effect and flips the
class + localStorage. (The "no inline script" rule in `references/light-dark-theming.md` is
Next.js App Router hydration-specific; do not apply it blindly elsewhere.)

For default-dark apps the same pattern works in reverse: put dark values in `@theme`,
override `html.light { --color-*: ... }`, and have the head script add `.light` when
`localStorage['<app>:theme'] === 'light'`. Keep `color-scheme: dark` on `html` and
`color-scheme: light` on `html.light`, and set `<meta name="color-scheme" content="dark light">`.

## Bulk replacement pitfalls

- Build replacement pairs **longest-first** (`'bg-emerald-100 text-emerald-800'`
  before `'bg-emerald-50'`) and list the `dark:` twins explicitly (`' dark:bg-[#161615]' -> ''`).
- A replacement must never emit a string a later pair matches: an ordering bug
  produced `bg-ok-soft0` when `bg-emerald-50`→`bg-ok-soft` ran before a stale
  `bg-ok-soft0` rule. Grep for artifacts after each batch.
- `bg-white` → `bg-panel` with a negative lookbehind so `bg-white/80` and SVG
  artwork are untouched; exclude illustration/artwork files from bulk replace.
- Inserting `className` into `<input type="checkbox">` by regex duplicates
  `className` when one already existed — run lint/typecheck right after and grep
  `className=.*className=`.
- Run `npm run check:fix` (biome) after each batch. Once the formatter has
  touched a file, re-read it before overwriting — write tools refuse stale
  writes ("file changed on disk").
- Verify with greps: no `#[0-9a-fA-F]{6}` outside artwork, no `dark:` left
  (when tokens own dark mode), and the new token classes are present.
- **Primitive/type name collisions.** A UI `Panel` component collides with an API
  `Panel` type; alias one (`import { Panel as PanelBox }`) and never blind-replace
  `<Panel` — it also rewrites `PanelResult`, `PanelView`, and `api<PanelResult>` generics.
- **SVG token colours belong in `style`.** Use `style={{ stroke: 'var(--color-chart-1)' }}`
  and `style={{ fill: 'var(--color-faint)' }}` rather than `stroke="var(...)"` /
  `fill="var(...)"` presentation attributes so light/dark tokens switch reliably.

## Shell and primitives to build once

- **AppLayout**: sticky `h-14` header with border; horizontal nav at `md+`,
  mobile drawer with `aria-expanded` / `aria-controls`, closes on Escape and on
  route change (`usePage().url` effect); theme toggle button; status flash banner;
  `<main>` = `max-w-4xl` by default, `max-w-7xl` when `wide`; footer uses the
  same max-width as main.
- **AuthLayout**: centred card (`max-w-md`, `rounded-xl border bg-panel p-6 sm:p-8 shadow-pop`)
  with a minimal top bar linking home; used by login/register/forgot/reset/2FA.
- **Form.tsx primitives**: `inputClass`, `Field`, `Input`, `Textarea`
  (both merge `className`), `SubmitButton`, `SecondaryButton`, `Alert`, `Badge`
  with a tone map (`neutral|ok|warn|danger|info|accent`). Selects: `min-h-10`,
  checkbox: `size-4 accent-accent`.
- **Tabs**: horizontal `gf-scroll` strip, active = `border-b-2 border-accent
  font-medium text-ink`; used by repo nav, admin nav, settings tabs.
- **Tables**: wrap in `overflow-x-auto rounded-lg border border-line bg-panel`
  and add `whitespace-nowrap` so 390 px never overflows the page.
- **Empty states**: `rounded-lg border border-dashed border-line px-4 py-8 text-center`.
- **Page headings**: `text-2xl font-semibold`; cards: `rounded-lg border
  border-line bg-panel p-4 sm:p-5`; primary button: `bg-accent text-on-accent
  hover:bg-accent-hover min-h-10 rounded-md px-4`.
- Settings-style long pages: split into separate cards (general / quota /
  rename / transfer / collaborators / mirroring / deploy keys / danger zone)
  instead of one red-bordered wrapper.
- **Hairline stat strip**: `grid gap-px bg-line` with each cell `bg-panel`; avoids
  asymmetric per-cell borders between 2-column mobile and 4-column desktop.
- **Non-layout pages need shell props explicitly**: login/error/welcome render outside
  the layout and do not receive its shared props; pass `version`/`storageMode` from the
  server or make them optional with a fallback, otherwise masthead/footer show blank
  `v`/`storage`.

## Responsive verification (do it, don't claim it)

Run in the browser session — every route, both widths:

```python
for w in (390, 1440):
    cdp('Emulation.setDeviceMetricsOverride', width=w, height=900, deviceScaleFactor=1, mobile=(w < 600))
    bad = []
    for u in urls:
        goto_url(u); wait_for_load(); time.sleep(0.35)
        ov = js("document.documentElement.scrollWidth - document.documentElement.clientWidth")
        if ov > 1: bad.append((u, ov))
    cdp('Emulation.clearDeviceMetricsOverride')
    print(w, bad)   # must be []
```

Full-page screenshot: `Page.getLayoutMetrics` → `cssContentSize.height` → set
viewport height to that → `capture_screenshot()`; then `vision_analyze` to catch
what the numbers miss (heading alignment, sparse columns, missing create button).

Screenshot hygiene:

- Call `window.scrollTo(0, 0)` after every `goto_url` — the browser restores the
  previous scroll position, so a "hero" shot silently lands mid-page.
- `capture_screenshot()` writes to the same path each call; copy it to a unique
  name (e.g. `shutil.copy(p, scratch + '/hero.png')`) before taking the next one.
- When `scrollWidth - clientWidth > 0`, bisect by setting `display: none` on each
  top-level section and re-reading `documentElement.scrollWidth`; then walk the
  guilty section's descendants for `getBoundingClientRect().right > clientWidth`.
  Elements inside `overflow: hidden` marquees/tracks show up in that walk but are
  not the cause — the bisect finds the real one.

Interaction tests: click `[aria-controls=mobile-menu]` and assert `#mobile-menu`
appears/disappears; click `button[aria-label*="theme"]` and assert the `dark`
class flips and `localStorage.theme` persists. If a later browser call lands on
`/login`, the session cookie expired — log in and capture in the same call.

Auth-walled apps: `/login` (and public error/welcome pages) can be swept directly;
authenticated routes need an existing browser session. Never type credentials into a
login form. If no session is present, verify build chunks, lint/typecheck/tests and the
login screenshots, then report which routes were not visually swept instead of claiming
a full route sweep.

## Finish gates

- `tsc --noEmit` clean; lint **0 errors and 0 warnings**; production build ok.
- Backend tests unaffected (`cargo test` for a Rust backend).
- No dead illustration/artwork files left behind when the hero is replaced.
- `git status` clean; push succeeds (rebase on `origin/main` if it moved).
