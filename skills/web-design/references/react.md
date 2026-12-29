---
name: react
description: "React patterns, SWR/WS realtime, perf, testing, RN, Astro."
---

# React Engineering Hub

Unified React toolkit: component/state architecture, SWR & SSR seeding, WebSocket/realtime consistency, UI resilience & debugging, performance optimization, testing, React Native patterns, and React → Astro islands migration.

## Routing table

| topic | use when | load |
|---|---|---|
| component-and-state-patterns | Component composition, hooks, state management, forms, rendering | [component-and-state-patterns.md](references/react/component-and-state-patterns.md) |
| swr-and-ssr-seeding | SWR data fetching, TanStack Query → SWR migration, SSR seeding & staleness | [swr-and-ssr-seeding.md](references/react/swr-and-ssr-seeding.md) |
| realtime-and-ws-patterns | WebSocket ordering/partial-payload races, server-authoritative state, retries, chat feeds | [realtime-and-ws-patterns.md](references/react/realtime-and-ws-patterns.md) |
| ui-resilience-and-debugging | Client crash repro, Recharts crash guards, lazy images & lightbox a11y | [ui-resilience-and-debugging.md](references/react/ui-resilience-and-debugging.md) |
| react-performance | Profiling, re-renders, bundle splitting, memoization | [react-performance.md](references/react/react-performance.md) |
| react-testing | Component tests, Testing Library, mocking, assertions | [react-testing.md](references/react/react-testing.md) |
| react-native-patterns | React Native apps, lists, navigation, platform differences | [react-native-patterns.md](references/react/react-native-patterns.md) |
| migrate-react-to-astro | Migrating a React SPA to Astro islands (`client:only="react"`) | [migrate-react-to-astro.md](references/react/migrate-react-to-astro.md) |

## Related References

- `references/accessibility/react-nextjs-patterns.md` — React/Next.js accessibility patterns
- `references/light-dark-theming.md` — runtime light/dark theming in React & Tailwind v4
- `references/nextjs.md` — Next.js App Router scaffold, CI, Turbopack, SSR live state

## Bundled React Best Practices

| topic | load |
|---|---|
| 70 React/Next.js performance rules (waterfalls, bundle, RSC, re-renders) | `references/react/performance-rules/SKILL.md` |
| Component composition patterns (compound components, state lifting, React 19) | `references/react/composition-patterns/SKILL.md` |
| React View Transitions pattern table | `references/react/view-transitions/SKILL.md` |
