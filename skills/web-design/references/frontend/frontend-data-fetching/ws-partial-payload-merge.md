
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