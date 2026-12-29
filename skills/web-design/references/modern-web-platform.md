---
name: modern-web-platform
description: "Modern HTML, CSS, and JS web platform best practices."
---

# Modern Web Guidance

Standardized modern web platform best practices for HTML/CSS/JS. Use them at the **start** of implementing or updating any web UI, CSS layout/animation, or client-side JS logic (dates/timezones, sanitization, performance, accessibility, UX). All 210 guides are bundled offline, one flat folder at `references/modern-web-platform/` named `<area>-<id>.md` — read them directly; nothing needs the network.

## How to use the bundled guides

1. **Pick the area** — every guide sits flat in `references/modern-web-platform/` with an area prefix: `accessibility-`, `built-in-ai-`, `css-`, `forms-`, `html-`, `js-`, `performance-`, `privacy-`, `pwa-`, `security-`, `ui-atoms-`, `ui-behaviors-`, `ui-components-`, `user-experience-`, `visual-design-`, `wasm-`, `webmcp-`.
2. **Find the guide** by listing files with that prefix — the rest of the filename is the guide id (e.g. `ui-components-dialog.md`, `css-style-parent-with-has.md`, `performance-conditional-async-dependencies.md`). Match by user-visible capability, not framework name; translate intent to the implied UI primitive ("confirm first" → dialog; "pick a date" → date picker).
3. **Read the guide** — each file has the rule list, code, fallback and compatibility data. Each area also has a summary guide named after it (`css.md`, `html.md`, `forms.md`, `accessibility.md`, `performance.md`, …); read that first when unsure which specific guide applies.
4. **Apply and verify**: cross-check the implementation against the guide; apply the modern pattern and its required fallback; do not force unrequested features.

## Core principles (hold for every guide)

- **Baseline first**: features marked Baseline Widely available need no fallback. For non-widely-available features follow the fallback given in the guide, or the user's stated browser policy (e.g. "Baseline 2025", "Safari 17.4+", "no polyfills").
- **Progressive enhancement**: ship working HTML and enhance with CSS/JS; never hide content behind JS that may not run.
- **Semantic HTML before ARIA**: `<button>` for actions, `<a href>` for navigation, `<label for>` for inputs; ARIA only to fill gaps.
- **Vanilla APIs, framework-adapted**: guides use plain HTML/CSS/JS; adapt to React/Vue/Angular without dropping the modern feature — spread/cast newly shipped attributes (`popover`, `interestfor`, `commandfor`, `switch`), guard `window`/`HTMLElement` in SSR, generate per-instance IDs and `anchor-name`s with `useId()`.
- **`@starting-style` and `:root` stay top-level/unscoped** so entry transitions work.
- **SSR & bundlers**: load polyfills with dynamic `import()` in client effects (or set Vite `build.target: 'esnext'` for top-level `await`); never copy files from `node_modules`.
- **No invented guides**: if no bundled guide matches after listing the area, proceed with the general rules in this skill; do not cite a guide you did not read.

## Recipes by need (filename under `references/modern-web-platform/`)

| need | guide |
|---|---|
| style a parent from a child's state (`:has()`) | `css-style-parent-with-has.md`, `css-child-state-based-styling.md` |
| container-query / size-aware component | `css-size-aware-styling.md`, `css-responsive-design.md` |
| fluid type / OS text scale | `css-fluid-scaling.md`, `accessibility-respect-os-text-scale.md` |
| animate to intrinsic size (accordion, `<details>`) | `css-animate-to-intrinsic-sizes.md`, `css-calculate-with-intrinsic-sizes.md` |
| light-dismiss dialog / popover | `ui-behaviors-light-dismiss-a-dialog.md`, `ui-behaviors-declarative-dialog-popover-control.md`, `ui-components-dialog.md` |
| dialog traps page scroll | `ui-behaviors-prevent-page-scroll-under-modal-dialog.md` |
| scroll-driven effects, parallax, scrollytelling | `ui-behaviors-motion.md`, `ui-behaviors-parallax-scroll-effects.md`, `ui-behaviors-scrollytelling.md`, `ui-behaviors-scroll-entry-exit-effects.md`, `ui-behaviors-scroll-completion-effects.md` |
| view transitions (same-document, cross-document, directional) | `ui-behaviors-same-document-transitions.md`, `ui-behaviors-cross-document-transitions.md`, `ui-behaviors-directional-navigation-transitions.md`, `ui-behaviors-group-element-transitions.md` |
| entry/exit animation, physics easing | `ui-behaviors-animate-element-entry-exit.md`, `ui-behaviors-physics-based-easing.md` |
| form validation feedback | `forms-validate-input-after-interaction.md`, `forms-required-field-feedback.md` |
| autofill (address, payment, sign-in/up) | `forms-autofill-address-form.md`, `forms-autofill-payment-form.md`, `forms-autofill-sign-in-form.md` |
| custom select / slider / switch | `forms-custom-select-picker-layouts.md`, `forms-slider.md`, `forms-switch.md` |
| responsive / sortable table | `ui-atoms-responsive-table.md`, `ui-behaviors-sortable-table.md` |
| carousel, tabs, accordion, menu, navbar | `ui-components-carousel.md`, `ui-components-tabs.md`, `ui-components-accordion.md`, `ui-components-menu.md`, `ui-components-navbar.md` |
| sticky headers, scroll progress, scroll affordance | `ui-atoms-state-aware-sticky-headers.md`, `ui-atoms-scroll-progress-indicator.md`, `ui-atoms-scrollability-affordance-hints.md` |
| performance (defer work, async deps, image priority) | `performance-conditional-async-dependencies.md`, `performance-defer-rendering-heavy-content.md`, `performance-optimize-image-priority.md`, `performance-break-up-long-tasks.md` |
| accessible announcements, generated content | `accessibility-accessible-error-announcement.md`, `accessibility-accessible-generated-content.md` |
| built-in AI (prompt API, translator, summarizer, detector) | `built-in-ai-prompt-api.md`, `built-in-ai-translator.md`, `built-in-ai-summarizer.md`, `built-in-ai-language-detection.md` |
| security / privacy / PWA / WASM / WebMCP | `security-*.md`, `privacy-*.md`, `pwa-*.md`, `wasm-*.md`, `webmcp-*.md` |

## Compliance notes

- When a bundled guide shaped the code, name the guide id you applied in one line at the end of the response.
- Do not run external scanners; the bundled guides are the authority here.
- All guides live in this skill: `references/modern-web-platform/` (210 files, offline).
