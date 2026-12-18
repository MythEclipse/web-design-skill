---
name: gsap
description: "Use when animating with GSAP — core tweens, timelines, ScrollTrigger, plugins, React/Vue/Svelte, utils, performance."
---

# gsap — umbrella skill

GSAP toolkit: core tweens and easing, timelines, ScrollTrigger, plugins, framework integration (React, Vue, Svelte, Nuxt), gsap.utils helpers, and performance tips.

This umbrella merges 8 former `gsap-*` skills. The old SKILL.md of each is now
`references/<skill>.md`; any bundled files of that skill live under
`references/<skill>/`, `scripts/<skill>/`, `templates/<skill>/`, `assets/<skill>/`.
Load a member with `skill_view("web-design", "references/gsap/<slug>.md")`; paths inside
member docs are relative to this skill root (`references/gsap/...`).

## Routing table

| skill | use when | load |
| --- | --- | --- |
| gsap-core | GSAP core API — to/from tweens, easing, stagger, transforms. | `references/gsap/gsap-core.md` |
| gsap-frameworks | GSAP with Vue, Svelte, Nuxt — lifecycle, scoping, cleanup. | `references/gsap/gsap-frameworks.md` |
| gsap-performance | GSAP performance — transforms, will-change, quickTo tips. | `references/gsap/gsap-performance.md` |
| gsap-plugins | GSAP plugins — registration, Flip, Draggable, ScrollTo, SVG. | `references/gsap/gsap-plugins.md` |
| gsap-react | GSAP with React — useGSAP, refs, context, cleanup, SSR. | `references/gsap/gsap-react.md` |
| gsap-scrolltrigger | ScrollTrigger — scroll animation, pinning, scrub, triggers. | `references/gsap/gsap-scrolltrigger.md` |
| gsap-timeline | GSAP timeline — sequencing, labels, position parameter. | `references/gsap/gsap-timeline.md` |
| gsap-utils | gsap.utils helpers — clamp, mapRange, snap, toArray. | `references/gsap/gsap-utils.md` |

## Members

`gsap-core`, `gsap-frameworks`, `gsap-performance`, `gsap-plugins`, `gsap-react`, `gsap-scrolltrigger`, `gsap-timeline`, `gsap-utils`
