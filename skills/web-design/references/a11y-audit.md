---
name: "a11y-audit"
description: Use when auditing web apps for accessibility (WCAG/ARIA).
---

# Accessibility Audit

WCAG 2.2 Accessibility Audit and Remediation Skill

## Description

The `a11y-audit` skill provides an accessibility audit pipeline for modern web applications:
a bundled static scanner (`scripts/a11y-audit/a11y_scanner.py`) and contrast checker
(`scripts/a11y-audit/contrast_checker.py`), plus reference patterns for fixing findings in
React, Next.js, Vue, Angular, Svelte, and plain HTML.

**What this skill does:**

1. **Scans** `.html`, `.htm`, `.jsx`, `.tsx`, `.vue`, `.svelte` and `.css` files for WCAG 2.2
   Level A and AA violations, categorized by severity (critical, serious, moderate, minor)
2. **Fixes** each violation using the framework-specific before/after patterns in
   `references/a11y-audit/framework-a11y-patterns.md` and `examples-by-framework.md`
3. **Verifies** that fixes resolve the original violations by re-running the scanner
   (exit codes: 0 = pass, 1 = critical/serious found, 2 = moderate/minor only)
4. **Reports** findings as text or JSON (`--format`), with a report template and CI configs in
   `references/a11y-audit/audit-report-template.md` and `ci-cd-integration.md`

## Features

| Feature | Description |
|---------|-------------|
| **Static WCAG 2.2 Scan** | 10 rule categories: images, forms, headings, landmarks, keyboard, ARIA, color/contrast, links, tables, media |
| **Severity Classification** | Classifies each finding as critical, serious, moderate, or minor; filter with `--severity` |
| **Fix Code Generation** | Every finding carries a rule ID, WCAG criterion, and fix hint; full framework diffs are in the reference docs |
| **Color Contrast Checker** | Validates foreground/background pairs against AA and AAA ratios; `--batch` checks CSS files |
| **Compliance Reporting** | Text/JSON output plus a stakeholder-ready report template |
| **CI/CD Integration** | GitHub Actions, GitLab CI, Azure DevOps, pre-commit hook configs |

### Severity Definitions

| Severity | Definition | Example | SLA |
|----------|-----------|---------|-----|
| **critical** | Blocks access for entire user groups | Missing alt text, no keyboard access to navigation | Fix before release |
| **serious** | Significant barrier that degrades experience | Insufficient color contrast, missing form labels | Fix within current sprint |
| **moderate** | Usability issue that causes friction | Redundant ARIA roles, suboptimal heading hierarchy | Fix within next 2 sprints |
| **minor** | Low-impact issue worth cleaning up | Minor markup or labelling inconsistencies | Backlog |

## Usage

### Quick Start

```bash
# Scan a file or directory (text output by default)
python3 scripts/a11y-audit/a11y_scanner.py /path/to/project

# Scan with JSON output for tooling
python3 scripts/a11y-audit/a11y_scanner.py /path/to/project --json

# Check one foreground/background pair (AA + AAA)
python3 scripts/a11y-audit/contrast_checker.py "#777777" "#ffffff"

# Check color pairs extracted from a CSS file
python3 scripts/a11y-audit/contrast_checker.py --batch /path/to/styles.css
```

### Three-Phase Workflow

**Phase 1: Scan** -- Walk the source tree and apply all 10 rule categories.

```bash
python3 scripts/a11y-audit/a11y_scanner.py /path/to/project --format text
# Only critical and serious findings:
python3 scripts/a11y-audit/a11y_scanner.py /path/to/project --severity critical,serious
```

**Phase 2: Fix** -- Apply framework-specific fixes for each violation.

> See [references/a11y-audit/framework-a11y-patterns.md](references/a11y-audit/framework-a11y-patterns.md) for the complete fix patterns catalog.

**Phase 3: Verify** -- Re-run the scanner; exit code 0 means no critical/serious findings remain.

```bash
python3 scripts/a11y-audit/a11y_scanner.py /path/to/project --format json
```

## Example: React Component Audit

```tsx
// BEFORE: src/components/ProductCard.tsx
function ProductCard({ product }) {
  return (
    <div onClick={() => navigate(`/product/${product.id}`)}>
      <img src={product.image} />
      <div style={{ color: '#aaa', fontSize: '12px' }}>{product.name}</div>
      <span style={{ color: '#999' }}>${product.price}</span>
    </div>
  );
}
```

| # | WCAG | Severity | Issue |
|---|------|----------|-------|
| 1 | 1.1.1 | Critical | `<img>` missing `alt` attribute |
| 2 | 2.1.1 | Critical | `<div onClick>` not keyboard accessible |
| 3 | 1.4.3 | Major | Color `#aaa` on white fails contrast (2.32:1, needs 4.5:1) |
| 4 | 1.4.3 | Major | Color `#999` on white fails contrast (2.85:1, needs 4.5:1) |
| 5 | 4.1.2 | Major | Interactive element missing role and accessible name |

```tsx
// AFTER: src/components/ProductCard.tsx
function ProductCard({ product }) {
  return (
    <a href={`/product/${product.id}`} className="product-card"
       aria-label={`View ${product.name} - $${product.price}`}>
      <img src={product.image} alt={product.imageAlt || product.name} />
      <div style={{ color: '#595959', fontSize: '12px' }}>{product.name}</div>
      <span style={{ color: '#767676' }}>${product.price}</span>
    </a>
  );
}
```

> See [references/a11y-audit/examples-by-framework.md](references/a11y-audit/examples-by-framework.md) for Vue, Angular, Next.js, and Svelte examples.

## Tools Reference

### a11y_scanner.py

```text
Usage: python3 scripts/a11y-audit/a11y_scanner.py [-h] [--json]
                    [--format {text,json}] [--severity SEVERITY] path

Scan frontend codebases for WCAG 2.2 accessibility violations.

positional arguments:
  path                  File or directory to scan

options:
  --json                Output results as JSON (shorthand for --format json)
  --format {text,json}  Output format: text (default) or json
  --severity SEVERITY   Comma-separated severity filter (e.g. critical,serious)

Supported file types: .html, .htm, .jsx, .tsx, .vue, .svelte, .css
Exit codes: 0 = pass, 1 = critical/serious found, 2 = moderate/minor only
```

### contrast_checker.py

```text
Usage: python3 scripts/a11y-audit/contrast_checker.py [-h] [--suggest COLOR]
                           [--batch CSS_FILE] [--json] [--demo] [--sample]
                           [foreground] [background]

WCAG 2.2 Color Contrast Checker. Checks foreground/background pairs against AA and AAA thresholds.

positional arguments:
  foreground        Foreground (text) color: #RRGGBB, #RGB, rgb(r,g,b), or named color
  background        Background color: #RRGGBB, #RGB, rgb(r,g,b), or named color

options:
  --suggest COLOR   Suggest accessible background colors for the given foreground color
  --batch CSS_FILE  Extract color pairs from a CSS file and check each
  --json            Output results as JSON
  --demo            Show example output with sample color pairs
  --sample          Run with embedded sample color pairs (alias for --demo)
```

## Common Pitfalls

| Pitfall | Correct Approach |
|---------|------------------|
| `role="button"` on a `<div>` | Use native `<button>` -- includes keyboard handling for free |
| `tabindex="0"` on everything | Only interactive elements need focus; use native elements |
| `aria-label` on non-interactive elements | Use `aria-labelledby` pointing to visible text |
| `display: none` for screen reader hiding | Use `.sr-only` class instead |
| Color alone to convey meaning | Add icons, text labels, or patterns alongside color |
| Placeholder as only label | Always provide a visible `<label>` |
| `outline: none` without replacement | Always provide a visible focus indicator via `focus-visible` |
| Empty `alt=""` on informational images | Informational images need descriptive alt text |
| Skipping heading levels (h1 -> h3) | Heading levels must be sequential |
| `onClick` without `onKeyDown` | Add keyboard support or prefer native elements |
| Ignoring `prefers-reduced-motion` | Wrap animations in `@media (prefers-reduced-motion: no-preference)` |
| Inputs whose only focus cue is a 1px border-colour change | Give inputs the same 2px ring as buttons at a 2px offset — a border shift alone fails WCAG 2.4.11 focus appearance |
| Router auto-marking every active link with `aria-current` | Keep exactly one `aria-current` per page: the router marks both the wordmark and in-page fragment links, so demote those to plain `<a href="#...">` and leave the current-page link alone |
| A horizontally scrollable table wrapper with no keyboard entry | Add `role="region"`, an `aria-label`, and `tabindex="0"` to the wrapper; otherwise the columns past the fold are unreachable without a pointer |
| `<th>` with no `scope` | Set `scope="col"`/`scope="row"`, and give each table a `<caption>` naming what it holds |
| Placeholder text inheriting the user-agent grey | Set `::placeholder { color: <quiet ink token>; opacity: 1 }` — the UA grey passes in one theme and fails at ~3:1 in the other |

## Related Skills

| Member in this skill | Relationship |
|-------|-------------|
| `references/accessibility.md` | Accessible product patterns (semantics, forms, focus, motion) |
| `references/fixing-accessibility.md` | Fix workflow for WCAG violations |
| `references/browser-qa.md`, `references/playwright-skill.md` | Automated browser and accessibility assertions |
| `scripts/a11y-audit/` (`a11y_scanner.py`, `contrast_checker.py`) | Bundled source scanner and WCAG contrast checker used by this workflow |
| `references/third-party/addyosmani-agent-skills/` | Production a11y engineering rules and review guidance |

## Reference Documentation

| Reference | Description |
|-----------|-------------|
| [wcag-quick-ref.md](references/a11y-audit/wcag-quick-ref.md) | WCAG 2.2 Level A & AA criteria quick reference |
| [wcag-22-new-criteria.md](references/a11y-audit/wcag-22-new-criteria.md) | New WCAG 2.2 success criteria (Focus Appearance, Target Size, etc.) |
| [aria-patterns.md](references/a11y-audit/aria-patterns.md) | ARIA patterns, keyboard interaction, and live regions |
| [framework-a11y-patterns.md](references/a11y-audit/framework-a11y-patterns.md) | Framework-specific fix patterns (React, Vue, Angular, Svelte, HTML) |
| [color-contrast-guide.md](references/a11y-audit/color-contrast-guide.md) | Color contrast checker details, Tailwind palette mapping, sr-only class |
| [ci-cd-integration.md](references/a11y-audit/ci-cd-integration.md) | GitHub Actions, GitLab CI, Azure DevOps, pre-commit hook configs |
| [audit-report-template.md](references/a11y-audit/audit-report-template.md) | Stakeholder-ready audit report template |
| [testing-checklist.md](references/a11y-audit/testing-checklist.md) | Manual testing checklist (keyboard, screen reader, visual, forms) |
| [examples-by-framework.md](references/a11y-audit/examples-by-framework.md) | Full audit examples for Vue, Angular, Next.js, and Svelte |



## Resources

- [WCAG 2.2 Specification](https://www.w3.org/TR/WCAG22/)
- [WAI-ARIA Authoring Practices 1.2](https://www.w3.org/WAI/ARIA/apg/)
- [Deque axe-core Rules](https://github.com/dequelabs/axe-core/blob/develop/doc/rule-descriptions.md)
- [eslint-plugin-jsx-a11y](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y)
