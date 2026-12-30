---
name: browser-qa
description: "Visual/functional browser QA and local server testing."
metadata:
  origin: ECC
---

# Browser QA — Automated Visual Testing & Interaction

## When to Use

- After deploying a feature to staging/preview
- When you need to verify UI behavior across pages
- Before shipping — confirm layouts, forms, interactions actually work
- When reviewing PRs that touch frontend code
- Accessibility audits and responsive testing

## How It Works

Uses the browser automation MCP (claude-in-chrome, Playwright, or Puppeteer) to interact with live pages like a real user.

### Safety first — blast radius (run read-only by default)

Browser QA drives real auth and real user journeys, so treat the blast radius explicitly.
Default to **read-only**: never run a **mutating** journey (checkout, payment, delete,
mass-update) against a production URL — require an explicit opt-in **and** a staging/preview
URL. Use seeded **test credentials**, never real production logins, and **redact**
credentials/tokens/PII before saving any screenshot.

### Phase 1: Smoke Test
```
0. Preamble to every browser-exec session: install the console-error + failed-network
   hooks FIRST, then reload the page, then filter captured events. Hooks installed
   after an SPA navigated/rendered miss the hydration errors that matter most.
1. Navigate to target URL
2. Check for console errors (filter noise: analytics, third-party)
3. Verify no 4xx/5xx in network requests
4. Screenshot above-the-fold on desktop + mobile viewport
5. Check Core Web Vitals: LCP < 2.5s, CLS < 0.1, INP < 200ms
   (INP replaced FID in March 2024; thresholds per web.dev)
```

### Full-black / blank-page pitfalls (dark-theme false alarm)

When a user reports the page renders "all black" / "full hitam":

- **First check for a STUCK full-viewport overlay, not the theme.** A demo component
  with a visibility prop hardcoded true (loader `loading`, modal `open`) renders a
  `position:fixed; inset:0; z-index>=100` layer (often with `backdrop-blur`) that
  covers the whole viewport forever. Probe
  `document.querySelector('div[class*="z-[100]"]')` and read computed
  display/opacity/visibility: `display:flex; opacity:1; visibility:visible` at
  full viewport size = the culprit, not a CSS theme issue. The fix is in the app
  code: make the demo interactive (`useState` + auto-reset timer), never hardcode
  the visibility prop.
- **Distinguish normal dark theme from a real bug by the resolved color.**
  `--background: oklch(0.145 0 0)` / `lab(2.75% 0 0)` (Tailwind zinc-950) is a
  legitimate dark theme — check CONTENT visibility (h1/button computed color,
  opacity, rect) before reporting a failure. A real blocker is a fullscreen
  element whose computed backgroundColor is literally `rgb(0, 0, 0)` covering
  ≥50% viewport height.
- **Flat `dark:bg-black` sections read as "full hitam"** on real monitors even
  when content mounts fine. Add depth instead of pure black:
  `dark:bg-zinc-950` + a subtle top radial gradient
  (`dark:bg-[radial-gradient(ellipse_at_top,rgba(255,255,255,0.04-0.06),transparent_55-60%)]`)
  so dark mode has tonal variation under the cards.

- **A screenshot of the top of the page does not prove the content below it is missing.**
  Reading "no table visible" off an above-the-fold capture and then reporting a broken
  listing is a false negative: the table was there, 50 rows below the fold. Before claiming
  an element is absent, scroll to the bottom (`window.scrollTo(0, document.body.scrollHeight)`)
  and count it in the DOM (`document.querySelectorAll('tbody tr').length`, the column
  headers) — the count is the evidence, the screenshot is only the illustration. Likewise,
  never report "N rows verified" from an image that shows two of them.
- **Cross-check the deployed asset hash against the build you just made.** When a visual
  check is meant to prove a deploy landed, read `link[rel=stylesheet]`'s href and compare it
  to the hash in `dist/assets/` — a CDN or proxy can serve a cached bundle from the previous
  release and every visual observation then describes the OLD UI.

- **A vision model reading a screenshot is a hypothesis, not a measurement.** Asked to find
  layout defects, it reliably reports things that are not there — "low contrast" on text at
  9.2:1, "missing code block" on a page with `<pre><code class="hljs">`, "broken TOC" on a
  correctly-indented list. Never relay such a claim as a finding. Convert each one into a
  measurement first: computed `color`/`backgroundColor` into a WCAG ratio, `querySelector`
  presence for a claimed-missing element, `getBoundingClientRect()` for a claimed
  misalignment. Report the number, not the impression. The reverse also holds — a screenshot
  cannot show a contrast ratio or an unrendered element, so "looks fine" proves nothing
  either.

```js
// contrast against the real background, in one call
const lum = c => { const [r,g,b] = c.match(/\d+/g).slice(0,3).map(Number)
  .map(v => { v/=255; return v<=0.03928 ? v/12.92 : Math.pow((v+0.055)/1.055,2.4) });
  return 0.2126*r+0.7152*g+0.0722*b };
const ratio = (a,b) => { const [x,y]=[lum(a),lum(b)].sort((p,q)=>q-p); return +((x+0.05)/(y+0.05)).toFixed(2) };
const bg = getComputedStyle(document.body).backgroundColor;
ratio(getComputedStyle(document.querySelector('.prose p')).color, bg)   // 9.22 = AAA, not "low"
```

### Async-mount pitfalls (rich animation components)

- **Canvas/particle components initialize asynchronously** — counting `canvas` elements
  right after load reads 0 even when the component works. Poll with a retry loop
  (`setInterval`/`setTimeout` up to ~3s), and assert on the component's identity
  (`id=`, `data-*`, internal class) as well as the raw element count.
- **Read the actual rendered text from DOM** (`innerText`) instead of trusting OCR on a
  screenshot for typo/content checks — screenshot readability varies with zoom/DPR,
  and a misread sends you hunting for a typo that isn't there.
- **Dev overlay badges (e.g. Next.js DevTools "N Issues") are not app errors** — they
  live in a shadow-DOM portal and come from the dev tooling itself. Inspect
  `document.querySelector('nextjs-portal')` shadowRoot text before reporting them as
  failures, and cross-check the captured `console.error` count.

### Phase 2: Interaction Test
```
1. Click every nav link — verify no dead links
2. Submit forms with valid data — verify success state
3. Submit forms with invalid data — verify error state
4. Test auth flow: login → protected page → logout (test creds only, never prod)
5. Test critical user journeys (checkout, onboarding, search)
   — read-only by default; only exercise mutating journeys against staging
     with explicit opt-in (see "Safety first" above)
```

### Phase 3: Visual Regression
```
1. Screenshot key pages at 3 breakpoints (375px, 768px, 1440px)
2. Compare against committed baseline screenshots
   — no baseline ⇒ report INCONCLUSIVE, never a silent PASS
3. Flag layout shifts > 5px, missing elements, overflow
4. Check dark mode if applicable
```

### Phase 4: Accessibility
```
1. Run axe-core or equivalent on each page
2. Flag WCAG 2.2 AA violations (contrast, labels, focus order)
3. Verify keyboard navigation works end-to-end
4. Check screen reader landmarks
```

> Note: axe-core automatically covers roughly 30–40% of WCAG. A clean run is **necessary,
> not sufficient** — keyboard nav, focus order, and a screen-reader pass still need a manual
> check. Don't report "accessible" from an automated pass alone.

## Output Format

```markdown
## QA Report — [URL] — [timestamp]

### Smoke Test
- Console errors: 0 critical, 2 warnings (analytics noise)
- Network: all 200/304, no failures
- Core Web Vitals: LCP 1.2s ✓, CLS 0.02 ✓, INP 89ms ✓

### Interactions
- [✓] Nav links: 12/12 working
- [✗] Contact form: missing error state for invalid email
- [✓] Auth flow: login/logout working

### Visual
- [✗] Hero section overflows on 375px viewport
- [✓] Dark mode: all pages consistent

### Accessibility
- 2 AA violations: missing alt text on hero image, low contrast on footer links

### Verdict: SHIP WITH FIXES (2 issues, 0 blockers)
# verdict ∈ SHIP / SHIP WITH FIXES / DO NOT SHIP; use INCONCLUSIVE if no visual baseline
```

## Static Harness QA for Built SPA / Inertia Bundles

When the real backend has side effects (external APIs, queues, DB writes) or is unavailable, drive the **built** bundle from a local read-only harness to verify real rendering, layout, and interactions.

1. Build first (`npm run build`), then read `public/build/manifest.json` for the entry JS/CSS paths.
2. Make a temp docroot with symlinks to the app's `public/` contents. Expose **both** `/assets/...` and `/build/assets/...` when the bundler emits relative chunk URLs against `/build/assets` — missing either produces silent 404s for lazy chunks/fonts and the app never mounts.
3. Generate one HTML file per route with `<div id="app"></div>` and `<script data-page="app" type="application/json">{component, props, url, version}</script>`, loading the built CSS and entry JS. Mirror the exact `props` shape the server sends; mismatch is the most common cause of a blank page.
4. Serve generated HTML for pretty URLs and `X-Inertia: true` GETs as JSON page objects; stub `/api/*` endpoints and handle the locale POST redirect. **Embed the actual request URL** in `data-page`, otherwise Inertia's `history.replaceState` strips query params and deep-link filter tests fail for a harness reason, not an app bug.
5. Poll until `#app h1` (or a route-specific element) exists before asserting: dynamic page-chunk imports resolve asynchronously, so `wait_for_load()` alone is too early. After `.click()` or dispatching input/change events, yield one tick before reading DOM — React commits state asynchronously.
6. Assert on measurements, not screenshots alone: `document.documentElement.scrollWidth <= clientWidth` at 390 and 1440 px, count of `main` elements, `role="status"`/`role="alert"` without `aria-live`, `aria-pressed` toggles, and `location.search` after filter submits.

## Local Server Lifecycle & Playwright Recon

For testing local web applications of any stack with native Python Playwright scripts, use the bundled helper `scripts/browser-qa/with_server.py` (always run `--help` first instead of reading the script source).

### Decision Tree
- **Static HTML** → inspect the HTML file directly to find selectors, then write a Playwright script.
- **Dynamic app (server already running)** → Reconnaissance-Then-Action: wait for `networkidle`, inspect rendered DOM / screenshot, identify selectors, then run assertions.
- **Dynamic app (server not running)** → wrap your test command with `with_server.py`:

```bash
# Single server
python3 scripts/browser-qa/with_server.py --server "npm run dev" --port 5173 -- python3 your_automation.py

# Multiple servers (e.g., backend + frontend)
python3 scripts/browser-qa/with_server.py \
  --server "cd backend && python3 server.py" --port 3000 \
  --server "cd frontend && npm run dev" --port 5173 \
  -- python3 your_automation.py
```

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto("http://localhost:5173")
    page.wait_for_load_state("networkidle")  # wait for JS before inspecting DOM
    page.screenshot(path="/tmp/inspect.png", full_page=True)
    browser.close()
```

## Integration

Works with any browser automation MCP, Playwright, or Puppeteer.
- For full Playwright test authoring, locators, fixtures, and CI sharding: `references/playwright-testing.md`
- For WCAG/ARIA scanning and contrast checks: `references/accessibility.md`

## DevTools Browser Testing Guide

- Structured DevTools inspection & debugging: `references/browser-qa/devtools-testing/SKILL.md`
