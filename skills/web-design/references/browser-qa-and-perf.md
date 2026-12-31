---
name: browser-qa-and-perf
description: "Browser QA, DOM measurements, click-path state audits, Core Web Vitals, and CLS fixes."
---

# Browser QA, Click-Path Audits & Performance (CLS)

Verify real rendered output and interactive behavior — never claim a UI works from reading source code alone.

Local server helper:
```bash
python3 ../scripts/with_server.py --server "npm run dev" --port 5173 -- python3 test.py
```

---

## 1. Browser QA Safety & Smoke Test

- **Read-only by default.** Never run mutating flows (checkout, delete, mass-update) against production. Never type real passwords or expose credentials/PII in screenshots.
- **Install console & network hooks BEFORE reloading** — hooks installed after an SPA renders miss the hydration errors that matter most.
- **Smoke test sequence:**
  1. Navigate to target URL and check for `console.error` (filter third-party analytics noise).
  2. Verify no unexpected `4xx` / `5xx` network responses.
  3. Scroll to the bottom (`window.scrollTo(0, document.body.scrollHeight)`) and count rows/elements in the DOM — an above-the-fold screenshot does not prove below-the-fold content is missing.
  4. Compare the loaded stylesheet href hash against your latest `dist/assets/` build so you do not inspect a cached previous deploy.
  5. Capture `360px`/`390px` (mobile), `768px` (tablet), and `1440px`/`1920px` (full-screen desktop), resetting `window.scrollTo(0, 0)` after every navigation and copying screenshots to unique filenames.

---

## 2. Measure First, Trust Screenshots Second

A vision model reading a screenshot produces **hypotheses, not measurements** — it can claim "low contrast" on 9.2:1 text or miss an element below the fold. Always confirm with DOM numbers:

### Responsive overflow & full-screen desktop sweep
Test across **`360px`, `390px`, `768px`, `1440px`, and `1920px`**:
```js
document.documentElement.scrollWidth - document.documentElement.clientWidth // must be <= 1 at EVERY width
```
Also confirm primary desktop sections at `1440px`/`1920px` span full viewport width (`width: 100%`) rather than sitting inside an artificially narrow frame. If overflow `> 1`, hide top-level sections one by one (`display: none`) to isolate the culprit, then check descendants for `getBoundingClientRect().right > clientWidth`.

### Real WCAG contrast ratio from computed styles (handles `oklch`, `oklab`, `color-mix`, `rgba`)
```js
const toRgba = (c) => {
  const cv = document.createElement('canvas'); cv.width = cv.height = 1;
  const ctx = cv.getContext('2d'); ctx.fillStyle = c; ctx.fillRect(0, 0, 1, 1);
  const [r, g, b, a] = ctx.getImageData(0, 0, 1, 1).data;
  return [r, g, b, a / 255];
};
const over = ([fr, fg, fb, fa], [br, bg, bb]) => [
  Math.round(fa * fr + (1 - fa) * br),
  Math.round(fa * fg + (1 - fa) * bg),
  Math.round(fa * fb + (1 - fa) * bb),
];
const lum = ([r, g, b]) => {
  const [rl, gl, bl] = [r, g, b].map(v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); });
  return 0.2126 * rl + 0.7152 * gl + 0.0722 * bl;
};
const ratio = (fg, bg) => {
  const bgRgb = toRgba(bg); const fgRgb = over(toRgba(fg), bgRgb);
  const [x, y] = [lum(fgRgb), lum(bgRgb)].sort((p, q) => q - p);
  return +((x + 0.05) / (y + 0.05)).toFixed(2);
};
ratio(getComputedStyle(document.querySelector('p')).color, getComputedStyle(document.body).backgroundColor);
```

### Common false-alarm triage
- **Page looks "all black":** first check for a stuck `position: fixed; inset: 0; z-index >= 100` loader/modal overlay with visibility hardcoded `true`. Then distinguish a real dark theme (`zinc-950` / `oklch(0.145 0 0)`) from literal `rgb(0, 0, 0)` blocking content.
- **Canvas / particles missing on load:** poll for up to ~3s; heavy components initialize asynchronously.
- **Framework dev badges** (e.g. Next.js DevTools "N Issues") live in shadow DOM — inspect `nextjs-portal` and cross-check `console.error` before reporting them as app bugs.

---

## 3. Click-Path Behavioral Audit

Static code reading misses handlers that compile cleanly yet undo each other. For every button, toggle, and form submit:

1. **Map shared store/context actions first:** `actionName → { sets: [...], resets: [...] }`. Flag any action that silently resets state it does not own.
2. **Trace every handler call in order** and check for four bug patterns:
   - **Sequential Undo:** `setComposeMode(true)` followed by `selectThread(null)` which resets `composeMode: false`.
   - **Async Race:** `fetchA()` and `fetchB()` both toggle `loading` with no request cancellation or ordering guard.
   - **Stale Closure:** `setCount(count + 1)` called twice in one callback instead of functional updater `c => c + 1`.
   - **Missing State Transition:** UI label promises an action ("Retry", "Reset filters") whose handler leaves error/filter state intact.

---

## 4. Core Web Vitals & Fixing Layout Shift (CLS)

Targets (web.dev): **LCP < 2.5s**, **CLS < 0.1**, **INP < 200ms**.

### Always test slow, cold, and across device widths
Disable cache, throttle to Slow 4G (`562ms` latency, `1.6 Mbps` down, `750 Kbps` up), and test at `360px`/`390px` (mobile), `768px` (tablet), and `1440px`/`1920px` (desktop) — plus **post-interaction shifts**:
- Form validation errors pushing submit buttons down
- Label-changing buttons (`Save → Saving…`, `Copy → Copied!`) resizing width
- Counters/timers/prices updating without `tabular-nums`
- Dialog/menu opening removing the scrollbar and shifting the page sideways
- Toasts or banners injecting above content being read

### Record shifts before fixing
```js
window.__shifts = [];
new PerformanceObserver((list) => {
  for (const e of list.getEntries()) {
    window.__shifts.push({
      t: Math.round(e.startTime),
      value: e.value,
      afterInput: e.hadRecentInput,
      sources: (e.sources || []).map(s => ({ tag: s.node?.tagName, from: s.previousRect, to: s.currentRect })),
    });
  }
}).observe({ type: 'layout-shift', buffered: true });
```

### Fix the cause, never mask the symptom
- **Images/media:** explicit `width`/`height` or `aspect-ratio`.
- **Fonts:** `font-display: swap` + metric-matched fallback `@font-face` (`size-adjust`, `ascent-override`).
- **Async data:** reserve space with skeletons matching the exact final geometry.
- **Changing numbers/labels:** `font-variant-numeric: tabular-nums` and stable `min-width` on state-changing buttons.
- **Scrollbar jump:** `scrollbar-gutter: stable;` on `html`.
- **Never** hide the page, delay rendering, or fade content in to disguise a shift.
