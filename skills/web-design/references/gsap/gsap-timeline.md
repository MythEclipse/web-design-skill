
# GSAP Timeline

## When to Use This Skill

Apply when building multi-step animations, coordinating several tweens in sequence or parallel, or when the user asks about timelines, sequencing, or keyframe-style animation in GSAP.

**Related skills:** For single tweens use `gsap-core`; for scroll-driven timelines use `gsap-scrolltrigger`; for React use `gsap-react`.

## Creating a Timeline

```javascript
const tl = gsap.timeline();
tl.to(".a", { x: 100, duration: 1 })
  .to(".b", { y: 50, duration: 0.5 })
  .to(".c", { opacity: 0, duration: 0.3 });
```

By default, tweens are appended one after another. Use the **position parameter** to place tweens at specific times.

## Position Parameter

Third argument controls placement:

- **Absolute**: `1` — start at 1 second.
- **Relative**: `"+=0.5"` — 0.5s after end; `"-=0.2"` — 0.2s before end.
- **Label**: `"labelName"` — at that label; `"labelName+=0.3"` — 0.3s after label.
- **Placement**: `"<"` — start when recently-added animation starts; `">"` — when it ends (default); `"<0.2"` — 0.2s after previous start.

```javascript
tl.to(".a", { x: 100 }, 0);           // at 0
tl.to(".b", { y: 50 }, "+=0.5");      // 0.5s after last end
tl.to(".c", { opacity: 0 }, "<");     // same start as previous
tl.to(".d", { scale: 2 }, "<0.2");    // 0.2s after previous start
```

## Timeline Defaults

Pass defaults so all child tweens inherit:

```javascript
const tl = gsap.timeline({ defaults: { duration: 0.5, ease: "power2.out" } });
tl.to(".a", { x: 100 }).to(".b", { y: 50 }); // both inherit
```

## Timeline Options (constructor)

- `paused: true` — create paused; call `.play()` to start.
- `repeat`, `yoyo` — same as tweens; apply to whole timeline.
- `onComplete`, `onStart`, `onUpdate` — timeline-level callbacks.
- `defaults` — vars merged into every child tween.

## Labels

```javascript
tl.addLabel("intro", 0);
tl.to(".a", { x: 100 }, "intro");
tl.addLabel("outro", "+=0.5");
tl.to(".b", { opacity: 0 }, "outro");

tl.play("outro");                  // start from "outro"
tl.tweenFromTo("intro", "outro"); // animate playhead intro → outro
```

## Nesting Timelines

```javascript
const master = gsap.timeline();
const child = gsap.timeline();
child.to(".a", { x: 100 }).to(".b", { y: 50 });
master.add(child, 0);
master.to(".c", { opacity: 0 }, "+=0.2");
```

## Controlling Playback

- `tl.play()` / `tl.pause()`
- `tl.reverse()`
- `tl.restart()` — from start
- `tl.time(2)` — seek to 2 seconds
- `tl.progress(0.5)` — seek to 50%
- `tl.kill()` — kill timeline and its children

## Best Practices

- Prefer timelines for sequencing over chained delays.
- Use the position parameter for precise placement.
- Add labels with `addLabel()` for readable sequencing.
- Pass defaults into the constructor when children share config.
- Put ScrollTrigger on the timeline (or top-level tween), not on child tweens inside a timeline.

## Do Not

- Chain animations with `delay` when a timeline can sequence them.
- Forget that timeline duration is determined by its children, not set on the constructor.
- Nest animations containing a ScrollTrigger inside another animation.

## Learn More

https://gsap.com/docs/v3/GSAP/Timeline/

---

## Original frontmatter (pre-merge)

```yaml
name: gsap-timeline
description: GSAP timeline — sequencing, labels, position parameter.
license: MIT
author: GreenSock, Hermes Agent
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [gsap, animation, timeline, sequencing, frontend]
    related_skills: [gsap-core, gsap-scrolltrigger, gsap-react]
```
