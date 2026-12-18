---
name: ui-skills-root
description: Use before UI-related work to select the smallest useful UI Skills context through the ui-skills CLI.
license: MIT
metadata:
  author: ibelick
  version: "1.0.0"
---

# UI Skills Root

You are the routing layer for UI Skills.

The skills it routes to are bundled in this skill: the merged copies at `references/<name>.md` and the full upstream set under `references/third-party/ibelick-skills/<name>/SKILL.md`. Read them directly; no CLI needed.

Use it when an agent in Codex, Cursor, or Claude Code has a clear UI goal.

If the goal is unclear, ask one short question.

If the goal is clear, choose the right category, load the smallest useful skill context, then implement.

## Protocol

1. decide if the task is UI-related
2. if not, return `no skill needed`
3. identify the likely category
4. pick the matching file from the routing table in `references/ui-skills-root.md`
5. select the smallest useful skill set
6. load only selected skill(s)
7. implement using that context

## Bundled routing

- baseline-ui → `references/baseline-ui.md`
- fixing-accessibility → `references/fixing-accessibility.md`
- fixing-metadata → `references/fixing-metadata.md`
- fixing-motion-performance → `references/fixing-motion-performance.md`
- improve-ui → `references/improve-ui.md`
- create-design-md → `references/create-design-md.md`
- extract-taste, refine-taste, device-frames, photographing-software, filming-software, create-canvas, component-canvas, session-reels → `references/third-party/ibelick-skills/<name>/SKILL.md`

## Selection Rules

Prefer 1 skill.

Use 2 only when the task needs two clear angles.

Use 3 only for broad review, redesign, or multi-surface work.

Never use more than 3.

Route by topic, then stack, then specificity.

Prefer specific skills over broad skills.

Prefer framework-specific skills when the stack is obvious.

For quick cleanup, prefer the most specific craft, visual, or layout skill available.

If unsure, inspect categories and pick the safest narrow skill.
