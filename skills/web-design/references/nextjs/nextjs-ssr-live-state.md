
# Next.js SSR → Live Client State

## When to Use

- A Next.js App Router Client Component receives server-fetched data via an
  `initialX` prop and shows it in reactive UI (badges, toggles, counts, lists).
- Debugging a UI that won't change after a mutation even though the backend did
  ("state nggak berubah padahal backend sudah update" / "masih disconnect pas connect").
- Wiring `page.tsx` (Server Component) data into a `view.tsx` (`"use client"`) that
  must reflect live mutations through SWR / TanStack Query.
- NOT for: general React hooks, composition, or form patterns (see react-patterns /
  frontend-patterns).

The single most common App Router bug: a Client Component reads the server-fetched
`initialX` prop *directly* as render state, so after a mutation the UI never
reflects the change — it's frozen on the SSR snapshot.

## Symptom → Root Cause

> "State nggak berubah padahal backend sudah update" / "pas connect tampilnya
> masih disconnect" / toggle flips on the server but the button stays the same.

Root cause almost always: the view derives reactive UI from `props.initial*` instead
of from a live data hook fed by that prop as `fallbackData`.

## The Pattern (verified recipe)

Server Component fetches once, passes snapshot to a `"use client"` view:

```tsx
// page.tsx (Server Component)
export default async function VoicePage() {
  const status = await getVoiceStatus().catch(() => undefined);
  return <VoiceView initialStatus={status} />;
}

// view.tsx (Client Component) — CORRECT
"use client";
import { useVoiceStatus } from "@/hooks";

export default function VoiceView({ initialStatus }: { initialStatus?: VoiceStatus }) {
  // initialStatus is ONLY fallbackData — avoids blank first paint.
  const { data: status } = useVoiceStatus(initialStatus);
  const connected = status?.connected ?? false;   // live, re-renders on change
  // seed dependent collections from data, never from the prop:
  const { speakers } = useSpeakers(status?.activeSpeakers ?? []);
}
```

Mutation hooks must provoke a revalidation. Two mechanisms:

1. **Invalidate the cache key on success** (preferred for discrete actions):
   ```ts
   export function useVoiceConnect() {
     return useAction(
       ({ guildId, channelId }) => voiceApi.connect(guildId, channelId),
       { onSuccess: () => void mutate(["voice-status"]) },   // SWR key
     );
   }
   ```
2. **Add a `refreshInterval`** so state converges even without an explicit
   invalidate (good for external events the client can't trigger):
   ```ts
   useSWR(["voice-status"], () => voiceApi.getStatus(), {
     fallbackData: initialData,
     refreshInterval: 4000,
   });
   ```

## Rules

- `initialX` = `fallbackData` for the SWR/TanStack hook. **Never** a direct render source.
- After any mutation, ensure the relevant key is invalidated OR the hook polls.
- Seed dependent live collections (`speakers`, `queue`, `messages`) from `data`, not the prop.
- Don't add `refreshInterval` blindly to every query — only where server state changes outside the client's own mutations.

## Diagnostic shortcut

When a UI looks "stuck", grep the view for `initial` reads inside the render body:
```bash
grep -n "initial[A-Z]\|props\." src/app/\(dashboard\)/<page>/view.tsx
```
Any hit used for reactive display (badges, toggles, counts, lists) instead of a hook's
`data` is the bug. Replace with the SWR/TanStack `data` value.

## Out of Scope

General React hooks, composition, and form patterns live in `react-patterns` /
`frontend-patterns`. This skill covers only the SSR-snapshot → live-state wiring and
its debugging.

## Related references (this skill dir)
- `references/nextjs/nextjs-ssr-live-state/navigation-push-noop.md` — when `router.push`/`next/link` silently
  fail in standalone builds (and the plain-`<a>` fix).
- `references/nextjs/nextjs-ssr-live-state/standalone-local-verify.md` — how to actually run + verify a standalone
  build locally (CSS 404 copy step, stale-server port trap, RSC 404 false positive).
- `references/nextjs/nextjs-ssr-live-state/hierarchical-folder-structure.md` — content-driven folder index pages
  for GitHub-style nested paths (`[section]/[...slug]` route classification).

---

## Original frontmatter (pre-merge)

```yaml
name: nextjs-ssr-live-state
version: 1
author: hermes-curated
license: MIT
description: Use when SSR state won't update live after client mutation.
metadata:
  origin: hermes-curated
  hermes:
    tags: [nextjs, react, ssr, swr, app-router, state]
    related_skills: [react-patterns, frontend-patterns]
```
