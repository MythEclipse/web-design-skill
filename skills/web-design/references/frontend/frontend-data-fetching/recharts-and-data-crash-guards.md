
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
