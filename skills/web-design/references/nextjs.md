---
name: nextjs
description: "Use when building Next.js apps — scaffold, CI, Turbopack, SSR live state, UI component vendoring."
---

# nextjs — umbrella skill

Next.js toolkit: production app scaffold, CI build setup, Turbopack development, SSR live-state fixes, and Aceternity UI component vendoring.

This umbrella merges 5 former `nextjs-*` skills. The old SKILL.md of each is now
`references/<skill>.md`; any bundled files of that skill live under
`references/<skill>/`, `scripts/<skill>/`, `templates/<skill>/`, `assets/<skill>/`.
Load a member with `skill_view("web-design", "references/nextjs/<slug>.md")`; paths inside
member docs are relative to this skill root (`references/nextjs/...`).

## Routing table

| skill | use when | load |
| --- | --- | --- |
| nextjs-app-scaffold | Use when setting up a production Next.js app starter. | `references/nextjs/nextjs-app-scaffold.md` |
| nextjs-ci-build | Use when setting up CI for a Next.js app. | `references/nextjs/nextjs-ci-build.md` |
| nextjs-ssr-live-state | Use when SSR state won't update live after client mutation. | `references/nextjs/nextjs-ssr-live-state.md` |
| nextjs-turbopack | Use when developing Next.js apps with Turbopack. | `references/nextjs/nextjs-turbopack.md` |
| nextjs-ui-component-vendoring | Use when adding Aceternity UI components to a Next.js app. | `references/nextjs/nextjs-ui-component-vendoring.md` |

## Members

`nextjs-app-scaffold`, `nextjs-ci-build`, `nextjs-ssr-live-state`, `nextjs-turbopack`, `nextjs-ui-component-vendoring`
