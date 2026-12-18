# Extending an already-accepted rombak direction to more routes

Companion to `novelty-usability-rejection.md` and `mono-gamemenu-resolution.md`.
Those cover the FIRST design decision (what direction to take, and why a
radical navigation metaphor got rejected). This file covers the FOLLOW-UP
task: user says "rombak route X juga" / "lanjutin ke route lain" after a
tactical-HUD + GSAP + monochrome direction is ALREADY accepted on some routes.

**PENDING**: this content should be pointer-linked from SKILL.md's "Relasi"
section (a one-line "Extend accepted direction to more routes → this file")
but the skill_view read-before-write gate was dedup-locked this session
(content_returned:false persists for the rest of the turn with no recovery —
see `hermes-agent` memory notes on this quirk). Apply that SKILL.md pointer
patch next time this skill is loaded in a fresh turn.

## Principle: this is an EXTENSION, not a new design decision

Don't re-litigate the visual language. Check which routes are stale vs
already revamped:
```
git log --oneline -1 -- src/app/(dashboard)/<route>
```
Routes with an old commit message are next in line; routes with the GSAP/HUD
commit are done. Reuse the established hooks (e.g. `useStaggerReveal` in
`src/hooks/use-gsap-animation.ts`) instead of hand-rolling GSAP per component.

## Give each route ONE distinct micro-interaction motif

its own atomic commit + CI + live-verify:

| Route class | Motif |
|---|---|
| roster/list | per-item bar-fill (`width` tied to a derived score) + stagger reveal |
| live-presence (voice/speakers) | `useGSAP` `gsap.timeline({repeat:-1, yoyo:true})` pulse loop scoped ONLY to currently-active nodes; `tl.kill()` + `gsap.set(nodes, {clearProps: "..."})` on the effect cleanup return |
| log/feed | reuse the existing `.scan-line` CSS utility if present — check `globals.css` before adding a new animation class, it may already be in the reduced-motion kill-list |
| alert/queue | inverted-mono badge (`bg-ink text-canvas`, no color) + `gsap.timeline({repeat:-1, yoyo:true})` opacity pulse, gated to only run while count > 0 |
| metrics/leaderboard | GSAP count-up (`gsap.to({val:0}, {val:target, onUpdate: () => el.textContent = ...})`) synced with a `scaleX` bar-fill reveal, `transformOrigin: "left center"` |
| low-traffic/reference | plain CSS accordion via `grid-template-rows: 0fr` → `1fr` transition on the wrapping div — no JS animation needed, cheap and correct; don't reach for GSAP height tweens here |

## Non-negotiables even in a batch sweep

- One atomic commit PER ROUTE, even when the user's ask is "rombak semua
  route sisa sekaligus". Keeps `git revert` clean if the user rejects just
  one route's direction.
- Full per-route pipeline every time: format → `biome check --write` → lint
  (0 errors AND 0 warnings) → `tsc --noEmit` → build → commit → push →
  `gh run watch` → live `browser_vision` check on the deployed URL.
- Never claim a route "shipped" from reading code — always confirm via a real
  live screenshot/vision check that the route renders, nav/theme-toggle/
  command-palette still work, and the motif is visible.

## Pitfall: `gh run watch <id>` times out on multi-job matrix workflows

runs 4-6 parallel jobs, ~2-4min each) routinely blow past the foreground
180s cap on `gh run watch`. This is NOT a failure signal — just re-issue the
exact same `gh run watch <id> --exit-status` call again. It either resumes
streaming remaining job output or immediately returns "Run ... has already
completed with 'success'". Don't fall back to polling `gh run list` in a
loop; the re-watch call is simpler and gives the same pass/fail signal in one
shot.
