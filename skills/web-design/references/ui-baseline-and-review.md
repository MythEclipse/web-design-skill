---
name: ui-baseline-and-review
description: "Anti-slop UI baseline, review rules & production floor."
---

# Baseline UI & Web Interface Checklist

Enforces an opinionated UI baseline to prevent AI-generated interface slop and provides a concrete `file:line` review checklist before shipping.

## How to use

- Apply these constraints to any UI work in this conversation.
- When reviewing `<file>`, report violations grouped by file in `file:line` format: quote the snippet, state why it matters in one short sentence, and give a concrete fix. Output `✓ pass` for clean files.

## Stack & Primitives

- Use Tailwind CSS defaults unless custom values already exist or are explicitly requested
- Use `motion/react` (formerly `framer-motion`) when JavaScript animation is required
- Prefer `tw-animate-css` for entrance and micro-animations in Tailwind CSS
- Use `cn` utility (`clsx` + `tailwind-merge`) for class logic
- Use accessible component primitives (`Base UI`, `React Aria`, `Radix`) for anything with keyboard or focus behavior; prefer the project's existing primitives and never mix primitive systems inside the same surface
- Prefer `Base UI` for new primitives if compatible with the stack

## Accessibility & Focus States

- Icon-only buttons need `aria-label`; decorative icons need `aria-hidden="true"`
- Use `<button>` for actions and `<a>`/`<Link>` for navigation — never `<div onClick>`
- Every form control needs a connected `<label>` (or `aria-label`); images need `alt` (or `alt=""` if decorative)
- Async updates (toasts, validation) need `aria-live="polite"`; headings stay sequential with a skip link and `scroll-margin-top` on anchors
- Visible focus via `:focus-visible` (e.g., `focus-visible:ring-*`); never `outline-none` without a replacement; use `:focus-within` for compound controls
- Deep rules, WCAG 2.2 criteria, and CLI scanner: `references/accessibility.md`

## Forms & Interaction

- Use an `AlertDialog` / confirmation modal or undo window for destructive or irreversible actions
- Prefer structural skeletons for loading states
- Use `h-dvh` instead of `h-screen`; respect `env(safe-area-inset-*)` for fixed/full-bleed elements
- Provide meaningful `name`, `autocomplete` (`"off"` on non-auth fields), `type`, and `inputmode`; disable `spellCheck` on emails, codes, and usernames
- Never block paste in `input` or `textarea` elements
- Checkboxes/radios: label + control share one hit target (no dead zone)
- Keep submit enabled until the request starts (show spinner during request); show inline errors next to the field and focus the first error on submit
- End placeholders with `…` and show an example pattern
- Warn before navigating away with unsaved changes (`beforeunload` or router guard)
- Reflect filters, tabs, pagination, and expanded panels in the URL query params; hierarchical folder trees use recursive `<ul>` with depth indentation (see `references/nextjs/hierarchical-folder-structure.md`)

## Animation

- Do not add animation unless requested or purposeful
- Animate only compositor properties (`transform`, `opacity`); never `transition: all` — list properties explicitly
- Do not animate layout properties (`width`, `height`, `top`, `left`, `margin`, `padding`) or large `blur()` / `backdrop-filter` surfaces
- Prefer `ease-out` on entrance; keep interaction feedback `<=200ms`; keep animations interruptible
- Set `transform-origin` explicitly (SVG: transform on `<g>` with `transform-box: fill-box; transform-origin: center`)
- Pause looping animations when off-screen and respect `prefers-reduced-motion`
- Full scroll-driven recipes and jank remediation: `references/motion-patterns.md`

## Typography & Copy

- Use `text-balance` for headings and `text-pretty` for body/paragraphs
- Use `tabular-nums` for data/comparison columns
- Use `…` (ellipsis) instead of `...`, curly quotes `“ ”` instead of `"`, and non-breaking spaces (`10&nbsp;MB`, `⌘&nbsp;K`)
- End loading labels with `…` (`"Loading…"`, `"Saving…"`)
- Handle long content with `truncate`, `line-clamp-*`, or `break-words`; put `min-w-0` on flex children so truncation works
- Don't modify `letter-spacing` (`tracking-*`) unless explicitly requested
- Active voice, specific CTA labels (`"Save API Key"` not `"Continue"`), numerals for counts (`"8 deployments"`), actionable error messages

## Images, Media & Performance

- Give `<img>` explicit `width` and `height` (prevent CLS); below-fold: `loading="lazy"`; above-fold critical: `priority` / `fetchpriority="high"`
- Virtualize large lists (`>50` items) with `virtua` or `content-visibility: auto`
- No layout reads (`getBoundingClientRect`, `offsetHeight`, `scrollTop`) during render; batch DOM reads before writes
- Don't apply `will-change` outside an active animation; don't use `useEffect` for logic that belongs in render
- Add `<link rel="preconnect">` for CDN/asset domains and `font-display: swap` for critical fonts

## Touch, Layout, Dark Mode, i18n & Hydration

- Use `touch-action: manipulation`, deliberate `-webkit-tap-highlight-color`, and `overscroll-behavior: contain` on modals/drawers/sheets
- Use `autoFocus` sparingly (desktop only, one primary input; avoid on mobile)
- Use a fixed `z-index` scale (no arbitrary `z-*`) and `size-*` for square elements
- Set `color-scheme: dark` on `<html>` for dark themes, matching `<meta name="theme-color">`, and explicit `background-color`/`color` on native `<select>`
- Format dates/numbers/currency with `Intl.DateTimeFormat` / `Intl.NumberFormat`; detect locale via `Accept-Language`/`navigator.languages`; wrap brand names and code tokens with `translate="no"`
- Controlled inputs with `value` need `onChange`; guard date/time rendering against SSR hydration mismatches

## Design Anti-Slop & Hard Red Flags

- Don't use gradients (especially purple/multicolor) or glow effects as primary affordances unless explicitly requested
- Prefer the default Tailwind shadow scale; give empty states one clear next action; limit accent color to one per view
- Prefer existing theme or Tailwind tokens before introducing new ones

**Always flag**: `user-scalable=no` / `maximum-scale=1`, `onPaste` + `preventDefault`, `transition: all`, `outline-none` without replacement, inline `onClick` navigation without `<a>`, `<div>`/`<span>` click handlers, images without dimensions, unvirtualized large lists, unlabeled inputs, icon buttons without `aria-label`, hardcoded date/number formats, unjustified `autoFocus`.

## When the problem is structural

These constraints stop slop, but a UI can satisfy every one of them and still be a grid of identical rounded cards. When the brief is "make it less monotonous / more creative" or the page is a dashboard of equal panels, load **`references/anti-template-layouts.md`**.

## Bundled Review Rules & Anti-Slop Audits

| resource | load |
|---|---|
| Concrete web interface review checklist | `references/ui-baseline-and-review/web-interface-review-rules.md` |
| Production UI engineering guide | `references/ui-baseline-and-review/production-ui-engineering/SKILL.md` |
| Passive anti-slop gate & evidence-backed audit | `references/ui-baseline-and-review/anti-slop-audit/no-ai-design-slop/SKILL.md` · `.../audit-ai-design-slop/SKILL.md` |
