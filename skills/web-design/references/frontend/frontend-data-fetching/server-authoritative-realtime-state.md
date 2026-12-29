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
