---
name: baseline-ui
description: Use when establishing a UI baseline first.
---
# Baseline UI

Enforces an opinionated UI baseline to prevent AI-generated interface slop.

## How to use

- `/baseline-ui`
  Apply these constraints to any UI work in this conversation.

- `/baseline-ui <file>`
  Review the file against all constraints below and output:
  - violations (quote the exact line/snippet)
  - why it matters (1 short sentence)
  - a concrete fix (code-level suggestion)

## Stack

- Use Tailwind CSS defaults unless custom values already exist or are explicitly requested
- Use `motion/react` (formerly `framer-motion`) when JavaScript animation is required
- Prefer `tw-animate-css` for entrance and micro-animations in Tailwind CSS
- Use `cn` utility (`clsx` + `tailwind-merge`) for class logic

## Components

- Use accessible component primitives for anything with keyboard or focus behavior (`Base UI`, `React Aria`, `Radix`)
- Use the project’s existing component primitives first
- Don't mix primitive systems within the same interaction surface
- Prefer [`Base UI`](https://base-ui.com/react/components) for new primitives if compatible with the stack
- Add an `aria-label` to icon-only buttons
- Don't rebuild keyboard or focus behavior by hand unless explicitly requested

## Interaction

- Use an `AlertDialog` for destructive or irreversible actions
- Prefer structural skeletons for loading states
- Don't use `h-screen`, use `h-dvh`
- Respect `safe-area-inset` for fixed elements
- Show errors next to where the action happens
- Don't block paste in `input` or `textarea` elements

## Animation

- Don't add animation unless it is explicitly requested
- Animate only compositor props (`transform`, `opacity`)
- Don't animate layout properties (`width`, `height`, `top`, `left`, `margin`, `padding`)
- Avoid animating paint properties (`background`, `color`) except for small, local UI (text, icons)
- Prefer `ease-out` on entrance
- Don't exceed `200ms` for interaction feedback
- Pause looping animations when off-screen
- Respect `prefers-reduced-motion`
- Don't introduce custom easing curves unless explicitly requested
- Avoid animating large images or full-screen surfaces

## Typography

- Use `text-balance` for headings and `text-pretty` for body/paragraphs
- Use `tabular-nums` for data
- Prefer `truncate` or `line-clamp` for dense UI
- Don't modify `letter-spacing` (`tracking-*`) unless explicitly requested

## Layout

- Use a fixed `z-index` scale (no arbitrary `z-*`)
- Prefer `size-*` for square elements instead of `w-*` + `h-*`

## Performance

- Don't animate large `blur()` or `backdrop-filter` surfaces
- Don't apply `will-change` outside an active animation
- Don't use `useEffect` for anything that can be expressed as render logic

## Design

- Don't use gradients unless explicitly requested
- Don't use purple or multicolor gradients
- Don't use glow effects as primary affordances
- Prefer Tailwind CSS default shadow scale unless explicitly requested
- Give empty states one clear next action
- Limit accent color usage to one per view
- Prefer existing theme or Tailwind CSS color tokens before introducing new ones

## When the problem is structural

These constraints stop slop, but a UI can satisfy every one of them and still be
a grid of identical rounded cards — the constraints have no opinion on *form*.
When the brief is "make it less monotonous / more creative" or the page is a
dashboard of equal panels, load **`anti-template-ui-composition`**: it carries the
diagnosis (seven symptoms of a template), the form-selection table (share vs
ranking vs path vs time series vs gauge vs wire), type-as-layout, rules instead
of containers, and the chart rules that stop a form from lying.
