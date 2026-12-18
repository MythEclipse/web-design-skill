# Next.js: Slug + section link doubling + frontmatter stripping

## Bug 1: Doubled section prefix in hrefs (404 on click)

### Symptom
Clicking any doc link from the homepage / search / "Related" panel returns 404:
`/docs/docs/websocket/contract` instead of `/docs/websocket/contract`.

### Root cause
`listDocuments` returns objects where `slug` already includes the `section`
prefix (e.g. `slug: "docs/websocket/contract"`, `section: "docs"`). The
frontend Link components were generating:
```tsx
href={`/${d.section}/${d.slug}`}   // → /docs/docs/websocket/contract (404!)
```
by prepending the section again.

### Fix
```tsx
href={`/${d.slug}`}   // → /docs/websocket/contract (200)
```

### Affected files (pattern to grep for in other Next.js content UIs)
- `apps/web/app/page.tsx` — homepage doc list links
- `apps/web/app/[section]/[...slug]/page.tsx` — "Related" links
- `apps/web/app/search/page.tsx` — search result links
- `apps/api/src/dashboard.ts` — dashboard search result links (was already correct: `/${h.doc.slug}`)

### Diagnostic
```bash
# Check ALL links from the homepage — all should be 200:
curl -s https://wiki.asepharyana.my.id/ | grep -oE 'href="/(docs|writeups|notes|research)/[^"]*"' | \
  while read -r href; do
    url="https://wiki.asepharyana.my.id${href#href=\"}"
    url="${url%\"}"
    curl -s -o /dev/null -w "%{http_code}  $url\n" "$url"
  done
```

### Prevention
When a `slug` field already contains the section prefix (common in content
systems where the slug is the file path relative to `content/`), DO NOT
prepend `section/` in the href. The `[section]/[...slug]` route captures the
first path segment as `section` and the rest as `slug`, so the URL `/docs/websocket/contract`
maps to `section=docs`, `slug=["websocket","contract"]`, and `fullSlug =
`${section}/${slug.join("/")}`` = `"docs/websocket/contract"` — which matches the DB slug.

## Bug 2: Frontmatter leaking into rendered markdown (raw YAML as text)

### Symptom
Doc pages show raw YAML frontmatter (`id: websocket-contract`, `title: ...`)
as visible plain text between `<hr/>` markers.

### Root cause
`getDocument()` in `@mcpedia/core` used `readFileSync(abs, "utf8")` to read
the on-disk markdown file — returning the **raw** content including the `---`
frontmatter block. The indexer correctly used `parseFile` (gray-matter) to
strip frontmatter, but `getDocument` bypassed it.

### Fix
```ts
// Before (raw, includes frontmatter):
const body = existsSync(abs) ? readFileSync(abs, "utf8") : row.body;

// After (same parser as indexer — strips frontmatter):
const parsed = existsSync(abs) ? parseFile(abs, row.path) : null;
const body = parsed?.body ?? row.body;
```

### Affected surfaces
- Web doc page rendering (ReactMarkdown received frontmatter-laden body)
- MCP `mcpedia://docs/{+slug}` resource (also calls `getDocument`)
- MCP `mcpedia://docs/{+slug}/chunks` resource (also calls `getDocument`)

### Prevention
Every code path that reads a markdown file for display MUST use the same
`parseFile` (gray-matter) parser that the indexer uses. Never `readFileSync`
raw markdown for display. The `body` column in Postgres is already frontmatter-
stripped — if `getDocument` prefers disk over DB, it must still run the parser.
