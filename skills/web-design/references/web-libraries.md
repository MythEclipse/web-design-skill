---
name: web-libraries
description: "Which web library to reach for, and when to reach for none."
---

# Web libraries: what to reach for, and when not to

A curated map of web libraries worth knowing, verified 2026-12-18 against npm (latest version, license, last publish), Bundlephobia (min+gzip size of the whole package) and GitHub (stars). Sizes are whole-package min+gzip — a single icon or one utility is far smaller when tree-shaken; `@fontsource-variable/*` sizes only count CSS.

**First rule: the default is no library.** The 8B corpus (106 sites, `references/examples/`) ships zero JS libraries: CSS scroll-driven animations, `:has()`, container queries, OKLCH, `view-transition` and small inline scripts. Reach for a library when the job genuinely needs JS state (carousel, drag-drop, virtualised table, charts, WebGL). When you add one, pick from this table instead of the first search result.

## Quick picks by job

| Job | First choice | Alternative | Notes |
|---|---|---|---|
| Scroll animation | native CSS (`animation-timeline`) | GSAP + ScrollTrigger (26.8 KB), Motion (70 KB), anime.js 5.1.0 (44.6 KB) | CSS is now Baseline (Chrome 138+, Safari 26.2+, Firefox 159+) |
| Smooth scroll | none (native) | Lenis (6.2 KB) | Lenis for mouse wheel only; never block touch/keys |
| Page transitions | View Transitions API | Swup (4.10.0) for MPA | React: `<ViewTransition>` via `vercel-react-view-transitions` |
| Component primitives (React) | Radix Primitives (dialog 16 KB) or Base UI 1.0.0-rc.0 (121 KB) | React Aria, Ark UI, Ariakit, Headless UI | Base UI is the successor to Radix (MUI-backed) |
| Styled React UI | shadcn/ui (copy-in, Radix/Base UI) | Mantine (200 KB), Chakra, MUI, AntD, HeroUI, daisyUI (CSS only) | shadcn is code you own, not a dependency |
| Vue UI | PrimeVue, Vuetify, Element Plus, Quasar | shadcn-vue / reka-ui | |
| Icons | Lucide (ISC) | Tabler (MIT), Phosphor, Heroicons, Remix, Iconoir, Iconify (any set) | Import per icon; never ship the whole set |
| Charts | Chart.js (72 KB) | ECharts, Recharts, visx, Nivo, uPlot (21 KB), ApexCharts | D3 for custom data-driven layout, not chart boxes |
| Carousel | Embla (6.8 KB) | Swiper (20 KB), Splide | |
| Toast | Sonner (9.2 KB) | react-hot-toast (4.7 KB), react-toastify | |
| Drawer / command palette | vaul (18 KB), cmdk (16 KB) | Radix Dialog | |
| Drag & drop | dnd-kit (React) or SortableJS | Pragmatic drag and drop (Atlassian), react-dnd, dragula | |
| Headless table | TanStack Table (31 KB) | TanStack Virtual (12.7 KB), AG Grid | |
| 3D | Three.js (181 KB) | React Three Fiber + drei, Babylon.js, PlayCanvas, OGL | |
| 2D canvas / game | PixiJS, Phaser, Konva, Fabric.js | p5.js, matter-js, Two.js, Paper.js | |
| Lottie / Rive | dotLottie web (31.7 KB), lottie-web (75 KB) | Rive (94 KB), CSS/SVG for simple loops | |
| Text split | SplitType (4.2 KB), Splitting (1.8 KB) | CSS + inline spans | |
| Number / text transition | NumberFlow (0.6.2), Torph (0.2.0) | countUp.js (2.2 KB) | |
| Shaders / creative | Paper Shaders (64 KB), OGL, curtains.js | hydra-synth, p5.js, Three.js | |
| Animation engine | GSAP 3.15 (now 100% free, all plugins) | Motion 15, anime.js 5.1.0, react-spring, AutoAnimate (4 KB) | |
| State / data | Zustand (0.5 KB), TanStack Query (13.2 KB), SWR (5.6 KB) | Redux Toolkit, Jotai | |
| CSS tokens | Open Props (21.6 KB), Radix Colors | native `@property`, `oklch()` | |

## Motion and animation

| library | version | license | size (gzip) | what it is | use when |
|---|---|---|---|---|---|
| [GSAP](https://gsap.com) | 3.15.1 | free (Webflow "no charge" license, all plugins free since 3.13) | 26.8 KB core; ScrollTrigger/SplitText/Flip/plugins extra | industry-standard timeline engine + ScrollTrigger, SplitText, Flip, MorphSVG, DrawSVG | complex timelines, pinning, SVG morphs, ScrollTrigger effects beyond CSS |
| [Motion](https://motion.dev) (ex Framer Motion) | 15.0.3 | MIT | 70.1 KB | JS + React animation, springs, layout animations, `animate()` | React UI motion, layout/gesture animation, springs |
| [anime.js](https://animejs.com) | 5.1.0 (v4 was the 2025 rewrite) | MIT | 44.6 KB | tiny timeline engine, stagger, text split, draggable, SVG | lightweight JS timelines without React |
| [Lenis](https://lenis.darkroom.engineering) | 1.3.31 | MIT | 6.2 KB | smooth wheel scroll | landing pages wanting inertial scroll (mouse only) |
| [Locomotive Scroll](https://locomotivemtl.github.io/locomotive-scroll) | 5.1.2 | MIT | — | scroll detection + parallax + smooth scroll | legacy projects; prefer Lenis + CSS today |
| [AOS](https://michalsnik.github.io/aos) | 2.3.4 (2022) | MIT | — | animate-on-scroll via `data-aos` | not recommended: CSS scroll-driven does it natively |
| [ScrollReveal](https://scrollrevealjs.org) | 4.0.9 | MIT | 5.4 KB | reveal-on-scroll | same — native CSS is better |
| [Rellax](https://github.com/ixelor/rellax) | 1.12.1 | MIT | 2.4 KB | parallax | CSS `view-timeline` handles it |
| [Swup](https://swup.js.org) | 4.10.0 | MIT | — | MPA page transitions | multi-page sites that want SPA-like transitions |
| [Barba.js](https://barba.js.org) | 2.x | MIT | — | MPA page transitions (older) | legacy only; View Transitions API is native now |
| [@vueuse/motion](https://motion.vueuse.org) | 3.0.3 | MIT | 13.7 KB | Vue declarative motion | Vue 3 |
| [svelte-motion](https://motion.svelte.page) | 15.0.4 | MIT | — | Motion API for Svelte 5 | Svelte 5 |
| [react-spring](https://react-spring.dev) | 10.0.4 | MIT | — | spring physics for React | spring-based React motion |
| [AutoAnimate](https://auto-animate.formkit.com) | 0.11.0 | MIT | 4.0 KB | one-line list enter/exit/move animation | lists, toasts, accordions — framework agnostic |
| [SplitType](https://github.com/split-type/split-type) | 0.3.4 | ISC | 4.2 KB | split text into chars/words/lines | text reveal choreography |
| [Splitting](https://splitting.js.org) | 1.1.0 | MIT | 1.8 KB | CSS-variable text splitting | light text splitting |
| [Theatre.js](https://www.theatrejs.com) | 0.7.2 | Apache-2.0 | 30.7 KB | keyframe animation IDE for JS | sequenced 3D/UI choreography |
| [Remotion](https://www.remotion.dev) | 4.x | Remotion license (free for individuals/small teams) | 95.3 KB | React → video | programmatic video, not web pages |

## Scroll effects without JS (native, 2026)

- **CSS scroll-driven animations** — `animation-timeline: view()/scroll()`, `view-timeline`, `animation-range`, `timeline-scope`; Baseline since Firefox 159 (Dec 2026) alongside Chrome 138+ and Safari 26.2+. Recipes: `motion-patterns.md`.
- **View Transitions API** — `document.startViewTransition()` for SPA/MPA state changes; React `<ViewTransition>` (vercel skill below).
- **`:has()`**, **container queries** (`@container`), **`@property`**, **`oklch()`/`color-mix()`**, **`text-wrap: balance/pretty`**, **`field-sizing`**, **popover API**, **anchor positioning**.
- Use these first; JS scroll libraries are a fallback for older-browser support or exotic pinning.

## UI component libraries

| library | framework | version | license | size (gzip) | notes |
|---|---|---|---|---|---|
| [shadcn/ui](https://ui.shadcn.com) | React (copy-in) | CLI 4.24.1 | MIT | 0 (you own the code) | built on Radix or Base UI + Tailwind; `npx shadcn@latest add` |
| [Radix Primitives](https://www.radix-ui.com) | React | dialog 1.3.6 | MIT | 16 KB dialog | unstyled accessible primitives; Themes 61.5 KB |
| [Base UI](https://base-ui.com) | React | 1.0.0-rc.0 (v1 stable 2026) | MIT | 121 KB | MUI-backed successor to Radix |
| [React Aria](https://react-spectrum.adobe.com/react-aria) | React | — | Apache-2.0 | — | Adobe's accessible hooks/components |
| [Ark UI](https://ark-ui.com) | React/Vue/Solid/Svelte | 5.40.3 | MIT | 292.7 KB | Zag.js state machines, multi-framework |
| [Zag.js](https://zagjs.com) | framework-agnostic | 1.49.4 | MIT | 2.5 KB core | the state machines under Ark UI |
| [Ariakit](https://ariakit.org) | React | 0.4.44 | MIT | 67.6 KB | accessible toolkit |
| [Headless UI](https://headlessui.com) | React/Vue | 2.2.10 | MIT | 61.5 KB | Tailwind Labs unstyled components |
| [Mantine](https://mantine.dev) | React | 9.9.1 | MIT | 200.4 KB | full styled kit + hooks |
| [Chakra UI](https://chakra-ui.com) | React | 3.38.0 | MIT | 323 KB | styled, themeable |
| [MUI Material](https://mui.com) | React | 9.6.0 | MIT | 160.4 KB | Material Design; Joy UI is the alternative look |
| [Ant Design](https://ant.design) | React | 6.7.4 | MIT | 450.7 KB | enterprise admin UIs |
| [HeroUI](https://www.heroui.com) (ex NextUI) | React | 3.2.9 | Apache-2.0 | 71.6 KB | Tailwind v4 based, pretty defaults |
| [daisyUI](https://daisyui.com) | CSS (Tailwind plugin) | 5.8.3 | MIT | 49 KB CSS | semantic class names on Tailwind v4 |
| [PrimeVue](https://primevue.org) | Vue | 5.0.6 | SEE LICENSE (free core) | 418.7 KB | 90+ components |
| [Vuetify](https://vuetifyjs.com) | Vue | 4.4.1 | MIT | 29.9 KB | Material for Vue |
| [Element Plus](https://element-plus.org) | Vue | 2.14.10 | MIT | 293.1 KB | Chinese enterprise standard |
| [Quasar](https://quasar.dev) | Vue | 2.36.0 | MIT | 179.2 KB | full app framework |
| [PrimeNG](https://primeng.org) | Angular | 22.1.6 | SEE LICENSE (free core) | — | Angular component suite |
| [Angular Material](https://material.angular.dev) | Angular | — | MIT | — | official Material for Angular |
| [Shoelace](https://shoelace.style) | Web Components | 2.20.1 | MIT | — | framework-agnostic design system |
| [Ionic](https://ionicframework.com) | Web Components / mobile | — | MIT | — | hybrid mobile UI |
| [Tremor](https://www.tremor.so) | React | 3.18.7 | Apache-2.0 | 217.3 KB | dashboard blocks and charts |
| [React Bits](https://reactbits.dev) | React (copy-in) | — | MIT-ish (check) | — | animated text/background/component snippets |
| [Magic UI](https://magicui.design) | React (copy-in) | — | MIT | — | animated landing components on shadcn |
| [Motion Primitives](https://www.motion-primitives.com) | React (copy-in) | — | MIT | — | Motion-based shadcn blocks |
| [Cult UI](https://www.cult-ui.com) | React (copy-in) | — | MIT | — | shadcn-style components with motion |
| [Animata](https://animata.design) | React (copy-in) | — | MIT | — | animated components and effects |
| [Uiverse](https://uiverse.io) | CSS/HTML | — | MIT (per element) | — | community CSS buttons, loaders, cards |
| [Paper Shaders](https://paper.design/shaders) | vanilla + React | 0.0.84 | Apache-2.0 | 64.3 KB | ready-made shader backgrounds (mesh gradient, dots, grain) |

## CSS frameworks and styling

| library | version | license | size | notes |
|---|---|---|---|---|
| [Tailwind CSS](https://tailwindcss.com) | 4.3.5 | MIT | 71 KB (runtime, not shipped) | v4: Rust Oxide engine, CSS-first config, `@theme` |
| [UnoCSS](https://unocss.dev) | 66.14.0 | MIT | 173.9 KB (build) | instant atomic engine, presets |
| [Pico CSS](https://picocss.com) | 2.1.1 | MIT | 15.2 KB | classless semantic HTML |
| [Open Props](https://open-props.style) | 1.7.23 | MIT | 21.6 KB | CSS custom-property design tokens |
| [modern-normalize](https://github.com/sindresorhus/modern-normalize) | 3.0.1 | MIT | 0.6 KB | the reset to use |
| [tw-animate-css](https://github.com/Wombosvideo/tw-animate-css) | 1.5.0 | MIT | 2.2 KB | Tailwind v4 replacement for tailwindcss-animate |
| [@tailwindcss/typography](https://github.com/tailwindlabs/tailwindcss-typography) | 0.5.20 | MIT | 17.7 KB | `.prose` |
| [@tailwindcss/forms](https://github.com/tailwindlabs/tailwindcss-forms) | 0.5.11 | MIT | 2.9 KB | form resets |
| [Panda CSS](https://panda-css.com) | — | MIT | — | build-time CSS-in-JS |
| [vanilla-extract](https://vanilla-extract.style) | — | MIT | — | typed CSS modules |
| [StyleX](https://stylexjs.com) | — | MIT | — | Meta's atomic CSS-in-JS |

## Icons

| library | version | license | notes |
|---|---|---|---|
| [Lucide](https://lucide.dev) | 1.94.0 | ISC | 1500+ consistent stroke icons; `lucide-react` 1.94.0; Lucide Lab for extras |
| [Tabler Icons](https://tabler.io/icons) | 3.59.0 | MIT | 5000+ stroke icons, very even grid |
| [Phosphor](https://phosphoricons.com) | 2.1.10 | MIT | 6 weights, friendly |
| [Heroicons](https://heroicons.com) | 2.2.0 | MIT | Tailwind Labs, 24/20/16px |
| [Feather](https://feathericons.com) | 4.29 | MIT | minimal stroke; superseded by Lucide |
| [Remix Icon](https://remixicon.com) | 4.9.0 | Apache-2.0 | neutral system icons |
| [Iconoir](https://iconoir.com) | 7.12.2 | MIT | 1300+ icons |
| [IconPark](https://iconpark.oceanengine.com) | — | Apache-2.0 | ByteDance, many themes |
| [Font Awesome Free](https://fontawesome.com) | 7.3.1 | CC-BY-4.0 / MIT / OFL | brand + solid sets; heavier |
| [Simple Icons](https://simpleicons.org) | 16.41.0 | CC0-1.0 | 3000+ brand logos only |
| [Bootstrap Icons](https://icons.getbootstrap.com) | 1.13.2 | MIT | 2000+ icons |
| [Boxicons](https://boxicons.com) | 2.1.4 | CC-BY-4.0 | 1500+ icons |
| [Radix Icons](https://www.radix-ui.com/icons) | 1.3.2 | MIT | 15×15 crisp set |
| [Iconify](https://iconify.design) | 6.0.5 | MIT | one API for 200k+ icons across sets |
| [Iconify JSON sets](https://icon-sets.iconify.design) | — | per set | offline data for Tailwind (`@iconify/tailwind4`) or React (`@iconify/react`) |

## Fonts and typography

- **[Fontsource](https://fontsource.org)** (MIT, 6342★) — npm-installable, self-hosted Google Fonts as `@fontsource/<font>` / `@fontsource-variable/<font>` (OFL-1.1). Use it to avoid a runtime request to Google.
- **[Google Fonts](https://fonts.google.com)** — most OFL families; load with `display=swap` and preconnect, or self-host via Fontsource.
- **[Fontshare](https://www.fontshare.com)** (Indian Type Foundry, free for commercial use) — Satoshi, Clash Display, General Sans, Switzer, Cabinet Grotesk, Author, Zodiak.
- **Faces used in the 8B corpus** (see `patterns.md`): Host Grotesk (26), TikTok Sans (15), Gabarito (13), Geist (12), Google Sans (11), Instrument Sans (9), Bricolage Grotesque (8), Playpen Sans (8), Source Serif 4 (7), Schibsted Grotesk (7), Onest (7), Pliant (7), Asta Sans (6), Rethink Sans (6), Playwrite US Trad (5), Reddit Sans (4), Kalnia (4), Radio Canada Big (4), Stack Sans Headline/Text (4), Funnel Display (4), Mozilla Headline (4), Roboto Serif (3), Golos Text, Brygada 1918, Savate, Besley, Hedvig Letters Serif, Montagu Slab, Platypi, National Park.
- **Vercel Geist** (`vercel/geist-font`, OFL-1.1) — Geist Sans / Mono / Pixel / Serif; npm `geist`.
- **Instrument Sans / Instrument Serif** (OFL-1.1) — condensed display serif, very current.
- **Iosevka** (OFL-1.1), **JetBrains Mono** (OFL-1.1), **Roboto Flex** (OFL-1.1) — monospace and variable workhorses.
- Type tools: [fontjoy.com](https://fontjoy.com) pairing, [typescale.com](https://typescale.com) modular scales, `clamp()` fluid type, `text-wrap: balance/pretty`, `font-variant-numeric: tabular-nums`.

## Colour

- **[Radix Colors](https://www.radix-ui.com/colors)** (MIT, `@radix-ui/colors` 3.0.0) — 12-step accessible scales per hue, light/dark pairs, alpha variants. Use steps 1-2 ground, 3-5 surface, 6-8 border, 9-10 solid, 11-12 text.
- **[OKLCH](https://oklch.com)** — native CSS `oklch(L C H)`; Baseline widely available (~95%+); generate ramps with consistent lightness.
- **[chroma-js](https://gka.github.io/chroma.js/)** (16.3 KB) — colour math in JS.
- **[culori](https://culori.github.io)** (21.7 KB) — colour conversions, OKLCH/OKLab, contrast.
- Tools: [realtimecolors.com](https://realtimecolors.com), [coolors.co](https://coolors.co), [webaim contrast checker](https://webaim.org/resources/contrastchecker/), `color-mix(in oklch, ...)`.

## Charts and data visualization

| library | version | license | size (gzip) | use when |
|---|---|---|---|---|
| [Chart.js](https://www.chartjs.org) | 4.6.3 | MIT | 71.9 KB | quick canvas charts |
| [Apache ECharts](https://echarts.apache.org) | 6.1.0 | Apache-2.0 | 359.3 KB | rich dashboards, maps, big series |
| [D3](https://d3js.org) | 7.9.2 | ISC | 91 KB | custom data-driven SVG/layout, scales, geo |
| [Recharts](https://recharts.org) | 3.11.3 | MIT | 173.4 KB | React SVG charts |
| [visx](https://airbnb.io/visx) | 4.0.0 | MIT | 160.4 KB | low-level React viz primitives |
| [Nivo](https://nivo.rocks) | 0.99.0 | MIT | 60.7 KB | polished React charts |
| [Highcharts](https://www.highcharts.com) | 13.1.1 | commercial (free non-commercial) | 99.5 KB | licensed product charts |
| [Plotly.js](https://plotly.com/javascript/) | 4.3.1 | MIT | 10 KB core | scientific charts |
| [uPlot](https://github.com/leeoniya/uPlot) | 1.6.32 | MIT | 21.3 KB | very fast time series |
| [lightweight-charts](https://tradingview.github.io/lightweight-charts/) | 5.4.0 | Apache-2.0 | 60.9 KB | financial candlesticks |
| [ApexCharts](https://apexcharts.com) | 8.10.1 | SEE LICENSE (free core) | 279.5 KB | feature-rich SVG charts |
| [Unovis](https://unovis.dev) | 1.8.1 | Apache-2.0 | 3.6 KB (per component) | React/Angular/Svelte/Vue |
| [Observable Plot](https://observablehq.com/plot) | 0.6.19 | ISC | 123.9 KB | exploratory charts from data |
| [Tremor](https://www.tremor.so) | 3.18.7 | Apache-2.0 | 217.3 KB | dashboard cards |

## Drag and drop, carousels, overlays, tables, editors

| job | library | version | license | size (gzip) |
|---|---|---|---|---|
| DnD (React) | [dnd-kit](https://dndkit.com) | core 6.3.1 / sortable 10.0.0 | MIT | 13.9 + 3.6 KB |
| DnD (any) | [SortableJS](https://sortablejs.github.io/Sortable/) | 1.15.7 | MIT | 17.9 KB |
| DnD (Atlassian) | [Pragmatic drag and drop](https://atlassian.design/components/pragmatic-drag-and-drop/) | 4.0.1 | Apache-2.0 | 0.2 KB core |
| DnD (React, legacy) | [react-dnd](https://react-dnd.github.io/react-dnd/) | 16.0.1 | MIT | 8.7 KB |
| DnD (legacy) | [dragula](https://bevacqua.github.io/dragula/) | 3.7.3 | MIT | 3.3 KB |
| Carousel | [Embla](https://www.embla-carousel.com) | 8.6.0 | MIT | 6.8 KB |
| Carousel | [Swiper](https://swiperjs.com) | 14.5.0 | MIT | 20.1 KB |
| Carousel | [Splide](https://splidejs.com) | 4.1.4 | MIT | 15.4 KB |
| Toast | [Sonner](https://sonner.emilkowal.ski) | 2.0.8 | MIT | 9.2 KB |
| Toast | [react-hot-toast](https://react-hot-toast.com) | 2.6.1 | MIT | 4.7 KB |
| Toast | [react-toastify](https://fkhadra.github.io/react-toastify/) | 11.2.0 | MIT | 9.6 KB |
| Drawer | [vaul](https://vaul.emilkowal.ski) | 1.1.2 | MIT | 18.1 KB |
| Command palette | [cmdk](https://cmdk.paco.me) | 1.1.1 | MIT | 16.3 KB |
| Positioning | [Floating UI](https://floating-ui.com) | 0.27.20 | MIT | 30.1 KB |
| Tooltips | [Tippy.js](https://atomiks.github.io/tippyjs/) | 6.3.7 | MIT | 14.1 KB |
| Table | [TanStack Table](https://tanstack.com/table) | 9.3.1 | MIT | 30.9 KB |
| Virtual list | [TanStack Virtual](https://tanstack.com/virtual) | 3.15.3 | MIT | 12.7 KB |
| Data grid | [AG Grid](https://www.ag-grid.com) | 37.0.0 | MIT (community) | 228.6 KB |
| Rich text | [TipTap](https://tiptap.dev) | 3.35.2 | MIT | 8.8 KB |
| Rich text | [Lexical](https://lexical.dev) | — | MIT | — |
| Rich text | [Slate](https://www.slatejs.org) | — | MIT | — |
| Rich text | [Quill](https://quilljs.com) | — | BSD-3-Clause | — |

## 3D, canvas, creative coding, physics

| library | version | license | size (gzip) | use when |
|---|---|---|---|---|
| [Three.js](https://threejs.org) | 0.187.0 | MIT | 181.3 KB | any WebGL 3D scene |
| [React Three Fiber](https://r3f.docs.pmnd.rs) | 9.8.2 | MIT | 56.3 KB | Three.js in React |
| [drei](https://drei.docs.pmnd.rs) | 10.7.9 | MIT | 509.3 KB | R3F helpers (import individually) |
| [rapier](https://rapier.rs) (R3F) | 2.2.0 | Apache-2.0 | 824 KB | Rust physics in R3F |
| [Babylon.js](https://www.babylonjs.com) | 9.40.0 | Apache-2.0 | — | full 3D engine, WebGPU |
| [PlayCanvas](https://playcanvas.com) | 2.25.0 | MIT | — | WebGPU/WebGL engine |
| [OGL](https://github.com/oframe/ogl) | 1.0.11 | Unlicense | — | minimal WebGL |
| [curtains.js](https://www.curtainsjs.com) | 8.1.6 | MIT | — | WebGL planes over DOM images |
| [Vanta.js](https://www.vantajs.com) | — | MIT | — | drop-in 3D backgrounds |
| [tsParticles](https://particles.js.org) | 4.6.0 | MIT | — | particle fields |
| [PixiJS](https://pixijs.com) | 8.23.0 | MIT | 275.8 KB | 2D WebGL renderer, games/rich canvas |
| [Phaser](https://phaser.io) | 4.3.0 | MIT | — | 2D HTML5 game framework |
| [Konva](https://konvajs.org) | 10.14.0 | MIT | 55.8 KB | interactive 2D canvas, editors |
| [Fabric.js](https://fabricjs.com) | 7.4.0 | MIT | 89.7 KB | canvas object model / SVG parsing |
| [p5.js](https://p5js.org) | 2.4.0 | LGPL-2.1 | 325.9 KB | creative coding sketches |
| [matter-js](https://brm.io/matter-js/) | 0.20.0 | MIT | 25.3 KB | 2D rigid-body physics |
| [cannon-es](https://pmndrs.github.io/cannon-es) | — | MIT | — | 3D physics |
| [Rough.js](https://roughjs.com) | 4.6.6 | MIT | 8.6 KB | hand-drawn canvas/SVG shapes |
| [Zdog](https://zzz.dog) | 1.1.3 | MIT | 7.0 KB | pseudo-3D flat illustrations |
| [Two.js](https://two.js.org) | 0.8.26 | MIT | 51.5 KB | renderer-agnostic 2D drawing |
| [Paper.js](http://paperjs.org) | 0.17.0 | MIT | 119.1 KB | vector path geometry on canvas |
| [Hydra](https://hydra.ojack.xyz) | 1.4.0 | MIT | 54.7 KB | live video-synth visuals |
| [SVG.js](https://svgdotjs.github.io) | 3.2.11 | MIT | 29.3 KB | SVG manipulation + animation |
| [Vivus](https://vivus.js.org) | 0.4.6 | MIT | 4.2 KB | SVG line-drawing animation |
| [Lottie web](https://airbnb.io/lottie/) | 5.13.0 | MIT | 75.0 KB | After Effects JSON animations |
| [dotLottie web](https://lottiefiles.github.io/dotlottie-web/) | 0.84.0 | MIT | 31.7 KB | modern Lottie player |
| [Rive](https://rive.app) | @rive-app/react-canvas 4.45.0 | MIT | 94.2 KB | interactive state-machine animations |
| [Paper Shaders](https://paper.design/shaders) | 0.0.84 | Apache-2.0 | 64.3 KB | shader backgrounds, no GLSL needed |
| [Theatre.js](https://www.theatrejs.com) | 0.7.2 | Apache-2.0 | 30.7 KB | animation sequencing editor |

## State, data, routing, forms, testing

| job | library | version | license | size (gzip) |
|---|---|---|---|---|
| Client state | [Zustand](https://zustand.docs.pmnd.rs) | 5.1.0 | MIT | 0.5 KB |
| Store | [Redux Toolkit](https://redux-toolkit.js.org) | 2.16.0 | MIT | 14.8 KB |
| Atoms | [Jotai](https://jotai.org) | 3.1.0 | MIT | 3.4 KB |
| Server state | [TanStack Query](https://tanstack.com/query) | 5.108.8 | MIT | 13.2 KB |
| Server state | [SWR](https://swr.vercel.app) | 2.5.1 | MIT | 5.6 KB |
| Router | [TanStack Router](https://tanstack.com/router) | 1.171.0 | MIT | 30.3 KB |
| Forms | [React Hook Form](https://react-hook-form.com) | — | MIT | — |
| Validation | [Zod](https://zod.dev) | — | MIT | — |
| Vue utilities | [VueUse](https://vueuse.org) | 15.1.0 | MIT | 47.2 KB |
| Lightweight reactivity | [Alpine.js](https://alpinejs.dev) | 3.17.6 | MIT | 18.6 KB |
| HTML over the wire | [htmx](https://htmx.org) | 2.0.11 | 0BSD | 17.7 KB |
| Hotwire | [Turbo](https://turbo.hotwired.dev) / [Stimulus](https://stimulus.hotwired.dev) | 8.0.23 / 3.2.2 | MIT | — |
| Web components | [Lit](https://lit.dev) | 3.3.3 | BSD-3-Clause | 5.9 KB |
| E2E tests | [Playwright](https://playwright.dev) | — | Apache-2.0 | dev only |
| Unit tests | [Vitest](https://vitest.dev) | — | MIT | dev only |
| A11y | [axe-core](https://github.com/dequelabs/axe-core) / [Pa11y](https://pa11y.org) | — | MPL-2.0 / LGPL-3.0 | dev only |
| Perf | [Lighthouse CI](https://github.com/GoogleChrome/lighthouse-ci) | — | Apache-2.0 | dev only |

## Awesome lists (for going deeper)

- [troxler/awesome-css-frameworks](https://github.com/troxler/awesome-css-frameworks) (9.6k★) — every CSS framework by category
- [sergey-pimenov/awesome-web-animation](https://github.com/sergey-pimenov/awesome-web-animation) (1.6k★) — web animation libraries, tools, articles
- [brillout/awesome-react-components](https://github.com/brillout/awesome-react-components) (49k★) — React component libraries
- [alexpate/awesome-design-systems](https://github.com/alexpate/awesome-design-systems) (26.5k★) — open design systems
- [raphamorim/awesome-canvas](https://github.com/raphamorim/awesome-canvas) (1.9k★) — canvas libraries and demos
- [web-padawan/awesome-web-components](https://github.com/web-padawan/awesome-web-components) (3.6k★)
- [willianjusten/awesome-svg](https://github.com/willianjusten/awesome-svg) (4.7k★)
- [Jolg42/awesome-typography](https://github.com/Jolg42/awesome-typography) (1.6k★)
- [brabadu/awesome-fonts](https://github.com/brabadu/awesome-fonts) (2.1k★)
- [vkarampinis/awesome-icons](https://github.com/vkarampinis/awesome-icons) (1.6k★)
- [davidsonfellipe/awesome-wpo](https://github.com/davidsonfellipe/awesome-wpo) (9.2k★) — web performance optimization
- [8b.com/templates](https://8b.com/templates/) — 106 source-readable animated one-pagers (the design corpus)

## Rules for choosing

1. **Native first.** Scroll-driven CSS, View Transitions, `:has()`, container queries, OKLCH, `<dialog>`, popover — all Baseline in 2026. A library must earn its KB.
2. **One library per job.** Don't pair GSAP with Motion with anime.js; don't pair Lenis with Locomotive.
3. **Check the license for commercial use**: GSAP is free (all plugins) since 3.13; Highcharts/PrimeVue/PrimeNG/ApexCharts have free core + paid extras; p5.js is LGPL-2.1 (fine to load, mind modifications); Remotion has a company license.
4. **Check the size** — whole-package gzip is a ceiling; import named exports, never a barrel.
5. **Check the pulse** — `pushed_at`/last publish in the tables; avoid anything untouched for years (AOS 2022, Barba, react-dnd) unless the project already uses it.
6. **Accessibility ships with the library** — unstyled primitives (Radix/Base UI/Ark/React Aria) give keyboard and ARIA for free; styled kits still need focus-visible and contrast checks.
7. **Verify by using it** — for a real project read the library's own docs (and the bundled skills in `references/` — gsap, nextjs, react, vue-patterns, tailwind-v4-theming, p5js, img2threejs, webapp-testing, playwright-skill).
