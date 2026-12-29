# SSR Server-Component Seeding (Next.js + SWR)

Recipe for turning a fully client-rendered Next dashboard (static export,
all pages `"use client"`, SWR fetches everything on mount) into server-side
`services/frontend` (commit `f208898`, 2026-08-07).

## Goal

- First paint has DATA (server-rendered), not a blank spinner + client fetch.
- The realtime/interactive parts (WS, mic controls, search, filters) stay
  client islands.
- Data flow is "on the server": pages are RSC that fetch the backend at
  render-time; the browser doesn't round-trip for the initial payload.

## The pieces

1. **next.config.ts**: drop `output: "export"`, set `output: "standalone"`
   (server-rendered + self-host). `trailingSlash` and
   `images: { unoptimized: true }` can stay.
2. **Server data layer** `src/lib/api/server.ts` — `import "server-only"`-style
   default `http://127.0.0.1:4001`) with `cache: "no-store"` and an abort
   timeout. Never import from a client component.
3. **`page.tsx` = async server component** that awaits `Promise.allSettled([...])`
   and passes typed values as props to a `"use client"` `view.tsx` sibling.
   `allSettled` lets one fetch fail without killing the whole page.
4. **Hooks accept `initialData?: T`** → SWR `fallbackData`.
5. **Client guard uses `!data`, not `isLoading`** (see the trap below).

## The SSR `isLoading` trap (do not skip)

```tsx
// HOOK
export function useStats(initialData?: DashboardStats) {
  return useSWR<DashboardStats>(["dashboard-stats"], () => dashboardApi.getStats(),
    { fallbackData: initialData });
}
// PAGE (server)
const stats = await getDashboardStats().catch(() => undefined);
return <StatsView initialStats={stats} />;
// VIEW (client) — WRONG: skeleton renders in the SSR HTML despite the data
{isLoading ? <Skeleton/> : <StatCard value={stats.total}/>}   // ✗ blank SSR
// RIGHT — guard on data presence so the seeded value is emitted server-side
{!stats ? <Skeleton/> : <StatCard value={stats.total}/>}      // ✓ data in HTML
```

SWR returns `fallbackData` as `data` but keeps `isLoading: true` while the
fetcher is in flight — including during the SSR render. `isLoading` guards
then choose the skeleton in the server output, discarding the server-fetched
data the whole migration was for. Change every seeded page's guard to `!data`.

## Verifying it actually worked

```bash
# build then run the standalone server, point at the real backend
curl -s http://127.0.0.1:PORT/dashboard/ > /tmp/dash.html
# look for a REAL number near a label, not the label+icon only
python3 -c "import re,sys;h=open('/tmp/dash.html').read()
for l in ['Total Messages','Active 24h']:
 i=h.find(l); print(l, h[max(0,i-420):i][-80:])"
```

If the labels render but the numbers don't, you hit the `isLoading` trap.
A growing HTTP size between builds is a good signal the data is being emitted.

## Realtime/shared state reuses the same seeding

For state that must be identical across MANY users (e.g. voice who-is-having/
who-is-speaking), don't let each browser accumulate its own copy from WS
deltas. Instead:

- Backend builds an authoritative snapshot by aggregating the WS deltas it
  relays (`live-speaker.ts` pattern).
- Serve it via REST (`GET /api/voice/status` includes `activeSpeakers`).
- Send it as a WS initial-state event on connect (`voice_state`), so a
  late-joining browser replaces wholesale instead of starting empty.
- Frontend seeds `useSpeakers(snapshot)` and treats a full `voice_state`
  event as "replace list", `voice_active_user` as "upsert one".

This is the SSR "server is source of truth" idea applied to realtime: the
server fetches-as-shared-state, not just the first render.