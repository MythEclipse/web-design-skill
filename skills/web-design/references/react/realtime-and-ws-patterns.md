# Realtime, WebSocket Consistency & Chat Feed Patterns

---

# WS message ordering race (out-of-order frames scramble the feed)

## Symptom
Out of order — newer messages sometimes render below older ones, or items "jump"
positions when live WS frames arrive.

## Root cause
Two independent WS sync hooks both prepend messages to the same SWR cache
key in `services/frontend/src/hooks/use-messages.ts`:

1. **`useMessagesWsSync`** — listens to `message_created`, `message_updated`,
   `message_analyzed`. Each handler prepends via `[msg, ...old.data]`.
2. **`useMessagesStream`** — listens to `message_snapshot` (one-per-frame
   streaming of historical messages). Also prepends via `[msg, ...data2]`.

When WS frames arrive **out of timestamp order** (common during bursty
delivery or when the backend streams + live events interleave), the
untimely-prepended items end up at index 0 regardless of `created_at`,
so the list is in arrival order — not chronological. The view does
`[...list].reverse()` for display, but that only flips the whole array;
it doesn't re-sort by timestamp.

## Fix
Extract a `sortMessages()` helper and apply it in **every** list-mutating
updater so the array is always sorted newest-first (matching the stored
order before `.reverse()`):

```ts
function sortMessages(msgs: MessageRecord[]): MessageRecord[] {
  return [...msgs].sort((a, b) => b.created_at - a.created_at);
}
```

Apply in:
- `message_created` handler — `sortMessages([msg, ...old.data])`
- `message_updated` handler — `sortMessages(old.data.map(m => ...))`
- `message_analyzed` handler — `sortMessages(old.data.map(m => ...))`
- `message_snapshot` handler (useMessagesStream) — `sortMessages([msg, ...data2])`
- `useLoadMore` page append — `sortMessages([...old.data, ...result.data])`

The `message_deleted` handler only filters by id — no sort needed.

## Verification
- `tsc --noEmit` — 0 errors
- `biome check --write` — clean
- GHA deploy run `32365359361` — success
- Deployed build verified: `grep -o 'b.created_at-a.created_at'` in
  `.next/server/chunks/ssr/_1eew16_._.js` returns a match (sort logic present)

---

# WS partial-payload merge (never replace a record with a partial event)

Session: found + fixed the real cause of the `/messages` blank-card /
`reading 'channel_id'` crash class that a previous canned fix (`ec89d64`,
`?.` guards) had only papered over.

## Data flow that triggered it

```
discord-gateway messageCapture (edit) 
  → EventBroadcaster.messageUpdated({ id, edited_content, edited_at })  // PARTIAL
  → Redis { type:"message_updated", data: PARTIAL }
  → backend redis-bridge unwraps → WS text event -> frontend
  → useMessagesWsSync did map-REPLACE list item + mutate(detail, partial)
```

Because the payload was partial and the handler REPLACED the whole record,
every edited message lost `username/content/channel_id/metadata/created_at`.
Blank card in the feed; detail pane could no longer resolve
`detail.data.channel_id` → the exact `Cannot read properties of undefined
(reading 'channel_id')` failure.

## The fix, three layers

1. FE `use-messages.ts` `useMessagesWsSync`:
   - `message_updated`: merge `{ ...m, ...partial }` (list) and
     `mutate(key, old => old ? { ...old, ...partial } : old)` (detail).
   - Make the list matcher channel-filter-aware: read `key[2]`, only patch
     a filtered channel list if `msg.channel_id === key[2]`.
2. Gateway `messageCapture.ts` edit broadcast: extend the partial with
   `type: "edited"` + the ai_* reset fields (`ai_status: "pending"`,
   `ai_* : null`) so live UI matches the DB `updateMessageAsEdited` state and
   the "edited" badge + re-analyze spinner actually show. (Before this, stale
   pre-edit verdicts lingered in the UI until `message_analyzed` arrived.)
3. Types — `message_updated` was declared `MessageRecord` (a lie). Corrected
   to `Partial<MessageRecord> & { id: string }` + doc comment so tsc catches
   future misuse.

## Diagnosis tip
When a frontend has "fixed the crash" already but pages still misrender, the
stale/minified build chunk named in the original crash report won't exist in
the current `out/`. Grep current chunks for the field to see whether the
access is now guarded — then keep hunting for the DATA-CONTENT bug (replace
vs merge) that the lookahead guard only masked. The `?` guard didn't fix
anything; it converted a crash into a silently-blank card.

## Verification commands (all passed)
- `cd services/frontend && ./node_modules/.bin/tsc --noEmit` → 0
- `./node_modules/.bin/biome check --write <changed>` → 0 (pre-existing
  `<img>` LCP warning in `message-card.tsx` acceptable)
- `./node_modules/.bin/next build` → all routes prerender
- `cd services/discord-gateway && ./node_modules/.bin/vitest run tests/` → 60 pass

---

# Server-authoritative realtime state (multi-user convergence)

Pattern for realtime state that MULTIPLE users must see identically (voice
speaker state in a multi-user room). Observed on the dashboard frontend
(2026-08-07, commit `f208898`): before, each browser accumulated its own
voice-speaker state from WS deltas; late joiners saw an empty room.

## Principle

If a state must converge across users, it cannot be accumulated per-client.
The authoritative store lives **server-side**; clients are just views.

## Shape

1. **Authoritative store in the backend** — a small module that aggregates
   the gateway/event deltas into one snapshot (e.g. `live-speaker.ts`:
   on `speaking:true` upsert an active entry; on `speaking:false` keep it
   in the timeline but mark inactive).
2. **Expose the snapshot on the REST status** — the same object the page
   server-renders (e.g. `VoiceStatus.activeSpeakers`).
3. **Seed it into the initial WS snapshot** — when a client connects, the
   first `voice_state` payload is the FULL authoritative snapshot, not an
   empty object. Late joiners converge immediately; deltas (`voice_active_user`)
   only patch afterwards.
4. **Client hook seeds from the snapshot** — `useSpeakers(initialActive)` via
   SWR `fallbackData` from the SSR payload, then `voice_state` = full replace,
   deltas = incremental.

## Why it beats per-client accumulation

- No "empty room for 10 seconds" on join.
- Server restart / reconnect = state re-derived, not lost.
- SSR HTML already contains the shared state, so even a hard refresh shows
  the same picture to everyone.

## Multi-layer defaults must stay in sync

When a user-visible default lives in several services (e.g. music volume),
a change must touch ALL of them — each layer has its own independent
fallback constant and any one left behind becomes the source of truth for
its layer:
- gateway player default (`private musicVolume = 1`)
- backend schema zod default (`z.number().default(1.0)`)
- backend state normalizer fallback (`raw.x ?? 1.0`)
- frontend UI slider fallback (`mediaState?.x ?? 0.5`)
Grep the whole monorepo for the constant before changing it, and typecheck
every service in the repo afterwards (they share the CI gate).

---

# Error-State UX, Retry Semantics & WS-Sync Consistency (2026-08 audit)

Notes from an error-handling audit plus the state cleanup that followed.
These are app-level patterns that apply to any SWR + WS dashboard.

## 1. Every ErrorState gets an onRetry

`ErrorState` supported optional `onRetry`, but ~80% of call sites rendered
`<ErrorState error={error} />` bare — dead end, user must manually refresh.
Standardize on destructuring `mutate` from every SWR hook used in a view and
passing it:

```tsx
const { data: stats, isLoading, error, mutate: mutateStats } = useStats(initial);
if (error && !stats)
  return <ErrorState error={error} onRetry={() => void mutateStats()} />;
```

Applied across all 6 dashboard views (dashboard/voice/media/recordings/
moderation/messages). For hooks without a mutate passthrough (e.g. older
`useMessages`), add `refetch: () => page.mutate()` to the hook's return so the
view can wire retry.

## 2. Global SWR config: onErrorRetry backoff

New `src/lib/swr-config.ts`:

```ts
export const swrConfig: SWRConfiguration = {
  revalidateOnFocus: true,
  dedupingInterval: 2000,
  shouldRetryOnError: (error) =>
    !(error?.statusCode === 404 || error?.code === "NOT_FOUND"),
  onErrorRetry: (_e, _key, _config, revalidate, opts) => {
    const attemptCount = (opts as { attemptCount?: number }).attemptCount ?? 0;
    if (attemptCount >= 3) return;
    const baseDelay = 1000 * 2 ** attemptCount; // biome: use ** not Math.pow
    const jitter = Math.min(baseDelay, 30000) * 0.25 * (Math.random() * 2 - 1);
    setTimeout(revalidate, Math.round(baseDelay + jitter));
  },
  loadingTimeout: 15000,
};
```

**Pitfall:** SWR v2's TypeScript types do NOT expose `attemptCount` on the
revalidator-options object even though it's present at runtime — read it
defensively via a cast or tsc fails (`Property 'attemptCount' does not exist
on type 'Required<RevalidatorOptions>'`). Biome also enforces
`useExponentiationOperator` — `2 ** n`, never `Math.pow(2, n)`.

## 3. ErrorBoundary must live in its own "use client" file

Putting the class component directly into a shared barrel-exported module
(`components/shared/states.tsx`) breaks `next build`: server components import
the barrel (e.g. `page.tsx` importing `PageTransition`), hit `import {
Component } from "react"`, and Next errors ("Ecmascript file had an error" at
the Component import). Fix: separate file `error-boundary.tsx` starting with
`"use client"`, imported by the barrel; states.tsx stays server-safe.
Verified: build passes after the split, failed before.

Boundary shape worth keeping:

```tsx
export class ErrorBoundary extends Component<{children; fallback?; onReset?}, {error}> {
  static getDerivedStateFromError(error: Error) { return { error }; }
  reset = () => { this.setState({ error: null }); this.props.onReset?.(); };
  render() {
    if (!this.state.error) return this.props.children;
    return this.props.fallback
      ? this.props.fallback(this.state.error, this.reset)
      : <ErrorState title="Something went wrong" error={this.state.error} onRetry={this.reset} />;
  }
}
```

## 4. Polling vs WS-driven invalidation — never both

`useReview` had `refreshInterval: 15_000` while the backend ALSO broadcasts
`moderation_action` over WS. Double source of truth = duplicate requests +
stale-poll-vs-fresh-WS races. Replaced polling with a sync hook:

```ts
export function useReviewWsSync(ws: WsHook, channelId?: string) {
  const { mutate } = useSWRConfig();
  const key = msgKeys.review(channelId); // compute ONCE outside the effect
  useEffect(() => {
    const unsub = ws.on("moderation_action", () => {
      void mutate(key, undefined, { revalidate: true });
    });
    return unsub;
  }, [ws, key, mutate]);
}
```

Keep `refreshInterval` only where no push signal exists (voice status 4s,
media state 10s). Rule: if a WS event exists for the data, the event owns
invalidation; polling is the fallback, never a companion.

## 5. Realtime useState collections → SWR-backed

`useSpeakers` held active speakers in plain `useState`, mutated by WS handlers
(`voice_state` full replace, `voice_active_user` upsert). Inconsistent with
every other hook (no cache key, no error surface, no devtools visibility).
Refactor onto SWR with ALL auto-revalidation off (data is WS-authoritative):

```ts
const SPEAKERS_KEY = ["voice-speakers"] as const;
const { data: speakers, mutate } = useSWR<ActiveSpeaker[]>(
  SPEAKERS_KEY,
  () => Promise.resolve([]),
  { fallbackData: initialStatusActive ?? [], revalidateOnMount: false,
    revalidateOnFocus: false, revalidateOnReconnect: false },
);
// voice_state      → void mutate(state.activeSpeakers, { revalidate: false })
// voice_active_user→ void mutate(prev => upsert(prev, s), { revalidate: false })
return { speakers: speakers ?? [], subscribe, error };
```

Keep the consumer surface identical so views don't change shape. Only
destructure what the view uses — biome `noUnusedVariables` fails CI on
unused hook-return fields (burned twice this session: `speakersError`,
`mutateActivity` etc. extracted then unused).

## 6. Shared helpers out of duplicated inline code

FNV-1a `hashUserId` existed in THREE files (hooks/use-voice.ts,
lib/ws/context.tsx as `_hashUserId` unused, ambient canvas). Extracted to
`src/lib/hash.ts` with re-export from use-voice for compat. When touching a
duplicated helper during a refactor, extract rather than copy again.

Also removed a genuinely dead `_hashUserId` inside ws/context.tsx (dead code
in a provider file confuses future readers about hashing responsibilities).

## 7. WS connection status → user feedback

`WsConnection.onerror` only flipped internal status; users got silent
deadness. Added toast feedback in `WsProvider.onStatusChange`:

- `connecting` after having been connected → "Reconnecting…" (neutral)
- `connected` → set wasConnected ref (suppresses initial-load toast)
- `error` before ever connecting → "Connection error…retrying" (vermilion)

Toast tone enum is `"signal" | "vermilion" | "neutral"` — there is NO
"amber"; using amber fails tsc. Also exposed
`get reconnectAttemptCount()` on WsConnection (getter name must differ from
the private field it reads — same-name getter shadows/collides, TS2300).

## Verification pattern that worked

1. `npx tsc --noEmit` (direct, not pnpm-wrapped)
2. `npx biome check src/` → fix errors → `biome check --write src/` (format
   rewrites multiline JSX destructures — re-grep unused vars AFTER format)
3. `npm run build` — catches the RSC/client-boundary class (finding #3) that
   tsc misses entirely

---

# Detail views must be API-scoped to the parent entity (commit `8e7ba67`)

## The bug: "detail message shows everyone's images"

User report: klik pesan → detail muncul → bagian image nampilin SEMUA image
semua orang di channel.

Root cause chain:
- `useMessageDetail` fetched attachments with `getAttachments(channelId, 10)`.
- The backend endpoint `GET /api/messages/:channelId/attachments` filtered
  ONLY by `channel_id` (`getAttachmentsByChannel`) — it returns the N most
  recent attachments in the channel, from ANY message.
- So the detail pane rendered the channel's latest images, not the clicked
  message's images.

## Fix pattern (apply to every detail view)

1. **Backend**: accept an optional parent-id filter on the existing endpoint
   instead of inventing a new route:
   - schema: `messageId: z.string().optional()` in `messageQuerySchema`
   - repository: `if (query.messageId) conditions.push(eq(table.message_id, query.messageId));`
   - the `idx_attachments_message` index already exists → no migration needed.
2. **Frontend**: extend the API client with the extra param
   `getAttachments(channelId, limit, cursor, messageId)` and have the hook
   pass the selected entity id.

Why NOT filter client-side: the channel fetch defaults to `limit=10` most
recent — the target message's attachment can be older than 10 and never
arrives, so the detail view is silently empty. Scope at the API.


Data-level proof (psql):
```sql
SELECT a.message_id, count(*) FROM attachments a GROUP BY a.message_id ORDER BY 2 DESC LIMIT 3;
-- then compare: channel-only count vs message-filtered count for one target
```

Full E2E: run the backend locally with the fix against the prod DB:

```bash
cd services/backend
pnpm install --ignore-scripts   # node_modules bins are broken shims; 3s install
./node_modules/.bin/tsc --noEmit
# env file is root-only; source it via sudo:
WEBSERVER_PORT=3901 ./node_modules/.bin/tsx src/index.ts   # prod runs on :3001 — never collide
curl -s "http://localhost:3901/api/messages/<channelId>/attachments?limit=10"            # old: N rows from everyone
curl -s "http://localhost:3901/api/messages/<channelId>/attachments?limit=10&messageId=<id>"  # new: exactly that message's rows
```

Verified result: without `messageId` → 3 rows (incl. `image.png` from another
message); with `messageId` → exactly 2 rows, both belonging to the target.


- `services/backend/node_modules` is often partial/broken: every `.bin/*`
  (tsc, tsx, biome) is a pnpm shim pointing at a root store
  Fix: `pnpm install --ignore-scripts` (fast, ~3s). It generates
  `pnpm-lock.yaml` — the repo does NOT track a backend lockfile, delete it
  before committing (`git status` will show it as untracked).
- Port comes from `config.WEBSERVER_PORT` (env `WEBSERVER_PORT`), NOT `PORT`.
  — always test local builds on a different port.
- Backend lint (`biome check --diagnostic-level=error .`) has pre-existing
  import-order errors in modules/messages — CI build is `tsc` only, so lint
  doesn't block deploys; don't chase unrelated files.

---

# Discord-style chat feed: ordering, scroll, and mobile hardening

When you build a chat/log/message feed that should feel like Discord (oldest at
top, newest at bottom, scroll up = history, live messages append at bottom):

## Ordering — match Discord, not the API

Backends almost always return messages DESC (newest first). Rendering that
directly puts the newest at the TOP — inverted from Discord and confusing when
the "load older" control is also at the top.

```tsx
// backend returns DESC (newest first); reverse once for display
const display = useMemo(() => [...list].reverse(), [list]); // oldest → newest, top→bottom
return <div ref={scrollRef} onScroll={onScroll}>{display.map(renderRow)}</div>;
```

Keep the data layer DESC (pagination `cursor` = lower `created_at` = older page,
which `useLoadMore` appends to the END of `list`). Only the *display* is
reversed. The "load older" button belongs at the TOP (top = oldest, clicking
loads even older).

## Scroll-position preservation when prepending older messages

When older content is prepended above the viewport, a naive re-render leaves
`scrollTop` pointing at the same pixel → the visible messages jump. Offset by
the height added above:

```tsx
const loadOlder = async () => {
  const el = scrollRef.current;
  const prevHeight = el ? el.scrollHeight : 0;
  await loadMore.mutateAsync({ guildId, channelId, cursor: nextCursor ?? "" });
  if (el) requestAnimationFrame(() => {
    el.scrollTop = el.scrollTop + (el.scrollHeight - prevHeight);
  });
};
```

## Auto-scroll behaviour

- On first load / scope change: **scroll to bottom** (newest visible) — Discord
  opens at the newest. Use a `firstLoadRef` reset in the picker `onChange`.
- New live message (list grows): auto-scroll to bottom **only if the user was
  already near the bottom** (`nearBottomRef`), so reading history isn't yanked.
  Track `nearBottom` in `onScroll`:
  `nearBottom = el.scrollHeight - el.scrollTop - el.clientHeight < 120`.

## Mobile / responsive hardening (quality floor)

- Shell: fixed-width icon nav rail (`w-[68px]`) + `h-dvh` + `overflow-hidden` on
  the frame; inner `main` scrolls. Standard icon-rail pattern, fine on 375px.
- Shared `SectionHeader`: allow `action` (filters/legends) to **wrap** below the
  title (`flex flex-wrap items-start justify-between gap-2 sm:gap-3`) so it
  doesn't overflow beside the title on narrow screens.
- Pickers with fixed-width selects (`w-44`/`w-52`): make them
  `w-full sm:w-44` and stack on mobile (`flex-col sm:flex-row`). Two fixed
  selects side-by-side exceed a 375px viewport and cause horizontal overflow.
- Search boxes: `w-full sm:w-64`.
- **Safe-area insets** (iPhone notch / home indicator): add `viewport-fit=cover`
  to the `viewport` export FIRST (without it `env(safe-area-inset-*)` are all 0).
  Then pad the shell: nav rail `mt-[calc(0.75rem+env(safe-area-inset-top))]`,
  topbar `pt-[calc(0.75rem+env(safe-area-inset-top))]`, main
  `pb-[calc(2rem+env(safe-area-inset-bottom))]`, toasts
  `bottom-[calc(1rem+env(safe-area-inset-bottom))]`.
- **Reduced motion**: a `prefers-reduced-motion` media query should disable
  declared animation classes (spinner/breathe/pulse/shimmer) AND add a global
  override so JS/inline animations also stop:

  ```css
  @media (prefers-reduced-motion: reduce) {
    .animate-breathe, .animate-spin-disc, .animate-pulse-ring,
    .animate-shimmer, .scan-line { animation: none !important; }
    .scan-line { background: none !important; }
    *, *::before, *::after {
      animation-duration: 0.001ms !important;
      animation-iteration-count: 1 !important;
      transition-duration: 0.001ms !important;
      scroll-behavior: auto !important;
    }
  }
  ```

## Verification checklist for a feed

- `tsc --noEmit` + `next build` clean; Biome zero diagnostics.
- Deployed bundle contains the new control strings / safe-area env vars.
- Live: drive the REAL client (oRPC `RPCLink` over `wss://host/path`, or a `ws`
  client) through the **public URL**, not backend-direct curl — curl bypasses
  the proxy chain and hides routing gaps.
- Open at 375px / 768px / 1024px / 1440px: no horizontal overflow, controls wrap,
  content clears safe-area insets.
