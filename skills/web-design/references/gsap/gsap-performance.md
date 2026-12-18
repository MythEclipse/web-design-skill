
# GSAP Performance

## When to Use This Skill

Apply when optimizing GSAP animations for smooth 60fps, reducing layout/paint cost, or when the user asks about animation performance, jank, FPS, or optimization.

**Related skills:** Build animations with `gsap-core` and `gsap-timeline`; ScrollTrigger tips in `gsap-scrolltrigger`.

## Prefer Transform and Opacity

Animating `transform` (`x`, `y`, `scaleX/Y`, `rotation*`, `skew*`) and `opacity` keeps work on the compositor and avoids layout/paint.

- ✅ Prefer: `x`, `y`, `scale`, `rotation`, `opacity`.
- ❌ Avoid when possible: `width`, `height`, `top`, `left`, `margin`, `padding` (they trigger layout).

GSAP's `x`/`y` use transforms by default — use them instead of `left`/`top` for movement.

## will-change

Use CSS `will-change: transform` on elements that animate — hints the browser to promote the layer. Do NOT set it on every element "just in case".

## Batch Reads and Writes

GSAP batches internally. When mixing with direct DOM reads/writes, do all reads first, then all writes — avoid interleaving that causes layout thrashing.

## Many Elements (Stagger, Lists)

- Use `stagger` instead of many separate tweens with manual delays.
- For long lists consider virtualization or animating only visible items.
- Reuse timelines; avoid creating new timelines every frame.

## Frequently Updated Properties (mouse followers)

Use `gsap.quickTo()` — reuses a single tween instead of creating new ones per update:

```javascript
let xTo = gsap.quickTo("#id", "x", { duration: 0.4, ease: "power3" }),
    yTo = gsap.quickTo("#id", "y", { duration: 0.4, ease: "power3" });

document.querySelector("#container").addEventListener("mousemove", (e) => {
  xTo(e.pageX);
  yTo(e.pageY);
});
```

## ScrollTrigger and Performance

- `pin: true` promotes the pinned element; pin only what's needed.
- Small `scrub` value (e.g. `scrub: 1`) can reduce scroll work; test on low-end devices.
- Call `ScrollTrigger.refresh()` only when layout actually changes; debounce when possible.

## Reduce Simultaneous Work

- Pause/kill off-screen or inactive animations.
- Avoid animating huge numbers of properties on many elements at once; simplify or sequence.

## Best Practices

- Animate transform + opacity; `will-change` only on animating elements.
- Use `stagger` instead of manual-delay tween chains.
- Use `quickTo()` for mouse followers and high-frequency updates.
- Clean up off-screen animations.

## Do Not

- Animate layout properties for movement when transforms achieve the same look.
- Create hundreds of overlapping tweens/ScrollTriggers without low-end testing.
- Ignore cleanup — stray tweens keep running and hurt performance.

## Learn More

https://gsap.com/docs/v3/GSAP/gsap.quickTo/

---

## Original frontmatter (pre-merge)

```yaml
name: gsap-performance
description: GSAP performance — transforms, will-change, quickTo tips.
license: MIT
author: GreenSock, Hermes Agent
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [gsap, performance, animation, frontend]
    related_skills: [gsap-core, gsap-timeline, gsap-scrolltrigger]
```
