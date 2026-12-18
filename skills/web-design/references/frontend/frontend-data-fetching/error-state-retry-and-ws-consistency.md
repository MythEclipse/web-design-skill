# Error-State UX, Retry Semantics & WS-Sync Consistency (2026-08 audit)

(error handling audit + state cleanup). These are app-level patterns that
apply to any SWR + WS dashboard; the SKILL.md should gain pointers to this
file once a foreground session can patch it.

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
