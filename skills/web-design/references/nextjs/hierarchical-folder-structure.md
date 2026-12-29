# Next.js App Router: Hierarchical Folder Structure (GitHub-style)

## When to Use

When building content-heavy sites (docs, wikis, CTF writeup archives) with the
Next.js App Router where you need **nested folder browsing** — e.g.
`/section/folder/subfolder/doc` with folder index pages at every level, like
GitHub's file tree.

## The Problem

The default Next.js catch-all route `[section]/[...slug]/page.tsx` requires at least
one slug segment. Navigating to `/writeups/ctf` (a folder, not a doc) returns 404
because there's no file at `writeups/ctf.md`. The sidebar also tends to show a flat
list, not a tree.

## The Pattern

### 1. Path Classification (content-driven, not config)

Use a helper that inspects the **document paths** in your DB/content store to
classify any URL path as `"doc"`, `"folder"`, or `"none"`:

```typescript
function classifyPath(docPaths: string[], path: string): "doc" | "folder" | "none" {
  const dotMd = `${path}.md`;
  if (docPaths.includes(dotMd)) return "doc";        // leaf document
  const prefix = `${path}/`;
  if (docPaths.some((p) => p.startsWith(prefix))) return "folder";  // parent of docs
  return "none";
}
```

Key insight: **a path is a folder if and only if other doc paths start with it.**
No config maps needed — content placement determines the structure.

### 2. Dual-Purpose Catch-All Route

In `[section]/[...slug]/page.tsx`, classify the incoming path at the top:

```tsx
if (classifyPath(docPaths, fullSlug) === "folder") {
  return <FolderIndexPage ... />;
}
// else: leaf doc (existing behavior)
```

### 3. Folder Index Component

Lists immediate subfolders (📁) + leaf docs (📄) under the current folder.
Group children by checking if `relPath.split("/")` has more parts after the
first segment — if yes, the first segment is a subfolder.

### 4. Section Index Pages (`[section]/page.tsx`)

Build a folder tree from flat doc slugs. Each doc's path splits into nested
`TreeNode` objects. Render recursively with indentation.

### 5. Hierarchical Sidebar (Client Component)

Same tree, but `"use client"` and fetched via `/api/docs` at runtime to avoid
SSG DB connections. Indent via `marginLeft: ${depth * 12}px`. Sort folders
before docs.

### 6. DocForm Parent Folder Picker

Dropdown populated from `extractFoldersForSection()` + text input for the leaf
slug. Resolved slug = `parentFolder ? `${parentFolder}/${slugInput}` : slugInput`.

## Gotchas / Pitfalls

- **Trailing slashes:** Next.js redirects `/folder/` → `/folder` (308). Use
  non-trailing-slash hrefs consistently to avoid redirect loops.
- **`_index.md` files:** Become regular documents. If you want them to render
  as the folder's "about" page, check for `_index` slug in the folder handler.
- **Catch-all ordering:** `[section]/page.tsx` matches before
  `[section]/[...slug]/page.tsx` — they coexist correctly.
- **SSG vs dynamic:** Folder classification requires runtime doc paths. Use
  `dynamic = "force-dynamic"` or fetch at build.
- **Sidebar client fetch:** Keep as `"use client"` fetching `/api/docs` — avoids
  SSG DB connection failures in CI (no DB during `next build`).


---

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
