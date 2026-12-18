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
