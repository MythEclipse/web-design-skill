# SWR Data Fetching, SSR Seeding & Cache Patterns

---

# Frontend Data Fetching — SWR idioms & migration recipes

Stack: Next.js (App Router) + SWR + Tailwind v4 + biome, package manager
pnpm. The dashboard data layer migrated TanStack Query → SWR (commit
`01c18b2`) **and then from static export to SSR** (`commit f208898`, 2026-08-07)
— pages are now React Server Components that fetch the backend at render-time
and seed the client hooks. The SWR idioms below are what stay in use in the
hydrated client islands; the SSR seeding pattern is in
`references/react/swr-and-ssr-seeding.md` (below).

## Canonical mapping: TanStack Query → SWR

| TanStack | SWR |
|---|---|
| `useQuery({queryKey, queryFn})` | `useSWR(key, fetcher)` |
| `enabled: !!x` | `useSWR(x ? key : null, fetcher)` — null key = no fetch |
| `select: (d) => d.data` | do it inside the fetcher (SWR has no select) |
| `staleTime: 60_000` | `dedupingInterval: 60_000` (approximation) |
| `refetchInterval: 10_000` | `refreshInterval: 10_000` |
| `retry: false` | `shouldRetryOnError: false` |
| `isFetching` | `isValidating` |
| `refetch()` | `mutate()` (revalidates by default) |
| `useMutation({mutationFn, onSuccess})` | `useAction(fn, {onSuccess})` helper (see below) |
| `useQueryClient().setQueryData` | `useSWRConfig().mutate(key, updater, {revalidate: false})` |
| `QueryClientProvider` | `SWRConfig value={{...}}` at layout root |

Consumer surface kept compatible: pages destructure `data/isLoading/error/
mutate`; where TanStack's `refetch` was used, alias `mutate: refetch`.

## SSR migration — server components seeding SWR hooks

> Full recipe — server data layer, RSC `page.tsx`, client `view.tsx`, fallback
> seeding, CSS guard change, and how a backend WS snapshot reuses the same
> pattern for shared realtime state: `references/react/swr-and-ssr-seeding.md` (below).

When turning a client-only dashboard into server-rendered:

- **Hook takes `initialData?: T` and passes it as SWR `fallbackData`.** The
  server page renders the client view with the data it already fetched; SWR
  serves that as the initial `data` and revalidates from then on.
- **CRITICAL — `fallbackData` does NOT clear `isLoading` during SSR.** SWR
  still reports `isLoading: true` while it's mid-load, so an `isLoading ?
  <skeleton> : <data>` guard renders the skeleton in the server HTML and hides
  the server-fetched data entirely (blank-spinner-first-load, exactly what the
  migration was meant to remove). Guard on **`!data` instead**: `!stats ?
  skeleton : cards`. Same for `!recordings`, `!messages`, etc.
- **RSC seeding shape**: `page.tsx` is an async server component that awaits
  the server-only data layer and passes typed props to a `"use client"`
  `view.tsx` sibling. The client layout stays client (WS providers); the
  server page's children slot renders server-side into the HTML.
- **Guild/channel from URL** can be read in the server component
  (`searchParams` is a Promise in Next 15+) so even the first page of a
  filtered route turns server-side.
- **Realtime still stays client-side (WS)** — the SSR leg only fixes the first
  paint; live updates keep flowing over WS. For shared state, see the
  server-authoritative-snapshot pattern (backend aggregates deltas into a
  snapshot → seed on join + `fallbackData`).

## Pitfalls (learned in production — commit `ec89d64`)

> Full detail + fixes for the chart-sizing warning, the WS-partial-payload
> crash class, and the local-repro workflow: `references/react/ui-resilience-and-debugging.md`.
> Full merge-vs-replace recipe for partial WS payloads (message_updated
> wiping card fields + channel-filter leak): `references/react/realtime-and-ws-patterns.md`.
> Image lazy-loading sweep, Lightbox component, biome a11y rules for overlays,
> hooks-after-early-return, and live chunk-verification: `references/react/ui-resilience-and-debugging.md`.
> Error-state UX, retry semantics and WS-sync consistency audit:
> `references/react/realtime-and-ws-patterns.md`.
> Server-authoritative realtime state (multi-user convergence):
> `references/react/realtime-and-ws-patterns.md`.

- **Dependent-key fetcher race (page-killing crash).** When one SWR key
  depends on another hook's data — `useSWR(id && detail.data?.channel_id
  ? key : null, () => getAttachments(detail.data!.channel_id))` — the
  fetcher can run with `detail.data` still `undefined` (a revalidate
  transitions the key before the dependency has data). The non-null
  assertion then throws `Cannot read properties of undefined (reading
  'channel_id')`, and in React 19 that crashes the WHOLE page via the
  error boundary (Next "This page couldn't load"). Rule: NEVER read
  another hook's `data` with `!` inside a fetcher. Guard inside the
  fetcher instead: `const cid = detail.data?.channel_id; if (!cid)
  return [];` — the fetcher becomes a no-op instead of a crash.
- **Detail views must be API-scoped to the parent entity.** A per-message
  detail pane that fetched `getAttachments(channelId)` showed the channel's
  latest images from EVERYONE (`8e7ba67`). When a detail view renders a
  resource owned by a parent, the endpoint must accept the parent id
  (`?messageId=...`) — never fetch channel-level and filter client-side
  (the channel fetch's default limit can exclude the target, so the detail
  silently goes empty). Full fix + local E2E verification recipe:
  `references/react/realtime-and-ws-patterns.md`.
- **WS message ordering race** — multiple WS handlers prepend to the same SWR
  list; out-of-order frames scramble the feed. Fix via `sortMessages()`.
  `references/react/realtime-and-ws-patterns.md`.
- **Next dev overlay misattributes the crash site.** Errors thrown from a
  fetcher/effect in React 19 are attributed in the dev overlay to the
  hook CALL SITE (e.g. `use-messages.ts (130:5)` inside `useMessageDetail`
  called from `MessagesPage 75:3`), not the throwing expression. Read the
  overlay's real error message; don't chase the attributed line.
- **Reproduce client crashes locally**: run `next dev` with
  `NEXT_PUBLIC_API_URL` pointed at the deployed backend + a small CORS
  proxy (see `references/react/ui-resilience-and-debugging.md`), then drive it
  with the browser tool. `next.config` rewrites do NOT work with
  `output: "export"` — use the proxy instead.

> Local-dev-vs-remote-backend proxy, Recharts 3 ResponsiveContainer
> width(-1)/height(-1) fix, and the `pkill -f` self-match pitfall:
> `references/react/ui-resilience-and-debugging.md`.

## useAction — the mutation helper

`src/hooks/use-action.ts` — plain-state mutation with TanStack-compatible
surface `{ mutate (fire&forget), mutateAsync, isPending, error, reset }`.
Generics default to `TArgs = void` so no-arg actions allow `mutate()`
(TS complains if `mutate` requires an arg for zero-param fns). `onSuccess`
receives `(data, args)` and typically does SWR cache updates:

```ts
const { mutate } = useSWRConfig();
return useAction((url: string) => mediaApi.queue(url, "music"), {
  onSuccess: (data) => void mutate(MEDIA_KEY, data, { revalidate: false }),
});
```

## WS-driven cache sync (live updates)

Use SWR global `mutate` with a **key filter function** to patch every
matching cache entry in one call:

```ts
void mutate(
  (key) => Array.isArray(key) && key[0] === "messages" && key[1] === guildId,
  (old) => old ? { ...old, data: [msg, ...old.data] } : old,
  { revalidate: false },
);
```

**CRITICAL — know whether the payload is FULL or PARTIAL before choosing
merge vs replace.** Map-replace by id is ONLY safe when the payload carries
the complete record.

- `message_created` / `message_analyzed` → FULL record → prepend / map-replace.
- `message_updated` → **PARTIAL** `{ id, edited_content, edited_at, type, reset-ai-fields }`
  — the gateway broadcasts only the changed fields. If you map-replace the
  list item with it, the card LOSES `username`, `content`, `channel_id`,
  `metadata`, `created_at` → blank card, and losing `channel_id` is the exact
  trigger for the `/messages` `Cannot read properties of undefined (reading
  'channel_id')` crash (detail view can't resolve attachments). ALWAYS **merge**:
  `{ ...m, ...partial }`. Same rule applies when patching the detail key:
  `mutate(key, (old) => old ? { ...old, ...partial } : old, {revalidate:false})`
  — never `mutate(key, partial, ...)` directly.
- Keep the `WsEventMap` type accurate so this class of bug is caught by tsc:
  declare `message_updated: Partial<MessageRecord> & { id: string }` (it is
  NOT a full `MessageRecord`). If you also control the gateway, have it
  broadcast `type: "edited"` + the reset ai_* fields in the partial (match
  the DB update) so the live UI reflects the same state and the "edited"
  badge actually appears.

**Channel-filter leak:** the SWR key filter `key[1] === guildId` matches every
list page for the guild, INCLUDING ones filtered to a specific channel. A live
`message_created` from channel B then gets prepended into a list filtered to
channel A. Honor the filter: read `key[2]` (channelId) and skip unless it's
`__all__`/empty or equals `msg.channel_id`. Give `mutate`'s updater the key
so the matcher has access to it.

**Out-of-order WS frames scramble the feed.** Multiple independent WS handlers
(`message_created`, `message_snapshot`, etc.) all prepend new records to the
SWR list via `[msg, ...old.data]`. When frames arrive out of timestamp order
(common with batched/bursty delivery), the feed shows messages in arrival order
not chronological order — items jump around. Fix: extract a `sortMessages()`
helper that sorts newest-first (`b.created_at - a.created_at`, matching the
list's stored order before `.reverse()` for display) and apply it in EVERY
list-mutating updater:

```ts
function sortMessages(msgs: MessageRecord[]): MessageRecord[] {
  return [...msgs].sort((a, b) => b.created_at - a.created_at);
}
// in every patchLists/mutate updater:
(old) => old ? { ...old, data: sortMessages([msg, ...old.data]) } : old
```

Apply to: `message_created`, `message_updated`, `message_analyzed`,
`message_snapshot`, and `useLoadMore` page appends. The `message_deleted`
handler only filters by id — no sort needed.

`revalidate: false` so WS data is authoritative and no refetch races it.

## Avoid duplicate fetches with shared keys

Two hooks reading the same endpoint must share ONE SWR key (SWR dedupes by
key). Before: `useMessages` + `useMessagesHasMore` each fetched the list
(cursor probe = wasted call). After: both derive from a single
`useMessagesPage` key whose fetcher returns the full `{data, nextCursor}`.
Never suffix a separate key (`[...key, "cursor"]`) for the same payload.

## Pitfalls

- **Backend may return a labeled field the schema never had — verify semantics
  before rendering it.** A REST layer can alias a loaded column under a
  size_bytes` even though `voice_recordings` has NO duration column). A UI
  that trusts the label renders garbage — a 3MB MP3 displayed as a fake
  `"559:59"` duration because 3MB bytes were divided by 60 as if seconds.
  When a display field looks wrong, grep whether the DB actually has that
  column; if it's aliased to a different-meaning column, drop it and render
  the REAL value (`formatBytes(size_bytes)`) instead of pasting a fake
  timestamp. Fix all layers: backend service (remove alias), FE type
  (`lib/types/*`), FE component (render real value).
- **pnpm 11 build-script gate**: `pnpm exec <tool>` / `pnpm add` fails with
  `ERR_PNPM_IGNORED_BUILDS` unless a `pnpm-workspace.yaml` declares
  `onlyBuiltDependencies` (the legacy `pnpm` field in package.json is
  ignored since pnpm 10/11). Commit that file — it is legit infrastructure.
- **Run tsc directly**: use `./node_modules/.bin/tsc --noEmit` instead of
  `pnpm exec tsc` — the pnpm wrapper runs an install check first and fails
  on the build-script gate even when nothing needs installing.
- **Rules of hooks: `useState` after an early `return` is a crash, not a lint
  error.** Adding expand/collapse state after `if (!status || status === "pending")
  return (...)` compiles clean but React throws conditionally at runtime. Hooks go
  at the TOP of the component body, before any early return.
- **Stray files**: a failed `pnpm exec` can create `pnpm-lock.yaml` +
  `pnpm-workspace.yaml` as untracked pollution — check `git status` and
  remove them if they weren't intentional.
- **Deleting a page/section**: three places break silently after `git rm` of a
  page — (1) stale Next-generated types in `.next/` (`tsc` then fails with
  `Cannot find module .../(dashboard)/<page>/page.js`; fix `rm -rf .next` and
  re-run — build regenerates), (2) barrel exports that re-export deleted
  components (`components/glass/index.ts` exporting `./divider` after the file
  is gone), (3) nav definitions in `src/lib/navigation.ts` (`navItems` feeds
  TopNav + HiddenSidebar + MobileNav). Grep the deleted names across `src/`
  before committing, and check `useConfig`-style hooks are still consumed
  elsewhere before removing them (guild-selector keeps useConfig alive).
  functions (e.g. Discord token renderers) are duplicated across
  gateway/frontend deliberately — don't try to import across services.
- **Media volume is NOT a frontend/backend concern (user decision 2026-08-07).**
  The music player's volume lives only in the gateway
  (`DiscordPlayer.musicVolume`, default `0.3` = 30%) and is adjusted via the
  Discord command `media:volume` — there is deliberately NO volume endpoint in
  the backend and NO volume slider in the FE (both were removed in
  `a690e5b`). Do not re-add a volume control; the UI slider / `useMediaVolume`
  / `mediaApi.volume` / `POST /api/media/volume` are gone on purpose. Mic
  volume in the voice page is separate and stays.
- **biome check**: the project lints with `biome check`; run
  `./node_modules/.bin/biome check --write <paths>` after edits, then
  re-run `tsc --noEmit` (formatter may rewrite JSX you must re-verify).
- **Next.js static export**: `output: "export"` + `trailingSlash` — verify
  with `./node_modules/.bin/next build`; all pages must be static.

## MCPedia web — centralized SWR layer (apps/web, 2026-09)

MCPedia `apps/web` replaced scattered `useEffect+fetch` with one typed SWR layer (no TanStack — SWR-only). Single source of truth: `@mcpedia/types` + `@mcpedia/config`.

```
app/lib/fetcher.ts              # typed fetcher: FetchError(status, info), throws on !res.ok
app/lib/swr.tsx                 # SWRProvider at app/layout.tsx (dedupingInterval 4000, focusThrottle 10000, no retry)
app/lib/api.ts                  # typed client for /api/*
app/hooks/useSections.ts        # GET /api/sections
app/hooks/useDocuments.ts       # GET /api/docs (?section=&status=)
app/hooks/useSearch.ts          # GET /api/search?q=&mode=&section=&limit= (debounce 180ms, null key when q empty)
app/hooks/useRelated.ts         # GET /api/related?slug=&limit=
app/hooks/useRevisions.ts       # GET /api/revisions?slug=&limit=
app/hooks/useQueueStatus.ts     # GET /api/queue/status (refreshInterval 5000)
```

Thin API routes proxy to `@mcpedia/core` (never direct DB from `apps/web`), all `force-dynamic`: `/api/related`, `/api/revisions`, `/api/tags` (GROUP BY COUNT), `/api/queue/status` (BullMQ counts, Redis-unavailable → zeros), filtered `/api/docs`. Add new workspace deps to `serverExternalPackages` in `next.config.ts` (e.g. `@mcpedia/queue`).

On mutations (`DocForm` create/update via `POST /api/docs`) invalidate with `mutate`: `mutate("/api/docs")` + `mutate("/api/sections")` + `mutate(k => Array.isArray(k) && (k as string[])[0]==="search")` so Sidebar/Header/search revalidate without hard refresh. Doc page `[section]/[...slug]` keeps hero+Markdown as RSC (SEO) and renders `RelatedGrid`/`RevisionList` as `"use client"` SWR islands — avoids blocking TTFB. Dashboard `/dashboard` is RSC aggregates (`listDocuments`+`listSections`) plus live islands `QueueStrip`+`TagCloud`. Search page is `"use client"` with `?q=&mode=` in URL and debounced SWR. See `references/react/swr-and-ssr-seeding.md` (MCPedia section below) for the full file map and cache keys.

Pitfalls:
- **`.next` owned by root → EACCES on `next build`** when a prior build ran as root/Docker. Symptom: `EACCES: permission denied, open '.../.next/trace'`. Fix: `sudo chmod -R u+w .next && sudo rm -rf .next` then rebuild; never commit `.next`.
- **Missing `serverExternalPackages`** for a new workspace dep (e.g. `@mcpedia/queue` in the queue-status route) silently breaks the server build — add it to `next.config.ts`.
- **`bun install` after adding `swr`** — web `package.json` must list the workspace dep and the lockfile must be updated, otherwise `next build` fails to resolve the package on CI.

## Verification checklist

1. `./node_modules/.bin/tsc --noEmit` — 0 errors
2. `./node_modules/.bin/biome check <changed paths>` — 0 errors
   (warnings pre-existing are acceptable)
3. `./node_modules/.bin/next build` — static pages generate
4. **Dead-component / empty-chart audit.** A component that accepts a `data`
   prop renders a permanently empty/misleading chart if NO caller ever passes
   empty Recharts bar chart for the whole life of the app because
   `page.tsx` called `<VoiceActivityTimeline />` with no data. Audit pattern:
   for each data-taking component, grep its call sites
   (`search_files "<ComponentName>" path="src/"`) and confirm at least one
   passes real data. If the data is never wired, either feed it from an
   already power the Connection tab) or REMOVE the dead component — an empty
   "kpi" chart is worse than no chart.
5. **Verbose route params don't shadow deeper paths in Express — verify before
   claiming a bug.** `/messages/:channelId` (2 path segments) and
   `/messages/detail/:id` (3 segments) never conflict even in either
   registration order; `:channelId` matches only a single non-slash segment, so
   a "fix" reordering them is a no-op. If you SUSPECT an Express route-order
   bug, PROVE it with a throwaway `express` listener (listen on port 0, fetch
   the path, assert the handler) before changing code. Static-segment-beats-param
   only matters for SAME-segment-count overlaps (e.g. `/files/latest` vs
   `/files/:id`).
6. If data seems empty, curl the backend endpoints directly first
   (e.g. `curl -s https://<host>/api/dashboard/stats`) before touching the FE
   — distinguishes API-empty from render-empty.

---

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

---

# SSR Snapshot Staleness — Repro + Fix

## Symptom
User connects to a Discord voice channel via the UI. The gateway connects, the
backend updates `GET /api/voice/status`, but the **frontend still shows
"Disconnected" with the guild/channel picker visible** — even though the
connection succeeded. State looks "frozen".

## Root cause
The voice page was a Client Component receiving `initialStatus` (a prop) that
was the **server-rendered snapshot** at page load. The view derived its display
state straight from that prop:

```tsx
const connected = initialStatus?.connected ?? false;
```

`initialStatus` never changes after hydration — it's a static value passed from
the Server Component. The connect action (`useVoiceConnect`) did correctly
invalidate the SWR key `"voice-status"`, but **no mounted component was
subscribed to that SWR hook**, so the invalidation had no visible effect.

## Fix
1. Subscribe to the live hook, seeding it with the snapshot as `fallbackData`:
   ```tsx
   const { data: status } = useVoiceStatus(initialStatus);
   const connected = status?.connected ?? false;
   ```
2. Seed dependent live state from the SWR data, not the prop:
   ```tsx
   const { speakers, subscribe } = useSpeakers(status?.activeSpeakers ?? []);
   ```
3. Add a refresh interval so state converges even if an invalidation is missed:
   ```tsx
   useSWR(STATUS_KEY, fetcher, { fallbackData: initialData, refreshInterval: 4000 });
   ```
4. Read `activeChannelName` from `status`, not `initialStatus`.

## Verification
- After connect, badge flips to "Connected" and the Disconnect button appears
  within ≤4s (interval) or immediately (invalidation).
- `tsc` clean, `next build` green, CI deploy green, prod route 200.

## General rule
Any Client Component prop named `initial*` / `initialStatus` / `initialData`
is an SSR seed, NOT live state. For values the user can mutate, route through a
subscribed data hook (SWR/React Query) keyed so the mutation action can
invalidate it.

---

# Live Event Feed — SSR Synthetic-Seed Bridge

Companion to SKILL.md anti-pattern #8. The pattern: an SSR snapshot
provides aggregate data, a WebSocket provides per-event truth, and
there is a ~50–500ms window where the user sees nothing if you only
wire one of them. Synthetic seed events close that window without
doubling the SSR payload.

## When you need this

Any Client Component that renders a *stream* of events where:

- The Server Component fetches aggregate buckets (`/api/dashboard/activity`),
  not individual events (`/api/messages?limit=50`).
- A WebSocket eventually delivers per-event data, but only after the
  Client Component mounts and the gateway has had time to connect.
- The user expects to see *something* on first paint.

If the Server Component already fetches the full per-event list (e.g.
`/api/messages?limit=50` in `page.tsx`), use that as the seed instead —
synthetic events aren't needed.

## The pattern

```tsx
// page.tsx — Server Component
export default async function DashboardPage() {
  const [stats, activity] = await Promise.allSettled([
    getDashboardStats().catch(() => undefined),
    getActivity(14).catch(() => undefined),  // 14 days of daily buckets
  ]);
  return (
    <DashboardView
      initialStats={stats.status === "fulfilled" ? stats.value : undefined}
      initialActivity={activity.status === "fulfilled" ? activity.value : undefined}
    />
  );
}

// view.tsx — Client Component
export default function DashboardView({ initialStats, initialActivity }) {
  const seedEvents = useMemo<FeedEvent[]>(() => {
    if (!initialActivity) return [];
    const out: FeedEvent[] = [];
    let ts = Date.now();
    for (const d of [...initialActivity.daily].reverse()) {
      const total = d.messages;
      const flagged = d.flagged ?? 0;
      for (let i = 0; i < Math.min(6, total); i++) {
        const flaggedRow = i < flagged;
        out.push({
          id: `seed-${d.day}-${i}`,
          ts: ts - i * 90_000,         // step back per-event for visible spacing
          severity: flaggedRow ? "vermilion" : "signal",
          actor: flaggedRow ? "ai-moderator" : `seed-user-${i + 1}`,
          action: flaggedRow ? "flagged" : "sent",
          excerpt: `seed: synthetic ${flaggedRow ? "flagged" : "clean"} event (${d.day})`,
          tag: flaggedRow ? "ai:flag" : null,
        });
      }
    }
    return out.slice(-48).reverse();   // cap; reverse so newest seed is at top
  }, [initialActivity]);

  const subscribe = useCallback((handler) => {
    const unsub = ws.on("message_created", (data) => handler(toFeedEvent(data)));
    return unsub;
  }, [ws]);

  return (
    <EventFeed initialEvents={seedEvents} subscribe={subscribe} />
  );
}
```

The ring buffer (e.g. 200 items in `EventFeed`) absorbs the seed cost —
even 14 days × 6 events = 84 items fits inside the cap. When the first
real WS event arrives it prepends above the seed; the user perceives the
seed as history and the WS as live truth.

## Anti-patterns

**Don't fetch per-event data twice.** If `page.tsx` already calls
`/api/messages?limit=50`, don't *also* derive synthetic events from
`getActivity(14)`. Pick one: either real backfill (slower SSR, exact)
or synthetic seed (fast SSR, approximate). Mixing both competes for
ordering and the user sees a flash of duplicate content.

**Don't tag seed events identically to real ones.** Prefix the excerpt
with `seed:` so the support team doesn't file a bug "Why is
`seed-user-1` posting the same message every page load?" and so the
visual style can be muted if desired without breaking real-event
parsing.

**Don't bump the seed past the ring buffer.** If `useMemo` returns 300
events and the buffer cap is 200, you silently drop 100 seed events
that *would* have shown. Cap the seed (`slice(-48)`) explicitly and
let the buffer cap do the rest.

**Don't skip the SSR snapshot entirely.** If you only render an empty
state until the first WS event arrives, the page looks dead during the
~500ms WS handshake. The seed pattern exists to make the page feel
instant — removing it defeats the purpose.

## NowMarker rhythm

A live feed with 100% rows feels mechanical. Insert a `NowMarker` every
N events or every M seconds to break the row rhythm with a pulse or

```ts
const PULSE_EVERY_N_EVENTS = 10;
const PULSE_EVERY_MS = 30_000;

function appendWithMarker(prev: FeedItem[], e: FeedEvent): FeedItem[] {
  const next = [...prev, { kind: "event" as const, event: e }];
  const eventsSinceLastPulse = next.filter((i) => i.kind === "event").length;
  if (eventsSinceLastPulse % PULSE_EVERY_N_EVENTS === 0) {
    const recent = next.filter((i) => i.kind === "event")
                       .slice(-PULSE_EVERY_N_EVENTS)
                       .map((i) => i.event);
    next.push({
      kind: "cluster",
      key: `cluster-${e.id}`,
      ts: e.ts,
      label: "pulse",
      bands: deriveBands(recent),
    });
  }
  if (next.length > RING_BUFFER_MAX * 2) {
    return next.slice(next.length - RING_BUFFER_MAX);
  }
  return next;
}
```

The "cluster" variant renders a horizontal stacked bar of severity
ratios for the last N events — visually distinct from rows, no card
chrome, just a left-edge tip + label + horizontal bar. It signals to
the eye that the feed is alive even when the channel is quiet.

For empty windows (slow channel), use the time-based variant instead:

```ts
useEffect(() => {
  const id = window.setInterval(() => {
    setItems((prev) => {
      if (Date.now() - lastPulseAt.current < PULSE_EVERY_MS) return prev;
      return appendPulse(prev, "system", "live · standing by");
    });
  }, PULSE_EVERY_MS);
  return () => window.clearInterval(id);
}, []);
```

The rhythm keeps the feed feeling instrumented even when there's
nothing to instrument.

---

# MCPedia SWR data layer — file map & cache keys

## Files
- `apps/web/app/lib/fetcher.ts` — `fetcher<T>(url)` throws `FetchError(status, info)` on !ok; used as SWR fetcher.
- `apps/web/app/lib/swr.tsx` — `"use client"` SWRProvider: dedupingInterval 4000, focusThrottle 10000, revalidateOnFocus true, no retry.
- `apps/web/app/lib/api.ts` — typed wrappers around fetcher for each endpoint.
- `apps/web/app/hooks/*` — one hook per endpoint, typed returns {data,isLoading,isValidating,error,mutate}.
- `apps/web/app/layout.tsx` — wraps content in <SWRProvider>.
- `apps/web/next.config.ts` — serverExternalPackages includes @mcpedia/core, @mcpedia/db, @mcpedia/config, @mcpedia/parser, @mcpedia/search, @mcpedia/queue.

## API routes (all force-dynamic, proxy to @mcpedia/core)
- GET /api/sections → listSections()
- GET /api/docs?section=&status= → listDocuments() with filters
- GET /api/search?q=&mode=&section=&limit= → search.service
- GET /api/related?slug=&limit= → getRelated()
- GET /api/revisions?slug=&limit= → listRevisions()
- GET /api/tags?limit= → GROUP BY tags aggregation
- GET /api/queue/status → BullMQ counts (fallback zeros when Redis unavailable)

## Cache keys
- "/api/sections"
- "/api/docs" (with query suffix when filtered)
- ["search", q, mode, section] — null when !q
- "/api/related?slug=..."
- "/api/revisions?slug=..."
- "/api/queue/status" (poll 5s)

## Mutation invalidation
After POST/PUT /api/docs: mutate("/api/docs"), mutate("/api/sections"), mutate(k => k[0]==="search").
After POST /api/revisions/restore: mutate(k => String(k).includes("/api/revisions")) + router.refresh().

## Components
- SearchBar, DocumentCard, SectionCard, TagCloud, QueueBadge, EmptyState — presentational, no fetch inside.
- RelatedGrid, RevisionList — `"use client"` SWR islands.
- Dashboard: RSC page + QueueStrip + TagCloud islands.
