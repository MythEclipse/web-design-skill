# Mono + game-menu RESOLUTION (2026-08-24) — what the user accepted

Companion to `novelty-usability-rejection.md`. After the constellation
rollback, THIS direction shipped and was accepted. Commits 5f42c17,
1c8c0ca, 440ec41; live-verified on imphnen.asepharyana.my.id.

## The accepted brief
User: "temanya hitam putih tapi dengan animasi mirip menu game yang keren
untuk sidebar dan isinya juga keren, pastikan ringan di mobile."

## What that translated to (all polish ON TOP of the usable shell)
1. **Monochrome theme** — semantic tokens (`--color-signal/amber/vermilion`)
   became luminance greys in globals.css (dark+light); WebGL haze greyed via
   SIGNAL_RGB triplets; danger = inverted black/white badge + pulse (no red).
2. **Game-menu sidebar animation** — CSS-only `.game-nav-item` (corner
   brackets via clip-path ::before/::after, one-shot light sweep child span,
   staggered entrance via inline `--i` index var), `.game-marker` active
   triangle ▸ with nudge loop; mobile dock = white top bar for active tab;
   `.game-frame` cut-corner panel decoration on hero.
3. **Mobile lightness gate** — AmbientCanvas WebGL early-return when
   <768px / pointer:coarse / saveData / deviceMemory≤4; glass blur 18→8px
   <md; shorter durations; shimmer/scan-line hidden <md.
4. **Bugfix found during visual verify** — `usePathname()` returns
   `/dashboard/` (trailingSlash:true) so strict `isActivePath` never matched;
   nav active state was silently dead in prod. Normalize trailing slash.

See the GMW frontend skill (`gmw-frontend-design-system`) for the mobile-lightness gate details.

## Why this matters for future redesigns
- "Keren" from this user = decisive THEME + characterful ANIMATION +
  PERFORMANCE, applied to the familiar shell — not a new navigation metaphor.
- Verify visually by asking about the SPECIFIC requested feature ("corner
  brackets and triangle marker visible on the active item?") — DOM geometry
  check first (getBoundingClientRect), vision second; tiny 7–11px markers get
  missed by generic screenshot review.
