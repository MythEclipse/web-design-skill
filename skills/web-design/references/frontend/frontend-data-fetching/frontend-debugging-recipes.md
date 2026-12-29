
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
