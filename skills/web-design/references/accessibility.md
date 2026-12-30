---
name: accessibility
description: "Build, audit, and fix web accessibility (WCAG 2.2 / ARIA)."
---

# Accessibility (WCAG 2.2 & ARIA)

Unified guide for building, auditing, and fixing web accessibility across HTML, React, Next.js, Vue, Angular, and Svelte. Grounded in WCAG 2.2 Level A/AA (POUR: Perceivable, Operable, Understandable, Robust).

Includes two bundled CLI tools under `scripts/accessibility/`:
- `scripts/accessibility/a11y_scanner.py` — static scanner across `.html`, `.htm`, `.jsx`, `.tsx`, `.vue`, `.svelte`, `.css` (10 rule categories, severity filtering, text/JSON output)
- `scripts/accessibility/contrast_checker.py` — WCAG 2.2 AA/AAA contrast checker (`--batch` for CSS files, `--suggest` for accessible pairs)

---

## Quick Start & CLI Tools

```bash
# Scan a file or directory (text output by default)
python3 scripts/accessibility/a11y_scanner.py /path/to/project

# Filter by severity or emit JSON for CI/tooling
python3 scripts/accessibility/a11y_scanner.py /path/to/project --severity critical,serious
python3 scripts/accessibility/a11y_scanner.py /path/to/project --format json

# Check one foreground/background pair (AA + AAA)
python3 scripts/accessibility/contrast_checker.py "#777777" "#ffffff"

# Check color pairs extracted from a CSS file
python3 scripts/accessibility/contrast_checker.py --batch /path/to/styles.css
```

Exit codes for `a11y_scanner.py`: `0` = pass, `1` = critical/serious found, `2` = moderate/minor only.

### Verify scanner findings before editing

- **Static scanners report per-file, not per-page.** Landmark and skip-link rules fire on each component file even when a shared shell supplies the single `<main>`, `<nav>`, and skip link for the assembled page. Filter those out by inspecting the rendered DOM or the layout component before touching markup.
- **`--batch` cannot resolve CSS custom properties.** A stylesheet using `var(--ink)` / `var(--surface)` yields "No color/background-color pairs found", which does not mean contrast is clean. Resolve the concrete tokens for each theme (dark and light) and pass the actual hex pairs to `contrast_checker.py` one by one; opacity on a child selector (`opacity: 0.8`) reduces effective contrast even when the token pair passes.
- **Check dynamically composed class names before deleting "dead" CSS.** Before pruning unused selectors, expand template literals like `status-${tone}` against the values produced at runtime; otherwise removing `.status-warn` or `.badge-error` breaks live states. Keep `@property` registrations whose custom properties are still written by JS.

---

## Three-Phase Audit Workflow

1. **Scan** — Walk the source tree and apply all 10 rule categories (images, forms, headings, landmarks, keyboard, ARIA, color/contrast, links, tables, media).
2. **Fix** — Apply minimal, targeted fixes using native HTML first. Consult [framework-a11y-patterns.md](references/accessibility/framework-a11y-patterns.md) and [react-nextjs-patterns.md](references/accessibility/react-nextjs-patterns.md).
3. **Verify** — Re-run the scanner until exit code is `0`, then complete manual keyboard/focus/screen-reader checks from [testing-checklist.md](references/accessibility/testing-checklist.md).

### Severity Definitions

| Severity | Definition | Example | SLA |
|---|---|---|---|
| **critical** | Blocks access for entire user groups | Missing alt text, no keyboard access to navigation | Fix before release |
| **serious** | Significant barrier degrading experience | Insufficient contrast, missing form labels | Fix within current sprint |
| **moderate** | Usability friction | Redundant ARIA roles, skipped heading levels | Fix within next 2 sprints |
| **minor** | Low-impact cleanup | Minor markup/labeling inconsistencies | Backlog |

---

## Prioritized 9-Category Remediation Checklist

When reviewing a file, report:
- violations (quote the exact line or snippet)
- why it matters (one short sentence)
- a concrete fix (minimal, targeted code change)

| Priority | Category | Impact | Core Rules |
|---|---|---|---|
| 1 | **Accessible names** | critical | Every interactive control has a name; icon-only buttons use `aria-label`/`aria-labelledby`; every input/select/textarea has a `<label>`; meaningful link text (no "click here"); decorative icons are `aria-hidden="true"`. |
| 2 | **Keyboard access** | critical | Use native `<button>`/`<a>`, never bare `<div>`/`<span>` click handlers; all controls reachable via `Tab`; visible `:focus-visible` indicator; never `tabindex > 0`; `Escape` closes dialogs/overlays. |
| 3 | **Focus & dialogs** | critical | Modals trap focus while open (WCAG SC 2.1.2); set initial focus inside dialog; restore focus to trigger on close; opening a dialog must not scroll the page unexpectedly. |
| 4 | **Semantics** | high | Prefer native HTML over role hacks; if a role is used, supply all required ARIA attributes; lists use `<ul>`/`<ol>` + `<li>`; sequential heading levels (`h1` → `h2` → `h3`); tables use `<th>` with `scope`. |
| 5 | **Forms & errors** | high | Link errors via `aria-describedby`; announce required fields; set `aria-invalid` on invalid fields; associate helper text with inputs; explain why disabled submit actions are blocked. |
| 6 | **Announcements** | medium-high | Critical form errors use `aria-live`; loading states use `aria-busy` or status text; toasts are never the sole carrier of critical info; expandable controls use `aria-expanded` and `aria-controls`. |
| 7 | **Contrast & states** | medium | Text contrast **≥4.5:1** (normal) / **≥3:1** (large & UI); target size **≥24×24 CSS px** (WCAG 2.2 SC 2.5.8, recommend 44px on touch); reflow up to 400% zoom; hover-only UI has keyboard equivalents; disabled states never rely on color alone. |
| 8 | **Media & motion** | low-medium | Meaningful or empty `alt=""` on images; captions for speech video; respect `prefers-reduced-motion`; avoid autoplaying media with sound. |
| 9 | **Tool boundaries** | critical | Minimal diffs only — do not refactor unrelated code, add redundant ARIA on native HTML, or migrate UI libraries unless requested. |

### Common Targeted Fixes

```html
<!-- icon-only button -->
<!-- before --> <button><svg>...</svg></button>
<!-- after -->  <button aria-label="Close"><svg aria-hidden="true">...</svg></button>

<!-- div as button -->
<!-- before --> <div onclick="save()">Save</div>
<!-- after -->  <button type="button" onclick="save()">Save</button>

<!-- form error linked with aria-describedby -->
<!-- before --> <input id="email" /> <span>Invalid email</span>
<!-- after -->  <input id="email" aria-describedby="email-err" aria-invalid="true" /> <span id="email-err" role="alert">Invalid email</span>
```

---

## Common Pitfalls

| Pitfall | Correct Approach |
|---|---|
| `role="button"` on a `<div>` | Use native `<button>` — includes keyboard handling for free |
| `tabindex="0"` on everything | Only interactive elements need focus; use native elements |
| `aria-label` on non-interactive elements | Use `aria-labelledby` pointing to visible text |
| `display: none` for screen-reader hiding | Use `.sr-only` class instead |
| Color alone to convey meaning | Add icons, text labels, or patterns alongside color |
| Placeholder as only label | Always provide a visible `<label>` |
| `outline: none` without replacement | Always provide a visible focus indicator via `:focus-visible` |
| Empty `alt=""` on informational images | Informational images need descriptive alt text |
| Skipping heading levels (`h1` → `h3`) | Heading levels must be sequential |
| `onClick` without `onKeyDown` | Add keyboard support or prefer native elements |
| Ignoring `prefers-reduced-motion` | Gate animations with `@media (prefers-reduced-motion: no-preference)` |
| Inputs whose only focus cue is a 1px border-color shift | Give inputs the same 2px ring as buttons at 2px offset (WCAG 2.4.11 focus appearance) |
| Router auto-marking every active link with `aria-current` | Keep exactly one `aria-current` per page; demote wordmark and `#fragment` links |
| Horizontally scrollable table wrapper with no keyboard entry | Add `role="region"`, `aria-label`, and `tabindex="0"` to the wrapper |
| `<th>` with no `scope` | Set `scope="col"`/`scope="row"`, and give each table a `<caption>` |
| Placeholder text inheriting user-agent grey | Set `::placeholder { color: <quiet ink token>; opacity: 1 }` |

---

## Deep Reference Library

| Reference | Description |
|---|---|
| [wcag-quick-ref.md](references/accessibility/wcag-quick-ref.md) | WCAG 2.2 Level A & AA criteria quick reference |
| [wcag-22-new-criteria.md](references/accessibility/wcag-22-new-criteria.md) | New WCAG 2.2 success criteria (Focus Appearance, Target Size, etc.) |
| [aria-patterns.md](references/accessibility/aria-patterns.md) | ARIA patterns, keyboard interaction, and live regions |
| [framework-a11y-patterns.md](references/accessibility/framework-a11y-patterns.md) | Framework-specific fix patterns (React, Vue, Angular, Svelte, HTML) |
| [react-nextjs-patterns.md](references/accessibility/react-nextjs-patterns.md) | Deep React/Next.js form, ARIA, keyboard, focus, and reduced-motion patterns |
| [color-contrast-guide.md](references/accessibility/color-contrast-guide.md) | Contrast checker details, Tailwind palette mapping, `.sr-only` class |
| [ci-cd-integration.md](references/accessibility/ci-cd-integration.md) | GitHub Actions, GitLab CI, Azure DevOps, pre-commit hook configs |
| [audit-report-template.md](references/accessibility/audit-report-template.md) | Stakeholder-ready audit report template |
| [testing-checklist.md](references/accessibility/testing-checklist.md) | Manual testing checklist (keyboard, screen reader, visual, forms) |
| [examples-by-framework.md](references/accessibility/examples-by-framework.md) | Full audit examples for Vue, Angular, Next.js, and Svelte |

## Related References

- `references/browser-qa.md`, `references/playwright-testing.md` — automated browser checks & assertions
- `references/motion-patterns.md` — reduced-motion gating & animation performance
- `references/accessibility/engineering-guide/` — production a11y engineering rules & review guidance

## Engineering Guide & Shell Audit Script

- Production accessibility engineering guide: `references/accessibility/engineering-guide/SKILL.md`
- Automated shell audit script: `scripts/accessibility/audit-a11y.sh`
