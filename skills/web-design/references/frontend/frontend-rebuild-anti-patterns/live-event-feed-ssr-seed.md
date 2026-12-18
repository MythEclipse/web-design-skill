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
