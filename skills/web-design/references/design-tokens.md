---
name: design-tokens
description: "Author, extract, lint, and export DESIGN.md specs, OKLCH color/card/bg architecture, and Tailwind v4 light/dark theming."
---

# Design Tokens (`DESIGN.md`) & Runtime Light/Dark Theming

Covers two tightly connected jobs:
1. **Formal token specifications** using Google's open `DESIGN.md` format (Apache-2.0, `google-labs-code/design.md`).
2. **Runtime light/dark theming** in Tailwind CSS v4 and React without silent CSS freeze bugs.

Starter template: `../templates/design-tokens-spec/starter.md`.

---

## 1. The `DESIGN.md` Format Contract

A `DESIGN.md` combines YAML frontmatter (machine-readable normative tokens) with Markdown prose (rationale and usage rules).

```yaml
---
version: alpha
name: Heritage
description: Architectural minimalism meets journalistic gravitas.
colors:
  primary: "#1A1C1E"
  secondary: "#6C7278"
  tertiary: "#B8422E"
  neutral: "#F7F5F2"
typography:
  h1:
    fontFamily: Public Sans
    fontSize: 3rem
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: "-0.02em"
  body-md:
    fontFamily: Public Sans
    fontSize: 1rem
rounded: { sm: 4px, md: 8px, lg: 16px }
spacing: { sm: 8px, md: 16px, lg: 24px }
components:
  button-primary:
    backgroundColor: "{colors.tertiary}"
    textColor: "#FFFFFF"
    rounded: "{rounded.sm}"
    padding: 12px
  button-primary-hover:
    backgroundColor: "{colors.primary}"
---
```

### Schema rules & common pitfalls
- **Quote hex values and negative dimensions** (`"#1A1C1E"`, `"-0.02em"`) so YAML does not treat `#` as a comment or choke on leading `-`.
- **Flat sibling variants:** write `button-primary-hover` as a sibling key, never nested under `button-primary.hover`.
- **Token references use dotted paths:** `{colors.primary}` works; `{primary}` does not.
- **Canonical section order:** Overview → Colors → Typography → Layout → Elevation & Depth → Shapes → Components → Do's and Don'ts (plus optional `Motion`). Avoid duplicate headings.
- **Component property whitelist:** `backgroundColor`, `textColor`, `typography`, `rounded`, `padding`, `size`, `height`, `width`.
- **Typography sub-property names:** `fontFamily`, `fontSize`, `fontWeight`, `lineHeight`, `letterSpacing`, `fontFeature`, `fontVariation`. Typos are silently dropped by the CLI.

### CLI: Lint, Diff, Export
```bash
npx -y @google/design.md lint DESIGN.md                                  # structure, refs, WCAG AA
npx -y @google/design.md diff DESIGN.md DESIGN-v2.md                      # exit 1 on regression
npx -y @google/design.md export --format css-tailwind DESIGN.md > theme.css
npx -y @google/design.md export --format json-tailwind DESIGN.md > tailwind.theme.json
npx -y @google/design.md export --format dtcg DESIGN.md > tokens.json
```
*(On Windows, if `.md` collides with file associations, use `npx -y -p @google/design.md designmd lint DESIGN.md`.)*

---

## 2. Reconstructing Tokens from a Repo or Live URL

When documenting an existing product, modify **only `DESIGN.md`** (never product source, deps, or config) and follow the evidence pipeline: `role → value → source → scope → recurrence → confidence`.

- **Repository mode:** trace active tokens/themes → shared primitives → rendered routes. Never invent scales from isolated utility literals.
- **URL mode (requires rendered browser):** inspect computed styles and loaded stylesheets across desktop and mobile (up to 3 distinct templates for site-wide specs). Require **all 3 proofs** before promoting a value: (1) Observation (computed on rendered page), (2) Basis (measured or recurs across samples), (3) Consequence (changes a concrete implementation choice). Label the document as a reconstructed draft.

### In-Page Extraction Snippet (DevTools / Playwright)
Wait for `await document.fonts.ready` and scroll once for lazy content, then run:
```js
(() => {
  const seen = { colors: {}, fonts: {}, sizes: {}, radii: {}, shadows: {}, spacing: {} };
  const add = (map, v) => { if (v && v !== 'none' && v !== 'rgba(0, 0, 0, 0)') map[v] = (map[v] || 0) + 1; };
  for (const el of document.querySelectorAll('body *')) {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    for (const p of ['color', 'backgroundColor', 'borderTopColor']) add(seen.colors, cs[p]);
    add(seen.fonts, cs.fontFamily);
    if (el.innerText && el.innerText.trim().length > 1) add(seen.sizes, `${cs.fontSize} / ${cs.fontWeight} / ${cs.lineHeight}`);
    for (const p of ['borderTopLeftRadius', 'borderBottomRightRadius']) add(seen.radii, cs[p]);
    if (cs.boxShadow !== 'none') add(seen.shadows, cs.boxShadow);
    for (const p of ['paddingTop', 'paddingBottom', 'marginTop', 'marginBottom', 'rowGap']) add(seen.spacing, cs[p]);
  }
  const top = (map, n = 20) => Object.entries(map).sort((a, b) => b[1] - a[1]).slice(0, n).map(([value, count]) => ({ value, count }));
  const cssVariables = {};
  for (const sheet of document.styleSheets) {
    try { for (const r of sheet.cssRules) if (r.selectorText === ':root' || r.selectorText === 'html') for (const p of r.style) if (p.startsWith('--')) cssVariables[p] = r.style.getPropertyValue(p).trim(); } catch {}
  }
  return { url: location.href, colors: top(seen.colors, 24), fonts: top(seen.fonts, 8), typeScale: top(seen.sizes, 20), radii: top(seen.radii, 8), shadows: top(seen.shadows, 8), spacing: top(seen.spacing, 16), cssVariables };
})();
```
Prefer exposed `cssVariables` when present. Never summarize or return a reconstructed `DESIGN.md` before `lint` and `export` succeed.

---

## 3. Runtime Light/Dark Theming in Tailwind v4 & React

### The #1 pitfall: `@theme inline` freezes literal values
In Tailwind v4, `@theme inline { --color-canvas: oklch(0.97 0.005 250); }` **inlines the literal color** into every utility class instead of emitting `var(--color-canvas)`. Toggling `.dark` on `<html>` then has **zero effect**.

- **Use plain `@theme` (no `inline`)** for tokens that switch at runtime:
```css
@import "tailwindcss";
@custom-variant dark (&:where(.dark, .dark *));

@theme {
  --color-canvas: oklch(0.97 0.005 250);
  --color-panel: oklch(1 0 0);
  --color-ink: oklch(0.2 0.02 250);
  --color-border: oklch(0.88 0.006 250);
}

.dark {
  --color-canvas: oklch(0.11 0.015 250);
  --color-panel: oklch(0.15 0.015 250);
  --color-ink: oklch(0.93 0.01 245);
  --color-border: oklch(0.25 0.008 286);
}
```
- Only use `@theme inline` when aliasing a *separate* `:root`/`.dark` custom property (e.g., `--color-canvas: var(--canvas);`), never when holding raw color literals.

### OKLCH dual-theme accent split
A color that works as a button fill on a dark ground rarely passes contrast as text on a light ground. Split accents into three roles:

| Token | Role | Dark | Light |
|---|---|---|---|
| `--signal` | Accent as **text**, links, focus ring | `#c6f36b` | `#3d6606` |
| `--fill` | Accent as **button/selection fill** | `#c6f36b` | `#c6f36b` |
| `--on-fill` | Ink placed on top of `--fill` | `#10120f` | `#10120f` |

For per-item data-driven `--accent` hues chosen for dark grounds, mix toward ink in light mode:
```css
:root[data-theme="light"] .item-accent-text {
  color: color-mix(in oklab, var(--accent, var(--signal)) 42%, var(--ink));
}
```

### Stack-aware theme boot (no flash vs. hydration safety)
- **Non-Next SSR, Vite, Astro, Inertia, Rails, Django:** place a tiny blocking inline `<script>` in `<head>` before the bundle that reads `localStorage` / `prefers-color-scheme`, sets `data-theme`, toggles `.dark`, sets `document.documentElement.style.colorScheme`, and updates `<meta name="theme-color">`. React reads the resolved state without re-deciding.
- **Next.js App Router (React 19):** avoid `beforeInteractive` `<Script>` tags or rendering `<script>` inside the React tree (can break hydration/event attachment or emit warnings). Put `suppressHydrationWarning` on `<html>` without a hardcoded `.dark` class, and apply the theme inside a client `useEffect` toggle (accepting a brief FOUC).

### Light/dark pitfalls to check
- **Glass & overlays:** define explicit light and dark variants reading `var(--color-*)`; light-mode glass needs a soft border and shadow, dark-mode glass uses subtle white alpha.
- **Never use global `* { transition: ... }`** — it animates unrelated hovers and layout changes.
- **`::placeholder` does not inherit tokens:** set `::placeholder { color: var(--color-muted); opacity: 1 }`.
- **SVG token colors belong in `style`** (`style={{ stroke: 'var(--color-border)' }}`), not presentation attributes, so runtime switches apply reliably.
- **`@tailwindcss/typography` in Tailwind v4:** load via CSS `@plugin "@tailwindcss/typography";` (not CommonJS `require()` in ESM config).
- **Verify against a static production build:** check both light and dark palettes exist in the compiled CSS, toggle theme, reload (persists), clear storage, flip OS `prefers-color-scheme` (updates live), and measure contrast in **both** themes.

---

## 4. Color, Background & Card Architecture (OKLCH Rules)

### A. Tinted Neutrals (Never Dead Gray)
Anchor neutral backgrounds, cards, borders, and inks to a subtle brand/trade hue (`C = 0.004–0.015`) instead of sterile `C = 0` gray (unless brutalist monochrome is intentional):
- Warm editorial paper: `H ≈ 75–90`
- Technical / engineering slate: `H ≈ 245–265`
- Botanical / natural: `H ≈ 145–165`

### B. 5-Step Surface & Background Scale (Light vs. Dark)
In dark mode, **elevation = lighter, never darker**. Keep adjacent layers distinguishable by lightness (`ΔL ≥ 0.025–0.05`):

| Role | Light Mode (`L`) | Dark Mode (`L`) | Use For |
|---|---|---|---|
| `--bg-sunken` | `0.92–0.94` | `0.08–0.10` | Wells, code blocks, nested inner panels, table headers |
| `--bg-ground` | `0.95–0.97` | `0.11–0.13` | Primary page canvas |
| `--bg-card` | `0.99–1.00` | `0.15–0.18` | Cards, panels, sections lifted off the ground |
| `--bg-elevated` | `1.00` + tinted shadow | `0.20–0.23` | Popovers, dropdowns, modals, sticky floating bars |
| `--bg-inverted` | `0.12–0.16` | `0.95–0.98` | Polarity-flip callout bands, high-impact CTAs, active chips |

### C. Six Card Coloring Rules
*Cards are not banned — use them whenever they fit the design system and represent discrete objects (products, live previews, media/article tiles, interactive modules, or themed artifacts); avoid only lazy default card-wrapping on every page region.*

1. **Calibrated separation over thick borders:** pair `ΔL ≥ 0.025` (light) / `ΔL ≥ 0.03` (dark) with a `1px` alpha hairline (`oklch(0 0 0 / 0.08–0.12)` light; `oklch(1 0 0 / 0.08–0.12)` dark).
2. **Dark top-edge specular rim:** on elevated dark cards, add `box-shadow: inset 0 1px 0 oklch(1 0 0 / 0.08);` (or a slightly brighter `border-top-color`) to catch ambient top light crisply.
3. **Featured / colored cards:** use **either** a low-chroma wash (`color-mix(in oklab, var(--accent-fill) 10%, var(--bg-card))` + `25–35%` tinted border) **or** a solid editorial fill whose lightness guarantees `≥ 7:1` ink contrast. **Never** use muddy mid-lightness (`L ≈ 0.45–0.60`) card fills.
4. **Never stack identical cards inside cards:** step nested wells down to `--bg-sunken`, or divide inside a single surface with `1px` hairlines / `gap-px` grids.
5. **Interactive card hover:** shift border alpha (`0.08 → 0.20`) and surface step slightly (`ΔL ≈ 0.015–0.02`). Never add neon outer glows or hover-lift on non-clickable cards.
6. **Status/category cards:** keep semantic color on a `2–3px` leading edge, dot, or badge triad — never flood whole cards in saturated red/amber/green wallpaper.

### D. Background, Section Band & Media Scrim Rules
- **60–30–10 + polarity cadence:** ~60% primary ground, ~30% secondary tonal bands/cards/sunken wells, ~10% disciplined accent and focal contrast. Alternate `--bg-ground`, `--bg-sunken`, and `--bg-inverted` (or an editorial accent band) across long pages.
- **Subtle atmospheric depth:** dark hero/stats bands may use a faint top radial sheen (`radial-gradient(ellipse 80% 50% at 50% 0%, oklch(1 0 0 / 0.05), transparent 60%)`) or masked grain (`opacity: 0.03–0.05`), never neon blobs.
- **Image/photo scrims:** always place text over photography on a directional scrim (`linear-gradient(to top, oklch(0 0 0 / 0.72), transparent 65%)`) and verify `≥ 4.5:1` against the lightest pixel behind the copy.

### E. 4-Level Ink Hierarchy, Alpha Borders & Tinted Shadows
- `--ink-primary` (`≥ 12:1`), `--ink-secondary` (`≥ 7:1`), `--ink-muted` (`≥ 4.5:1` — must still pass AA), `--ink-faint` (decorative dividers/disabled only). **Never stack `opacity`** on already-muted text.
- Use **alpha borders** (`oklch(0 0 0 / 0.10)` / `oklch(1 0 0 / 0.10)`) so components adapt cleanly across `--bg-ground`, `--bg-sunken`, and `--bg-card`.
- Tint floating popover/modal shadows to the surface hue (`0 12px 32px oklch(0.18 0.02 250 / 0.14)`), never muddy pure-black blurs in light mode.

### F. Semantic Status Triads & Perceptual Data Palettes
- Ship every status (`ok`, `warn`, `danger`, `info`) as a **3-token triad**: `--*-fg` (text, `≥ 4.5:1`), `--*-bg` (10–15% wash), `--*-border` (25–35% hairline).
- For multi-series charts, pick perceptually equidistant OKLCH hues (`ΔH ≥ 50°`) at matched lightness and moderate chroma (`C = 0.12–0.16`), paired with labels/patterns for color-blind safety.

### G. Copy-Paste OKLCH Dual-Theme Token Architecture (Tailwind v4)
```css
@import "tailwindcss";
@custom-variant dark (&:where(.dark, .dark *));

@theme {
  /* 5-step warm-tinted surfaces */
  --color-sunken: oklch(0.93 0.008 82);
  --color-ground: oklch(0.96 0.008 82);
  --color-card: oklch(0.995 0.003 82);
  --color-elevated: oklch(1 0 0);
  --color-inverted: oklch(0.16 0.008 82);

  /* 4-level ink hierarchy (opaque, AA-verified) */
  --color-ink: oklch(0.18 0.01 82);
  --color-ink-secondary: oklch(0.32 0.01 82);
  --color-ink-muted: oklch(0.45 0.01 82);
  --color-ink-faint: oklch(0.62 0.008 82);

  /* Alpha hairline borders */
  --color-line: oklch(0 0 0 / 0.10);
  --color-line-strong: oklch(0 0 0 / 0.20);

  /* 3-role accent split */
  --color-accent-fill: oklch(0.50 0.16 32);
  --color-on-accent: oklch(0.99 0 0);
  --color-accent-signal: oklch(0.46 0.16 32);

  /* Semantic status triads */
  --color-ok-fg: oklch(0.40 0.11 155);
  --color-ok-bg: oklch(0.94 0.03 155);
  --color-warn-fg: oklch(0.44 0.11 72);
  --color-warn-bg: oklch(0.95 0.04 82);
  --color-danger-fg: oklch(0.44 0.16 25);
  --color-danger-bg: oklch(0.94 0.03 25);
}

.dark {
  --color-sunken: oklch(0.10 0.008 82);
  --color-ground: oklch(0.13 0.008 82);
  --color-card: oklch(0.17 0.008 82);
  --color-elevated: oklch(0.22 0.008 82);
  --color-inverted: oklch(0.95 0.008 82);

  --color-ink: oklch(0.94 0.008 82);
  --color-ink-secondary: oklch(0.80 0.008 82);
  --color-ink-muted: oklch(0.68 0.008 82);
  --color-ink-faint: oklch(0.48 0.008 82);

  --color-line: oklch(1 0 0 / 0.10);
  --color-line-strong: oklch(1 0 0 / 0.22);

  --color-accent-fill: oklch(0.70 0.15 35);
  --color-on-accent: oklch(0.13 0.01 35);
  --color-accent-signal: oklch(0.74 0.14 35);

  --color-ok-fg: oklch(0.78 0.12 155);
  --color-ok-bg: oklch(0.22 0.04 155);
  --color-warn-fg: oklch(0.82 0.12 80);
  --color-warn-bg: oklch(0.23 0.04 80);
  --color-danger-fg: oklch(0.76 0.15 25);
  --color-danger-bg: oklch(0.23 0.05 25);
}
```
