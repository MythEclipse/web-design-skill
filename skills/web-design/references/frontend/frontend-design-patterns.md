# Frontend Design Patterns — MCPedia & Reusable UI Systems

## Overview

This skill captures proven UI patterns for content-first knowledge bases (like MCPedia). It is **not** a session-specific fix — it is a class-level skill meant to be reused across projects that share these characteristics:

- Content stored in Postgres/DB with `section`, `type`, `title`, `tags`, `path`, `updatedAt` fields
- Need hierarchical folder tree UI (sidebar / left navigation)
- Section definitions should be **content-driven**, not hardcoded
- Client components must avoid `node:fs` imports (use config entrypoints that re-export Node-free modules)
- Dynamic field badges must exclude `body` from `STANDARD_KEYS` to prevent rendering as a custom badge

## Core Patterns

### 1. Centralize Section Config (Avoid Hardcoding)

**Never** hardcode `SECTIONS`, `SECTION_LABEL`, or `SECTION_ICON` arrays in UI files. Instead:

- Create `packages/config/src/sections.ts` with `SECTIONS`, `SECTIONS_BY_ID`, `SECTION_IDS` — **no `node:fs` imports**
- Add `"./sections"` entry to `package.json` exports: `"./sections": "./src/sections.ts"`
- Client components import from `@mcpedia/config/sections` (bypasses `index.ts` which has `node:fs`)
- Server components import from `@mcpedia/config` (full env/fs is fine server-side)

**Files modified by this pattern:**
- `layout.tsx` — `{SECTIONS.map(...)}` from `@mcpedia/config/sections`
- `page.tsx` (homepage) — `{SECTIONS.map(...)}` from `@mcpedia/config/sections`
- `[section]/page.tsx` — `SECTIONS` import from `@mcpedia/config/sections`
- `[section]/[...slug]/page.tsx` — `SECTIONS_BY_ID` import from `@mcpedia/config/sections`
- `create/page.tsx` — `SECTIONS` import from `@mcpedia/config/sections`
- `Sidebar.tsx` — `{SECTIONS}` from `@mcpedia/config/sections`

### 2. Tree-Style Sidebar with Depth Cues

**Never** render a flat list of links as "sidebar." Use a recursive tree component with visual hierarchy:

- **Indentation:** `ml-5 border-l border-[#1f2022] pl-2` per level (20px margin + left border)
- **Section separators:** `border-b border-[#141516] pb-2` between sections
- **Folder icons:** `📁` for folders with `docCount` badge; `📄` for leaf docs
- **Active state:** `text-[#7170ff] bg-[#191a1b]` when `pathname === `/${node.slug}``
- **Child-active state:** `text-[#d0d6e0]` when pathname starts with `/${node.slug}/`
- **Sorting:** folders first (alphabetical), then docs (alphabetically)

**Recursive render function** (key insight): pass `depth + 1` when recursing, not `0`. This is the most common bug — children always at depth 0, so indentation never increases.

**Files modified by this pattern:**
- `Sidebar.tsx` — full recursive `renderTreeNode(depth + 1, ...)` with `border-l` + `ml-5`

### 3. Use Doc Titles from DB, Not Path Segments

**Never** derive doc titles from URL path segments alone (e.g., `_index` → " Index" from `"_".split(`[-_]`)). Instead:

- Fetch docs via `/api/docs` (or `listDocuments()` in server component)
- Use `doc.title` from the DB record for the tree node's `title`
- If a doc has no explicit title (rare), fall back to `slugToTitle(segment)` — which filters empty segments

**Key file:** `page.tsx` `buildFolderTree(docs, section)` — uses `doc.title` from DB records

### 4. STANDARD_KEYS Must Include `body`

When rendering dynamic field badges on a doc page, **always** include `"body"` in the `STANDARD_KEYS` Set:

```ts
const STANDARD_KEYS = new Set([
  "id", "slug", "title", "type", "section", "status",
  "author", "tags", "path", "createdAt", "updatedAt",
  "extraFields", "body",  // ← CRITICAL: prevents body from becoming a badge
]);
```

**Why:** Without `body` in `STANDARD_KEYS`, the `body` field falls through into the `CustomFieldBadges` component and renders as `title="Body"` badge with the document body text — a broken visual.

**Key file:** `[section]/[...slug]/page.tsx` — `STANDARD_KEYS` set

### 5. Client-Safe Config Imports

**Problem:** `@mcpedia/config`'s `index.ts` uses `node:fs` at top level (for `loadDotEnv()`). When a **client** component imports `{ SECTIONS } from "@mcpedia/config"`, Turbopack bundles the `fs` code into the client chunk, breaking `next build`.

**Solution:** Export a client-safe entrypoint:

1. Create `packages/config/src/sections.ts` — Node-free, exports `SECTIONS`, `SECTIONS_BY_ID`, `SECTION_IDS`, `SectionConfig`
2. Add to `package.json`: `"exports": { ".": "./src/index.ts", "./sections": "./src/sections.ts" }`
3. Client components: `import { SECTIONS } from "@mcpedia/config/sections"`
4. Server components: `import { SECTIONS } from "@mcpedia/config"` (works fine server-side)

### 6. Section Descriptions from Config, Not Inline

**Never** inline the section description array. Always pull from the centralized config:

```tsx
{SECTIONS.map((s) => (
  <div key={s.id} className="...">