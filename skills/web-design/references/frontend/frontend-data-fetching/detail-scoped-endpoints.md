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
