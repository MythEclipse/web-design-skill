# Serving a Next.js app publicly (Caddy + Cloudflare) — the blank-white page trap

## Symptom
Page loads as a blank white screen while the HTML contains full SSR content.
Giveaway in the markup: `<main style="opacity:0;transform:translateY(24px)">`
(motion's `initial` state) never animating — React never hydrates, so any
animated-appear content stays invisible forever.

## Diagnosis ladder (in this order)
1. `curl` the HTML from localhost and from the public domain, diff them. Identical
   output (same byte size, empty `diff`) ⇒ the server/HTML is not the difference.
2. Probe hydration: count elements carrying React fiber keys:
   `[...document.querySelectorAll('*')].filter(el => Object.keys(el).some(k => k.startsWith('__reactFiber')))`.
   Count 0 ⇒ React never attached even though every JS chunk returned HTTP 200 and
   the console shows zero errors. This failure is SILENT — no errors, no failed loads.
3. Probe the HMR WebSocket from the page origin:
   `new WebSocket('ws(s)://<host>/_next/webpack-hmr')` — ERROR/timeout over the proxy.
   Localhost may still hydrate fine; the public origin hangs during bootstrap.
4. Swap to a production build on the same port and domain
   (`bun run build && bun run start`). If hydration now works, dev-mode HMR is the culprit.

## Root cause
Next dev mode (Turbopack) embeds an HMR client that opens a WebSocket to the dev
server. A Cloudflare-proxied wildcard record → Caddy reverse proxy breaks the WS
upgrade; the dev client hangs during bootstrap; hydration never starts; motion
components (or any initial-opacity animation) freeze at `opacity:0` = blank white.
Production builds have no HMR client, so they hydrate fine through the same proxy.

## Fixes
- Serve the production build (`bun run start`) for anything public; dev mode (HMR)
  is for localhost only.
- DNS: a wildcard `A *.domain` record set `proxied: true` (orange cloud) catches every
  subdomain and puts Cloudflare in front. Break it by adding an explicit
  `A dev.domain → <vps-ip>` record with `proxied: false` (DNS-only) so Caddy
  terminates TLS with its own Let's Encrypt cert and WS can reach the origin.
  Verify with `dig +short dev.domain @1.1.1.1` — must be the VPS IP, not a Cloudflare
  IP (104.21.x / 172.67.x / 2606:4700::…).

## Traps
- `performance.getEntriesByType('resource')` entries with `transferSize === 0` mean
  EITHER a failed fetch OR a browser HTTP-cache hit — never conclude "blocked" from
  that number alone. Disable cache (`Network.setCacheDisabled`) and retry.
- After a DNS change the browser can keep resolving the old IP: a page with
  `document.title` of an error screen (e.g. `🐴 <domain>`) or `ERR_SSL_PROTOCOL_ERROR`
  means the session still targets the stale (proxied) IP — open a fresh browser session
  rather than debugging the server.
- Node's `getent`/system resolver may cache the stale AAAA wildcard even after public
  resolvers update; trust `dig @1.1.1.1` and `dig @8.8.8.8`, not the system resolver.
