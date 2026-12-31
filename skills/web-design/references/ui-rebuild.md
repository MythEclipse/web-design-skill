---
name: ui-rebuild
description: "Full-app semantic-token rebuilds, dashboard overhauls, redesign planning, and migration anti-patterns."
---

# UI Rebuild & Redesign Overhaul

Use this module when transforming an **existing** application — a full multi-page semantic-token rebuild, a dashboard structural overhaul, or a pre-rebuild redesign plan. For new pages from scratch, start with `references/design-process.md`.

---

## 1. Pre-Rebuild Planning & Audit

Before changing any code on an existing product:

1. **Mine git history for killed directions:**
   ```bash
   git log --all --oneline -i --grep="revert" --grep="redesign" --grep="design" | head -n 30
   ```
   Never re-propose a visual metaphor or navigation pattern that already got reverted.
2. **Measure the declared-vs-consumed gap:**
   ```bash
   python3 scripts/deadcode-audit.py /path/to/project [src-subdir]
   ```
   Checks unused CSS classes, unimported UI components, unused `package.json` dependencies, and unconsumed API/event types.
3. **Inspect active lint/design gates** (`.oxlintrc.json`, `biome.json`, ESLint) so new styles fit the repository's rules (e.g., no raw hex or inline styles).
4. **Match the user's language** when writing a user-facing redesign plan (keep code identifiers, file paths, and CSS properties in English).

---

## 2. Full-App Semantic-Token Rebuild

When the user asks for a **full UI rebuild** of a multi-page app:

- **Scope rule (non-negotiable):** "full" means **every page and shared component** — auth, settings, admin tables, forms, empty states, error pages, and landing — not just the layout shell. Count page files before starting and report the touched count at the end.
- **Order of work:**
  1. **Inventory** existing hex colors and `dark:` utility twins.
  2. **Define semantic tokens** in plain Tailwind v4 `@theme` (never `@theme inline` for raw color literals — see `references/design-tokens.md`) with `.dark` overrides and `@custom-variant dark (&:where(.dark, .dark *));`:
     ```css
     @import "tailwindcss";
     @custom-variant dark (&:where(.dark, .dark *));
     @theme {
       --color-ground: #f7f5f0; --color-panel: #ffffff; --color-line: #ddd8ce;
       --color-ink: #181815; --color-muted: #57534e;
       --color-accent: #b43e22; --color-on-accent: #ffffff;
     }
     .dark {
       --color-ground: #11110f; --color-panel: #181815; --color-line: #2e2c26;
       --color-ink: #f2efe8; --color-muted: #a6a296;
       --color-accent: #e06d4d; --color-on-accent: #141210;
     }
     ```
  3. **Bulk-migrate** old classes to semantic tokens **longest-first** (`bg-emerald-100 text-emerald-800` before `bg-emerald-50`). Use negative lookbehind on `bg-white` so translucent overlays and SVG artwork stay intact. Never let an earlier replacement emit a string a later rule matches.
  4. **Rebuild the shell & primitives once:** `AppLayout` (sticky header, mobile drawer closing on Escape and route change, theme toggle), `AuthLayout`, `Form` primitives, scrollable tab strips (`overflow-x-auto`), `overflow-x-auto` tables with explicit column widths (`w-full` on name column, `w-px` on numeric/action columns), and `gap-px bg-line` hairline stat strips.
  5. **Rebuild page by page** in batches; run formatter + typecheck + build after each batch.
  6. **Verify in a real browser** at `360px`/`390px`, `768px`, and `1440px`/`1920px` across every reachable route (zero horizontal overflow, full-bleed desktop bands, screenshots, interaction tests, dark-mode toggle).
  7. **Finish clean:** `tsc --noEmit`, lint at **0 errors and 0 warnings**, production build green, no orphaned artwork/assets.

### Bulk-migration pitfalls
- **Primitive/type name collisions:** alias UI components that share names with API types (`import { Panel as PanelBox }`) — never blind-replace `<Panel`.
- **Duplicate `className`:** regex inserts on `<input>` can emit two `className=` attributes; grep after every batch.
- **Non-layout pages** (login, error, welcome) do not inherit shared layout props; pass shell props explicitly or guard with fallbacks.
- **Formatter re-read hygiene:** run your formatter per batch and scope it only to edited files (avoid `biome check --write --unsafe .` sweeping unrelated files into the diff). Inspect `git diff -w --stat` before committing.

---

## 3. Dashboard Overhaul Modes

Choose the mode that matches what the user actually needs:

| Mode | When to Use | Approach |
|---|---|---|
| **Craft on Usable Shell** *(recommended default)* | Daily-use operational tools where users want it "better, sharper, less boring" | Keep familiar navigation (rail/topbar); transform content hierarchy using `references/anti-template-layouts.md` (poster-scale primary readout, rules over cards, data-matched forms), decisive theme, crisp motion, and a mobile lightness gate. |
| **Structural Overhaul** | User explicitly rejects the standard 5-bar dashboard shell ("top bar + left rail + grid + right rail + prompt bar") | Replace the spatial structure with a distinct metaphor. **Confirm radical navigation metaphors (e.g., 3D node graphs) as a reversible branch/PoC first** — all technical checks can pass while users still reject it for daily usability. |
| **Layperson Overhaul** | "Make it understandable to non-experts" | Keep the familiar layout. Add a plain-language narrative hero, single-word verdicts with concrete numbers, inline glossary tooltips, human-formatted chart axes (`$200K`, not `200000`), and demote raw metrics to lower collapsible sections. |

### Scoping & Extending an Overhaul
- **Single-route overhaul:** branch on exact `usePathname()` inside the parent layout (`pathname === '/dashboard' || pathname === '/dashboard/'`) — never `startsWith()` — so sibling routes keep their working shell.
- **Extending an accepted direction:** ship **one atomic commit per route**, reusing established hooks and giving each route one restrained micro-interaction motif (bar-fill reveal, count-up, CSS grid accordion).

---

## 4. Production Rebuild Anti-Patterns

- **SSR snapshot freeze:** Client Components deriving mutable UI state from server props (`initialStatus`) stay frozen after mutations. Seed SWR/TanStack Query with the snapshot and read the **live** hook value; invalidate keys on mutation.
- **Stripping a UI library halfway:** removing a package from `package.json` is not enough — also remove its CSS `@import`, barrel re-exports, and wrapper files under `components/ui/`.
- **Wiring independent controls to one state:** give separate controls (e.g., mic transmit vs. audio listen) their own hook and state slice.
- **Leftover identity strings & directives:** grep for old product names in `<title>`, headings, and `aria-label`. After migrating off Next.js, strip leftover `"use client"` directives.
- **Dead-by-construction error/retry guards:** verify every `instanceof SomeError` guard actually has matching `new SomeError(...)` throws in the real transport layer; count fetch calls (`404 → 1`, `500 → 2`) instead of trusting unit tests that construct fake errors directly.
- **Per-row accessible names:** three table rows with `"Delete"` are identical to screen readers; include the row subject (`"Delete bucket media"`).
- **Trailing-slash active-link bugs:** with `trailingSlash: true`, `usePathname()` returns `/dashboard/`; normalize trailing slashes before checking active nav state.
