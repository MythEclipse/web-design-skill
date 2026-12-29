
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