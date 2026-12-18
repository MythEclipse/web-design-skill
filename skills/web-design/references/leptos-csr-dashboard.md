---
name: leptos-csr-dashboard
description: Use when building Leptos CSR dashboards. Covers Leptos 0.6 CSR + Trunk + Tailwind project structure, build/check, card grids, CSS variables, API fetch, page/endpoint checklists, card and icon components, closure ownership, and pitfalls.
---
# Leptos CSR Dashboard

Techniques for Leptos 0.6 CSR (Client-Side Rendering) frontends using Trunk + Tailwind CSS, in the style of the airouter project dashboard.

## Routing table

| Ask / when | Load |
|---|---|
| Triggers, project structure, build/check, card grid pattern, CSS variable conventions | `references/leptos-csr-dashboard/project-setup-and-styling.md` |
| API fetch pattern, full-stack page addition checklist (frontend + backend), backend test endpoint | `references/leptos-csr-dashboard/api-and-page-addition.md` |
| Expandable card, model test button, provider logo icon, section grouping | `references/leptos-csr-dashboard/cards-and-components.md` |
| Pitfalls, related skills, callback ownership (`Box<dyn Fn>` vs `Rc<dyn Fn>`), nested closure ownership | `references/leptos-csr-dashboard/pitfalls-and-closures.md` |

## Non-negotiables

- Both branches of an `if/else` inside `view! { ... }` must return the same type — use `view! { ... }.into_view()` on each branch.
- `ev.stop_propagation()` on every nested button inside a clickable card.
- In Leptos 0.6, clone the value before a `move` closure if it is used in more than one closure.
- Leptos 0.6 Router allows ONE `<Routes>` only — nest via a layout component with `<Outlet/>`.
- Ensure `~/.cargo/bin` is first in PATH when running `cargo check --target wasm32-unknown-unknown`.
