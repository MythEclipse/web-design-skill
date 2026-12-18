
# Frontend Rebuild Anti-Patterns

## When to Use
- Rebuilding or restyling a frontend (shadcn/ui → custom primitives, design-system swap)
- Next.js App Router SSR/RSC where Server Components seed Client Components via props
- Migrating off a UI component library and deleting its `components/ui/*` tree
- Investigating a UI that "looks frozen" after an action (state never updates)
- A rewrite where two independent controls appear to share one toggle

## Anti-Patterns
Lessons from a full shadcn/ui → custom-primitives + Next.js SSR rebuild of a Discord moderation console. Each item below bit us in production; encode them so the next rebuild starts clean.

**Related references:**
- [references/frontend/frontend-rebuild-anti-patterns/ssr-snapshot-staleness.md](references/frontend/frontend-rebuild-anti-patterns/ssr-snapshot-staleness.md) — full repro + fix recipe for anti-pattern #1
- [references/frontend/frontend-rebuild-anti-patterns/live-event-feed-ssr-seed.md](references/frontend/frontend-rebuild-anti-patterns/live-event-feed-ssr-seed.md) — synthetic-seed bridge pattern for anti-pattern #8 (live event feeds)
- [references/frontend-rebuild-anti-patterns/nextjs-slug-link-doubling+frontmatter.md](references/frontend/frontend-rebuild-anti-patterns/nextjs-slug-link-doubling+frontmatter.md) — doubled section prefix in hrefs (404) + frontmatter leaking into rendered markdown (raw YAML visible)

## 1. SSR snapshot vs live client state (UI freeze)

A Client Component that receives server data as a prop (`initialStatus`, `initialData`) holds a **static render-time snapshot**. Deriving client-mutable state from it freezes the UI — the value never updates after the user acts.

```tsx
// BAD — reads the SSR snapshot, so `connected` never changes after connect()
const connected = initialStatus?.connected ?? false;

// GOOD — seed SWR with the snapshot, read the LIVE value
const { data: status } = useVoiceStatus(initialStatus); // key invalidated by the connect action
const connected = status?.connected ?? false;
```

Requirements for the GOOD pattern:
- The mutation action invalidates the SWR key: `useAction(fn, { onSuccess: () => mutate(STATUS_KEY) })`.
- Seed dependent hooks from the **live** value: `useSpeakers(status?.activeSpeakers ?? [])`, not `initialStatus.activeSpeakers`.
- Add a `refreshInterval` (e.g. 4000ms) to the status hook so state converges even if invalidation is missed.

Symptom: "UI shows disconnected even though I just connected" / "picker still there after connecting". Cause: view derived display from the prop, not the live hook. Full recipe in `references/frontend/frontend-rebuild-anti-patterns/ssr-snapshot-staleness.md`.

## 2. Stripping a UI lib without removing its import graph

Removing deps from `package.json` is NOT enough:

1. `globals.css` still `@import "tw-animate-css";` → tsc/build fails (dep gone).
2. `components/ui/*` tree still imports removed packages (`@base-ui`, `cva`, `recharts`) → every file breaks.

Migration checklist:
- grep `src` for `components/ui/` refs + dead tokens (`text-primary`, `bg-card`, `glass`, `border-border`, `border-glass-border`, `text-text-secondary`).
- rewrite each consumer to new primitives.
- delete the whole `components/ui/` tree.
- replace `animate-fade-in-up` etc. with locally-defined keyframes.
- `tsc --noEmit` + `next build` green before committing.

## 3. Wiring two independent controls to one hook state

During a rewrite it's easy to bind two separate features to one hook's state. Symptom: toggling mic also toggles listen. Each control needs its OWN hook + state: `useMicTransmit(ws)` + `micActive` for transmit, `useVoiceListen(ws)` + `listen.active` for receive. Verify each control's props map to its own source before declaring done.

## 4. Don't forget brand/string renames in the rebuild

After restyling, leftover identity strings (old product name in `<title>`, `aria-label`, dashboard heading) make a "rebrand" look unfinished. After a structural rewrite, grep the whole `src` for the old name and fix every render path. (Note: `AGENTS.md`/docs files may be protected agent-instruction files — skip those, mention to the user.)

## 5. a11y lint can be zeroed without bloating

Decorative SVGs need `role="img"` + `aria-label` (or `<title>` + `aria-hidden`); `<audio>`/`<video>` need `aria-label` or a `biome-ignore` when intentionally uncaptioned; clickable `<div>` should become a real `<button>`; tooltip wrappers get a `biome-ignore` with reason. Doing these keeps `biome check` at 0 errors on a frontend that isn't a11y-gated in CI.

## 6. "Rombak penuh" means swap the shell, don't layer new on top of old

User said "rombak penuh fe, masih boring layoutnya". The natural first instinct is to keep the existing layout (Spine + StatusBar + padded main + max-width) and just swap the inner page body — that's a restyle, not a rombak, and the user will call it out: *"anda pemalas malah ingin membiarkan layout"*.

**Symptoms you did this:**
- The new content sits inside an old `<main className="mx-auto max-w-[1440px] p-6">` wrapper.
- Old `<Spine />` still renders as `fixed left-0 top-0 z-30` next to the new left rail, producing a double-shell.
- The new view renders its own `<TopBar>` because the shell didn't change — but the shell's `<StatusBar>` is still above it.
- Spacing tokens (`p-4`, `pb-24`, `md:p-6`) come from the old layout, not your design system.

**Fix: pathname-branch the layout, don't patch the body.**

In Next.js App Router, branch on `usePathname()` inside the parent `layout.tsx`:

```tsx
"use client";
import { usePathname } from "next/navigation";

export default function DashboardLayout({ children }: { children: React.ReactNode }) {
  const pathname = usePathname();
  const isConsole = pathname === "/dashboard" || pathname === "/dashboard/";

  return isConsole ? (
    <ConsoleShell>{children}</ConsoleShell>   // brand-new full-bleed shell
  ) : (
    <ClassicShell>{children}</ClassicShell>   // existing shell, untouched
  );
}
```

Match `pathname === "/dashboard"` exactly — *don't* use `startsWith("/dashboard")` or you'll swallow sibling routes (`/messages`, `/voice`, etc.) and the next rombak will hit the same trap. Sibling routes keep their classic shell until you give each one its own rombak, so a full-bleed `<div className="h-svh overflow-hidden">` doesn't push the nav into a 1440px max-width column.

If the rebuild genuinely changes every route under the parent, just rewrite `layout.tsx` wholesale. Pathname-branching is the escape hatch when only one route is being rombak'd.

**Why not patch the body?** Once you've written a `<main className="...">` and a left rail inside the page component, you've made the new design a hostage of the old shell. Future contributors will add padding, columns, or a sidebar to "fix the gaps" instead of removing the old wrapper. The branching layout is one extra component (`ConsoleShell`) but pays for itself the first time someone asks for a redesign.

## 7. Biome `--write --unsafe` will silently reformat unrelated files

`biome check --write --unsafe src/components/feed/` on a subdirectory will format every file in `src/` that biome considers unsafe-to-format-by-default, not just the ones in your target dir. On a real monorepo this can pull 10–20 unrelated files into the diff (`media/view.tsx`, `messages/view.tsx`, `charts/radial-gauge.tsx`, etc.) and balloon the PR. The files are unrelated to the rombak — only formatting.

**Fix, before committing:**

```bash
git add -p   # or stage only the files you actually edited
# or, after staging everything:
git diff --cached --name-only | xargs git diff --cached --stat
# anything you didn't intend to touch:
git restore --staged <file> && git checkout -- <file>
```

The safer pattern is to limit biome's scope to just your new files:

```bash
biome check --write --unsafe \
  src/components/feed \
  src/components/layout/dash-left-rail.tsx \
  src/components/layout/dash-right-rail.tsx \
  src/components/layout/dash-top-bar.tsx \
  src/app/\(dashboard\)/dashboard/view.tsx \
  src/app/\(dashboard\)/layout.tsx
```

Then `git status -s` shows only your files. If unrelated files still appear, that's a pre-existing biome debt — restore them and ship a separate "format-only" PR.

**Anti-pattern shortcut:** when you're shipping a UI rebuild, run `biome check --write --unsafe .` *first* as a dedicated commit, then build your rombak on top of a clean baseline. Mixing format-only changes into the rombak commit makes review impossible.

## 8. Live event feed needs a synthetic-seed bridge between SSR and WS

A realtime feed (chat stream, event horizon, audit log) typically:
1. Server Component fetches aggregate data on first paint (`getDashboardStats`, `getActivity(14)`).
2. Client Component opens a WebSocket and subscribes to `message_created` / equivalent.
3. WS events arrive in ~50–500ms, but the user sees a blank feed in that window.

If you only show a spinner until the first WS event lands, the page looks dead. If you only show the SSR aggregates, the feed stays empty for ages because aggregates aren't per-message.

**Fix: derive synthetic seed events from the SSR aggregates.**

For each daily bucket in the SSR activity response, push N synthetic events into the feed's ring buffer where N = `min(8, bucket.messages)`. Tag them clearly (e.g. excerpt prefix `seed: synthetic …`) so real WS events don't get visually confused with backfill. When the first real WS event arrives, prepend it — the user sees the backfill as history and the live stream on top.

```tsx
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
        ts: ts - i * 90_000,
        severity: flaggedRow ? "vermilion" : "signal",
        actor: flaggedRow ? "ai-moderator" : `seed-user-${i + 1}`,
        action: flaggedRow ? "flagged" : "sent",
        excerpt: `seed: synthetic ${flaggedRow ? "flagged" : "clean"} event (${d.day})`,
        tag: flaggedRow ? "ai:flag" : null,
      });
    }
  }
  return out.slice(-48).reverse();
}, [initialActivity]);
```

The ring buffer caps at e.g. 200 items, so seed cost stays bounded. Don't try to be clever and *fetch* `/api/messages?limit=50` from the server component as well — it doubles the SSR payload and competes with the WS for ordering. Aggregates are enough for visual continuity; the WS provides truth from the moment it connects.

## 9. Swapping the component library under a live app: skin it, don't rewrite call sites

When the task is "rebuild the frontend on library X" and the app already has 40+ files calling a local `Button`/`Input`/`Dialog`, rewrite the **skin** and keep the call-site API. The old `variant`/`size` props become a class map plus whatever attribute the new library reads for state; the app keeps compiling while the look changes underneath it.

- **Check the new primitive's real prop list before promising a drop-in.** A library `Button` that has no `variant` prop (the look comes from a `data-*` attribute) still accepts the app's `variant` if your skin consumes it — but only if the skin sets that attribute, not just a class.
- **Keep destructive confirms on the library's dialog primitive** so pending state comes from the action's promise instead of a hand-rolled `busy` flag, and so Escape/outside-press/focus-return are the library's problem, not yours.
- **Delete a dependency only after grepping `src/` for it, not after grepping `package.json`.** A doc comment naming the library is not a caller; a barrel file re-exporting a wrapper is. Remove the file first, then the package, then let the lockfile settle in the same commit.
- **A design rewrite inherits the old data layer's bugs, and QA will find them.** Rebuilding the markup is when silent failures become visible: a clipboard write that was swallowed by a `catch {}`, an empty-state string pointing at a drop target that does not exist, three row buttons all named "Delete". Fix them in the same pass — they are the difference between a redesign and a redesign that still lies to the user.

### Table columns must be declared, not auto-sized

After a restyle, `table-layout: auto` collapses the name column to a narrow strip while numeric columns hog space, because auto layout distributes by content. Declare widths on every cell: `w-full` on the flexible name-ish column, `w-px` on numeric and action columns (it sizes to content and stops the column eating the remainder), `hidden w-px sm:table-cell` on secondary ones. Then **measure** the rendered widths in the browser rather than eyeballing the screenshot.

### Per-row accessible names

Three rows of `Open` / `Delete` are three identical controls to a screen reader and to an agent. Add the row's subject to each label (`Open bucket media`, `Delete bucket media`) at the call site, not by numbering them.

## 10. Tidying the data layer after a framework migration: hunt "dead by construction" code

A migrated frontend compiles and renders while whole guards inside it cannot
fire. "Tidy the app flow" means finding those, not restyling. Three shapes, all
found in one pass on a Next→Vite port that was already green:

**Parallel transports that drifted.** Three modules named for the same job
(`orpc-client`, `api-client`, `orpc`) plus two near-identically-named pure
modules (`shape`, `shaping`). The tell is one function defined twice:

```bash
grep -rnE '^export (async )?function' src/lib/*.ts | sed 's/.*function //;s/(.*//' | sort | uniq -d
```

Two hits of the same name in different transport files means callers got
whichever version their import path happened to reach — one `async`, one not,
returning the same thing. Collapse to **one module per layer with one direction
of dependency** (`wire → procedures → hooks → components`; errors/shape pure and
imported by all), and give every procedure a named function so a hook never
names a procedure path. When a type is declared in the hook module and needed by
the procedure module, move it down a layer — the cycle only "works" by accident.

**Classes that are never constructed.** A retry guard read
`error instanceof RPCError && !error.retryable`, and `RPCError` was thrown by
nothing — the transport threw two other classes. So the guard never fired and a
404 was retried. Check both sides before trusting any `instanceof`:

```bash
grep -rn 'instanceof \(RPC\|Orpc\)' src/   # the readers
grep -rn 'new RPCError(' src/               # the constructors — zero means dead guard
```

Replace the class with a predicate over the types that are *actually* thrown,
and put the taxonomy in its own leaf module so the reader does not import the
transport. Keep the two error kinds distinct: a proxy 404 and a document 404
mean different things and the UI must not collapse them.

**Policies stated twice, where the inner copy wins.** After fixing the guard the
retry policy was still dead: 12 hooks each set `retry: false`, so the client
default never applied. Any `grep -c 'retry:'` > 0 across the hook file is the
signal. Remove the per-hook override and leave **one** policy in the client,
keeping a local override only where a hook documents why (a poll interval a
retry would fight). A policy stated twice is a policy that disagrees with
itself, and the losing copy is whichever one a reader is not looking at.

**Verify by counting requests, not by reading code.** Stub `window.fetch` to
count calls per procedure path, then assert the observable difference:

| Server answer | Expected calls |
|---|---|
| 404 | 1 (no retry) |
| 500 | 2 (one retry) |

Both returned 1 before the fix — that is how you prove the guard was inert
rather than merely ugly. Keep the counting stub in the browser session; it is
faster and more convincing than a unit test of the predicate alone.

### A test that constructs its own subject proves nothing about the production path

The suite passed 247 tests while the retry guard could not fire, because the
error tests did `new RPCError(...)` directly. A unit test of a predicate is only
worth what the *transport* throws into it — construct the type the real code
path produces, and pin the negative case too (`isNotFound(new OrpcTransportError("x", 404))` must be `false`).

### Leftover framework directives are not inert documentation

After leaving Next, 11 files still began with `"use client"`. In Vite it is a
harmless string literal, which is exactly why it survives: nothing fails, and it
teaches the next reader that this is still a Next app. Grep and strip it in the
same pass as the dependency removal:

```bash
grep -rln '^"use client"' src/
```

### Separate biome reformat from your edits before reporting a diff

A one-line edit showed as 765 changed lines. `git diff -w --stat <file>` (and a
`git diff -w | grep '^[+-]'` sample) tells you whether it is whitespace/reformat
noise or real change — check before describing the diff to the user, and stage
`-p` so the reformat does not ride along in the commit.

## Verification loop (this project)

- `npx tsc --noEmit` → 0 errors
- `npx next build` → green (count routes)
- `npx biome check src` → 0 errors (warnings may remain for intentional design-system patterns)
- commit (author = project owner, NO AI trailer per user pref), push, watch `deploy.yml` CI, then curl every route for HTTP 200 + grep for the restored controls' marker strings in the served HTML.
- For live-event feeds: open browser, watch the feed render seed events within ~100ms of mount, then verify a real event arrives within ~1s and prepends above the backfill.
