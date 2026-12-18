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
