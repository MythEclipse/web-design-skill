---
name: seo-and-architecture
description: "Layered single-file architecture, SEO/metadata checklist, and curated web library picks."
---

# Architecture, SEO Metadata & Curated Libraries

Covers three foundational shipping decisions: clean CSS/JS layering, complete SEO/social metadata, and picking zero-or-right-sized libraries.

---

## 1. Layered Single-File Architecture

For static landing pages, prototypes, or single-file HTML builds, keep cascade predictable without a build step:

```html
<head>  <!-- meta, title, OG, favicon, font preconnect, JSON-LD -->
<style data-part="layers">   @layer tokens, base, atoms, layout, sections, scenes; </style>
<style data-part="tokens">   :root { --color-*; --font-*; --radius-*; --space-*; } </style>
<style data-part="base">     /* reset, fallback @font-face, :focus-visible, .sr-only */ </style>
<style data-part="system">   /* type scale, buttons, links, inputs, badges */ </style>
<style data-part="section">  /* one block per section in @layer sections */ </style>
<style data-part="motion">   /* @property, keyframes, progressive-enhancement gate */ </style>
```

- **CSS owns presentation:** scroll progress, stagger delays (`--i`), sticky pinning, transforms, filters, clip-paths, colors.
- **JS owns only what CSS cannot know:** measuring track widths into custom properties (rAF-batched, never inside synchronous scroll handlers), toggling `.is-in` via `IntersectionObserver`, splitting text, pausing off-screen loops, and handling menus/forms.
- **Single-source tokens:** restyling should mean editing `:root`, not hunting through sections.
- **Font loading:** `<link rel="preconnect">` + `font-display: swap` + local fallback `@font-face` (`size-adjust`, `ascent-override`) to prevent layout shift.
- **Clean deliverables:** resolve every placeholder, remove unused CSS, and keep `LICENSE` / `CREDITS.md` (and `DESIGN.md` if authored).

---

## 2. SEO & Metadata Checklist (By Priority)

| Priority | Category | Core Rules |
|---|---|---|
| **1 (Critical)** | Correctness & duplication | Define metadata in one place per page; no duplicate `title`, `description`, `canonical`, or `robots` tags; escape dynamic strings. |
| **2 (High)** | Title & description | Every page has a unique, concise `<title>` and plain-text `<meta name="description">` matching the rendered page. |
| **3 (High)** | Canonical & indexing | `canonical` points to the preferred URL; `noindex` only for private, preview, or duplicate pages. |
| **4 (High)** | Social cards | `og:title`, `og:description`, `og:image` (absolute URL, stable aspect ratio), `og:url` matching `canonical`, `og:type`, and `twitter:card="summary_large_image"`. |
| **5 (Medium)** | Icons & manifest | Working favicon, `apple-touch-icon`, valid manifest (when used), and intentional `<meta name="theme-color">`. |
| **6 (Medium)** | Structured data (JSON-LD) | Include only when it reflects real rendered content; **never invent** ratings, reviews, prices, or org details. |
| **7 (Low–Med)** | Locale & alternates | Correct `<html lang="...">`; `og:locale` and `hreflang` only for locales that truly exist. |
| **8 (Critical)** | Tool boundaries | Keep diffs scoped to metadata; follow the repo's existing pattern (Next.js Metadata API, `<head>`, etc.). |

Verify social cards against a real staging/production URL, never `localhost`.

### Minimal Production `<head>` Skeleton
```html
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Page Name — Site Name</title>
<meta name="description" content="Plain-text summary matching what this page renders." />
<link rel="canonical" href="https://example.com/page" />
<meta name="theme-color" content="#f7f5f0" />
<meta property="og:type" content="website" />
<meta property="og:title" content="Page Name — Site Name" />
<meta property="og:description" content="Plain-text summary matching what this page renders." />
<meta property="og:url" content="https://example.com/page" />
<meta property="og:image" content="https://example.com/og-image.png" />
<meta name="twitter:card" content="summary_large_image" />
<link rel="icon" href="/favicon.svg" type="image/svg+xml" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
```

---

## 3. Curated Web Library Picks

**Match library weight to the surface mode.** Keep simple static pages and docs dependency-free with native CSS (`animation-timeline`, `:has()`, `@container`, `@property`, `oklch()`, View Transitions API). For **Persuade** and **Experience** sites needing rich, choreographed multi-scene motion, reach directly for **GSAP 3.13+ (100% free, all plugins included) + Lenis**.

| Job | First Choice | Solid Alternative |
|---|---|---|
| **Scroll & scene choreography** | **GSAP 3.13+ (`ScrollTrigger`, `SplitText`, `Flip`, `Observer`)** | Native CSS `animation-timeline` (zero-JS static HTML), Motion |
| **Smooth wheel scroll** | Native | Lenis (mouse only; never block touch/keys) |
| **Page transitions** | View Transitions API | Swup (MPA) |
| **Headless UI (React)** | Radix Primitives or Base UI | React Aria, Ark UI, Headless UI |
| **Styled UI (React)** | shadcn/ui (copy-in, you own the code) | Mantine, HeroUI, daisyUI (CSS-only) |
| **Vue UI** | shadcn-vue / reka-ui | PrimeVue, Vuetify |
| **Icons** | Lucide (ISC) | Tabler, Phosphor, Heroicons (import per icon) |
| **Charts** | Chart.js or uPlot (lightweight) | ECharts, Recharts, visx, D3 (custom geometry) |
| **Carousel** | Embla | Swiper, Splide |
| **Toast / Drawer / Command** | Sonner / vaul / cmdk | Radix Dialog |
| **Drag & drop** | dnd-kit (React) | SortableJS, Pragmatic DnD |
| **Headless table / Virtualize** | TanStack Table / TanStack Virtual | AG Grid, `content-visibility: auto` |
| **State / Server cache** | Zustand / TanStack Query | SWR, Jotai |
| **3D / WebGL** | Three.js | React Three Fiber + drei, OGL |
