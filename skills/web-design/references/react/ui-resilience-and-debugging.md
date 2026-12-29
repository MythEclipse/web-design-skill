# UI Resilience, Chart Crash Guards & Frontend Debugging

---

# Frontend debugging recipes (client crashes, CORS proxy, shell pitfalls)

## Reproduce a client-side crash locally

1. Start the dev server against the live backend:
   - `next.config` rewrites are **ignored with `output: "export"`** — do not
     bother; use a proxy (below).
   - Run: `NEXT_PUBLIC_API_URL=http://localhost:4101 ./node_modules/.bin/next dev -p 4100`
   - Run a tiny CORS proxy on 4101 that forwards `/api/*` to the deployed
     host and adds `Access-Control-Allow-Origin: *`.
2. Drive with the browser tool; the Next dev overlay gives the real error
   message + source frame. If the browser console reports empty `message`
   exceptions, read the overlay via `browser_snapshot` (the dialog contains
   the error text and `Show N ignore-listed frame(s)`).
3. Console buffers accumulate across navigations — `browser_console
   clear=true` then re-navigate for a clean read.

### CORS proxy pitfalls (learned the hard way)

- The deployed backend (nginx) serves **gzip** — a naive proxy that forwards
  headers returns compressed bytes and the app errors `Unexpected token '('`.
  Force `Accept-Encoding: identity` when forwarding.
- Strip `host`/`content-length`; re-set `Content-Length` for POST bodies.
- Working skeleton (python3 stdlib, ~40 lines): `http.client.HTTPSConnection`
  forward + `Access-Control-Allow-Origin: *` on every response.

## Recharts 3 ResponsiveContainer `width(-1) and height(-1)` warning

Root cause: recharts 3.x `ResponsiveContainer` starts with
`initialDimension = -1` and warns on its FIRST render whenever both dims are
percent-based (`width="100%" height="100%"`) — the ResizeObserver fixes the
real size only after the warning already fired. Mount-gating alone does NOT
silence it (verified).

Fix (commit `ec89d64`):
- Pass a **fixed numeric height** matching the wrapper (`height={192}` for
  `h-48`, `160` for `h-40`, `48` for `h-12`) + `minWidth={0} minHeight={0}`.
  `calculateChartDimensions` then yields `calculatedHeight > 0` → no warning;
  width stays responsive via ResizeObserver.
- Optionally defer render until after mount (`useMounted` in
  `src/lib/hooks/use-mounted.ts`) so the first paint shows a pulse
  placeholder instead of an empty chart.

## Shell pitfalls

- `pkill -f "next dev"` in the same shell command **kills the calling shell**
  (the pattern matches its own command line). Use exact PIDs (`pgrep -f` then
  `kill <pid>`), or pattern-match on something not present in your command
  string, or `ps aux | grep -v grep` first. Same trap applies to any
  `pkill -f` with a pattern containing your own command text.

---

# Recharts and data crash guards (chart sizing, local repro)

## Recharts 3 `ResponsiveContainer` — "width(-1) and height(-1) of chart" warning

**Root cause (recharts 3.8, verified in `es6/component/ResponsiveContainer.js`):**
`ResponsiveContainer` renders a `SizeDetectorContainer` whose `initialDimension`
is `{width: -1, height: -1}`. Its first render computes dimensions from the
initial -1s, and `calculateChartDimensions(-1, -1, {width:"100%", height:"100%"})`
returns -1 for BOTH dims (both are percents → resolved from the container) →
`warn()` fires on the very first render. The ResizeObserver then fixes the size,
but the warning is already logged. Gating on "mounted" does NOT help — the
first render of the ResponsiveContainer itself still uses initialDimension.

**Fix that works (no warning, still responsive):**
- Pass `height` as a **fixed number** matching the wrapper (`h-48` → 192,
  `h-40` → 160, `h-12` → 48): `calculateChartDimensions` then returns
  `calculatedHeight = Number(height) > 0` → warn condition passes → silent.
- Width stays `"100%"` → resolved by the ResizeObserver → responsive.
- Add `minWidth={0} minHeight={0}` (flexbox container pitfall).
- Optionally gate the whole chart behind a `useMounted()` flag
  (`src/lib/hooks/use-mounted.ts`) so the first -1-width paint shows a pulse
  placeholder instead of an empty chart flash.

Verified: dashboard + voice console 0 warnings, 0 errors after the fix.

## Crash class: unguarded property access on data rows

Two production page-killing TypeErrors from the same class:

1. `Cannot read properties of undefined (reading 'channel_id')` (`ec89d64`)
   — SWR dependent-key fetcher race: `useSWR(id && detail.data?.channel_id ? key : null, () => getAttachments(detail.data!.channel_id))`.
   The `!` in the fetcher is unsafe — a revalidate can run the fetcher while
   `detail.data` is still undefined. Fix: guard INSIDE the fetcher
   (`const cid = detail.data?.channel_id; if (!cid) return [];`).
2. `Cannot read properties of undefined (reading 'charAt')` (`8a4024f`)
   — `msg.username.charAt(0)` in message cards. `username` is `NOT NULL` in the
   DB (verified: 0 null rows) yet the page still crashed: **WS live updates
   (`message_updated`) carry `Partial<MessageRecord>` payloads** that can lack
   fields, and the list is patched in-place via SWR mutate → render crashes.

**Rules:**
- NEVER use `!` non-null assertion on SWR data inside a fetcher — guard instead.
- NEVER call `.charAt(0)` / `.toUpperCase()` / `.slice()` on API-row fields
  without optional chaining: `msg.username?.charAt(0).toUpperCase() ?? "?"`.
- DB constraints do NOT protect the render path when WS live events inject rows.
- After fixing, grep the render path for the same class:
  `grep -rn "\.toUpperCase()\|\.slice(\|\.charAt(" --include="*.tsx" components/ | grep -vE "\?\.|\.\.\."`

## Local repro workflow for production client crashes (Next.js static export)

- `output: "export"` does NOT support `next.config` rewrites — a dev-only
  /api rewrite proxy silently 404s. Use a local CORS proxy instead:
  - small python `http.server` reverse proxy → `https://<deploy-host>/api/*`
  - MUST strip `Accept-Encoding` and force `Accept-Encoding: identity`
    (deployed backend serves gzip; raw forwarding yields `Unexpected token '('`).
  - MUST add `Access-Control-Allow-Origin: *` + methods/headers (backend sends
    no CORS headers; cross-origin from localhost fails).
  - Run `next dev -p 4100` with `NEXT_PUBLIC_API_URL=http://localhost:4101`.
- The Next dev overlay gives a source-mapped stack: component frame +
  `file.tsx (line:col)` + "Show ignore-listed frames". That alone pinpointed
  `useMessageDetail` at `use-messages.ts (130:5)`.
- `browser_console` BUFFERS errors across navigations — `clear` first, then
  navigate, then read, or you'll attribute stale errors to the new page.
- `ERR_BLOCKED_BY_CLIENT` on a JS chunk or `static.cloudflareinsights.com/
  beacon.min.js` = the CLIENT blocked the request (adblock/extension/browser
  security). NOT an app bug — whitelist the domain in the extension. Verify by
  checking whether a headless browser (no extensions) loads the same asset fine.

---

# Image lazy-loading, lightbox, and overlay a11y (Next.js + SWR dashboard)

App stack: Next.js (App Router) + SWR + base-ui + Tailwind v4 + biome. Verified 2026-08-03.

## Lazy-load sweep

Rule: every `<img>` that can be below the fold gets `loading="lazy" decoding="async"`.
Best single-point leverage: patch the shared `AvatarImage` in
`components/ui/avatar.tsx` — it covers message cards, search panel, dashboard users
(all render avatars via `@/components/ui/avatar`), no per-callsite changes needed.

```tsx
<AvatarPrimitive.Image
  data-slot="avatar-image"
  className={cn("aspect-square size-full rounded-full object-cover", className)}
  loading="lazy"
  decoding="async"
  {...props}
/>
```

Exceptions that must stay eager: the active lightbox image (`loading="eager"`).

Note: static export (`output: "export"`) + `images: { unoptimized: true }` means NO
`next/image` — plain `<img>` is correct here. biome `noImgElement` warnings are
pre-existing and expected; do not "fix" them by importing next/image (it doesn't work
with static export).

## Lightbox component (fullscreen viewer)

`components/messages/lightbox.tsx` — keyboard nav (←/→/Esc), counter, click backdrop
to close, body scroll lock while open:

```tsx
const [index, setIndex] = useState(initialIndex);
useEffect(() => { if (open) setIndex(initialIndex); }, [open, initialIndex]);
useEffect(() => {
  if (!open) return;
  const onKey = (e: KeyboardEvent) => {
    if (e.key === "Escape") onClose();
    if (e.key === "ArrowLeft") prev();
    if (e.key === "ArrowRight") next();
  };
  document.addEventListener("keydown", onKey);
  document.body.style.overflow = "hidden";
  return () => { document.removeEventListener("keydown", onKey); document.body.style.overflow = ""; };
}, [open, onClose, prev, next]);
```

Wire-up pattern: page holds `const [lightbox, setLightbox] = useState<{images, index} | null>(null)`;
detail view receives `onImageClick={(index) => setLightbox({ images: filteredImgs, index })}`;
render `<Lightbox images={...} initialIndex={...} open onClose={...} />` at page root.

## Biome a11y pitfalls when building overlays (learned the hard way)

biome's a11y rules fire hard on interactive overlay markup. Exact fixes that pass:

- **`lint/a11y/useKeyWithClickEvents` on the overlay root div** → add
  `onKeyDown` (Escape) + `tabIndex={-1}` to the `role="dialog"` root:
  ```tsx
  <div role="dialog" aria-modal="true" onClick={onClose}
       onKeyDown={(e) => { if (e.key === "Escape") onClose(); }} tabIndex={-1}>
  ```
- **`lint/a11y/noStaticElementInteractions` / `useAriaPropsSupportedByRole` on a
  wrapper div with `onClick` stopPropagation** → DON'T put click handlers on plain
  divs. Move the `stopPropagation` onto the `<img>` itself OR let the click bubble
  (clicking the image closes the lightbox — acceptable UX). Keep wrapper divs
  handler-free with no aria props.
- **`lint/a11y/useKeyWithClickEvents` on `<img onClick>`** → biome wants a keyboard
  equivalent for clickable imgs. Either wrap in a real `<button>` (native keyboard
  support) or drop the handler. Prefer wrapping in `<button type="button">` for
  zoom/select interactions (also gives cursor-zoom-in + aria-label for free).
- **`lint/performance/noImgElement`** → expected warning under static export; leave it.

## React hooks ordering pitfall (caught in this session)

`useState` placed AFTER an early `return` is a rules-of-hooks violation — biome/tsc
won't always catch it, React will crash conditionally. In `ai-analysis-panel.tsx` the
expand/collapse state was initially added after `if (!status || status === "pending") return ...`.
Fix: move the hook to the top of the component body:

```tsx
export function AiAnalysisPanel({...}: Props) {
  const [expanded, setExpanded] = useState(false);   // BEFORE any early return
  if (!status || status === "pending") return (...);
  ...
}
```

## Verification (full loop used)

1. `./node_modules/.bin/tsc --noEmit` — 0 errors
2. `./node_modules/.bin/biome check --write <paths>` → re-run plain check; 0 errors
   (noImgElement warnings acceptable)
3. `./node_modules/.bin/next build` — all routes static (8 routes listed)
4. Commit + push to GitHub (CI: Build & Deploy (Nix) auto-runs)
6. **Live check**: site 200 + verify the NEW JS chunk is actually served:
   ```bash
   # find the chunk name containing the lightbox marker:
   grep -rl "aria-modal\|Image viewer" out/_next/static/chunks/*.js | head -1
   # then confirm the VPS serves it:
   curl -s "http://127.0.0.1:4009/_next/static/chunks/<chunk>.js" | grep -c "aria-modal"
   ```
   A 200 on the page alone does NOT prove the new bundle is live — static export
   serves HTML shell + hashed JS chunks; the chunk hash changes per build.

## UI polish pattern for this user ("perbagus")

When asked to improve a FE, prioritize visible value: lazy images, click-to-zoom,
expand/collapse on long text, counter badges. The user's directive (2026-08-01):
"utamakan FE/BE dengan data yang detail, bermanfaat, dan keren untuk user — bukan
sekadar refactor internal."
