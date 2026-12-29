
# Image lazy-loading, lightbox, and overlay a11y (Next.js + SWR dashboard)

App stack: Next.js (App Router) + SWR + base-ui + Tailwind v4 + biome. Verified 2026-08-03.

## Lazy-load sweep

Rule: every `<img>` that can be below the fold gets `loading="lazy" decoding="async"`.
Best single-point leverage: patch the shared `AvatarImage` in
`components/ui/avatar.tsx` — it covers message cards, search panel, dashboard users
(all render avatars via `@/components/ui/avatar`), no per-callsite changes needed.

```tsx
<AvatarPrimitive.Image
  data-slot="avatar-image"
  className={cn("aspect-square size-full rounded-full object-cover", className)}
  loading="lazy"
  decoding="async"
  {...props}
/>
```

Exceptions that must stay eager: the active lightbox image (`loading="eager"`).

Note: static export (`output: "export"`) + `images: { unoptimized: true }` means NO
`next/image` — plain `<img>` is correct here. biome `noImgElement` warnings are
pre-existing and expected; do not "fix" them by importing next/image (it doesn't work
with static export).

## Lightbox component (fullscreen viewer)

`components/messages/lightbox.tsx` — keyboard nav (←/→/Esc), counter, click backdrop
to close, body scroll lock while open:

```tsx
const [index, setIndex] = useState(initialIndex);
useEffect(() => { if (open) setIndex(initialIndex); }, [open, initialIndex]);
useEffect(() => {
  if (!open) return;
  const onKey = (e: KeyboardEvent) => {
    if (e.key === "Escape") onClose();
    if (e.key === "ArrowLeft") prev();
    if (e.key === "ArrowRight") next();
  };
  document.addEventListener("keydown", onKey);
  document.body.style.overflow = "hidden";
  return () => { document.removeEventListener("keydown", onKey); document.body.style.overflow = ""; };
}, [open, onClose, prev, next]);
```

Wire-up pattern: page holds `const [lightbox, setLightbox] = useState<{images, index} | null>(null)`;
detail view receives `onImageClick={(index) => setLightbox({ images: filteredImgs, index })}`;
render `<Lightbox images={...} initialIndex={...} open onClose={...} />` at page root.

## Biome a11y pitfalls when building overlays (learned the hard way)

biome's a11y rules fire hard on interactive overlay markup. Exact fixes that pass:

- **`lint/a11y/useKeyWithClickEvents` on the overlay root div** → add
  `onKeyDown` (Escape) + `tabIndex={-1}` to the `role="dialog"` root:
  ```tsx
  <div role="dialog" aria-modal="true" onClick={onClose}
       onKeyDown={(e) => { if (e.key === "Escape") onClose(); }} tabIndex={-1}>
  ```
- **`lint/a11y/noStaticElementInteractions` / `useAriaPropsSupportedByRole` on a
  wrapper div with `onClick` stopPropagation** → DON'T put click handlers on plain
  divs. Move the `stopPropagation` onto the `<img>` itself OR let the click bubble
  (clicking the image closes the lightbox — acceptable UX). Keep wrapper divs
  handler-free with no aria props.
- **`lint/a11y/useKeyWithClickEvents` on `<img onClick>`** → biome wants a keyboard
  equivalent for clickable imgs. Either wrap in a real `<button>` (native keyboard
  support) or drop the handler. Prefer wrapping in `<button type="button">` for
  zoom/select interactions (also gives cursor-zoom-in + aria-label for free).
- **`lint/performance/noImgElement`** → expected warning under static export; leave it.

## React hooks ordering pitfall (caught in this session)

`useState` placed AFTER an early `return` is a rules-of-hooks violation — biome/tsc
won't always catch it, React will crash conditionally. In `ai-analysis-panel.tsx` the
expand/collapse state was initially added after `if (!status || status === "pending") return ...`.
Fix: move the hook to the top of the component body:

```tsx
export function AiAnalysisPanel({...}: Props) {
  const [expanded, setExpanded] = useState(false);   // BEFORE any early return
  if (!status || status === "pending") return (...);
  ...
}
```

## Verification (full loop used)

1. `./node_modules/.bin/tsc --noEmit` — 0 errors
2. `./node_modules/.bin/biome check --write <paths>` → re-run plain check; 0 errors
   (noImgElement warnings acceptable)
3. `./node_modules/.bin/next build` — all routes static (8 routes listed)
4. Commit + push to GitHub (CI: Build & Deploy (Nix) auto-runs)
6. **Live check**: site 200 + verify the NEW JS chunk is actually served:
   ```bash
   # find the chunk name containing the lightbox marker:
   grep -rl "aria-modal\|Image viewer" out/_next/static/chunks/*.js | head -1
   # then confirm the VPS serves it:
   curl -s "http://127.0.0.1:4009/_next/static/chunks/<chunk>.js" | grep -c "aria-modal"
   ```
   A 200 on the page alone does NOT prove the new bundle is live — static export
   serves HTML shell + hashed JS chunks; the chunk hash changes per build.

## UI polish pattern for this user ("perbagus")

When asked to improve a FE, prioritize visible value: lazy images, click-to-zoom,
expand/collapse on long text, counter badges. The user's directive (2026-08-01):
"utamakan FE/BE dengan data yang detail, bermanfaat, dan keren untuk user — bukan
sekadar refactor internal."
