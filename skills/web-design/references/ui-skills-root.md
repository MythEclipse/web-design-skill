---
name: ui-skills-root
description: Use when routing UI design or fix tasks.
license: MIT
metadata: {'author': 'ibelick', 'version': '1.0.0'}
version: "1.0.0"
author: "ibelick"
---
# UI Skills Root

You are the routing layer for UI Skills. Every skill is bundled in this skill under `references/` (the original ibelick set also in `references/third-party/ibelick-skills/`), so route by reading the files here — no CLI or network call is needed.

Use it when the agent has a clear UI goal.

If the goal is unclear, ask one short question.

If the goal is clear, choose the right category, load the smallest useful skill context, then implement.

## Protocol

1. decide if the task is UI-related
2. if not, return `no skill needed`
3. identify the likely category
4. pick the matching reference file below
5. select the smallest useful skill set (1, at most 3)
6. load only selected reference(s)
7. implement using that context

## Routing table (load `references/<file>`)

| category | skill | load |
|---|---|---|
| cleanup / polish | baseline-ui | `references/baseline-ui.md` |
| accessibility fix | fixing-accessibility | `references/fixing-accessibility.md` |
| metadata / SEO | fixing-metadata | `references/fixing-metadata.md` |
| motion performance | fixing-motion-performance | `references/fixing-motion-performance.md` |
| audit → plan | improve-ui | `references/improve-ui.md` |
| DESIGN.md spec | create-design-md | `references/create-design-md.md` |
| taste extraction / refine | extract-taste, refine-taste | `references/third-party/ibelick-skills/extract-taste/SKILL.md`, `.../refine-taste/SKILL.md` |
| device frames / product shots | device-frames, photographing-software, filming-software | `references/third-party/ibelick-skills/<name>/SKILL.md` |
| canvases | create-canvas, component-canvas | `references/third-party/ibelick-skills/<name>/SKILL.md` |
| session reels | session-reels | `references/third-party/ibelick-skills/session-reels/SKILL.md` |

## Selection Rules

Prefer 1 skill.

Use 2 only when the task needs two clear angles.

Use 3 only for broad review, redesign, or multi-surface work.

Never use more than 3.

Route by topic, then stack, then specificity.

Prefer specific skills over broad skills.

Prefer framework-specific skills when the stack is obvious.

For quick cleanup, prefer the most specific craft, visual, or layout skill available.

If unsure, read the top-level routing table in `SKILL.md` and pick the safest narrow skill.
