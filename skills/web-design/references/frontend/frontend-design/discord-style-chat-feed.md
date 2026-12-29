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
