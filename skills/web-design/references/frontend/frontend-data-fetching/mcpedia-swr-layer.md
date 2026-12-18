# MCPedia SWR data layer — file map & cache keys

## Files
- `apps/web/app/lib/fetcher.ts` — `fetcher<T>(url)` throws `FetchError(status, info)` on !ok; used as SWR fetcher.
- `apps/web/app/lib/swr.tsx` — `"use client"` SWRProvider: dedupingInterval 4000, focusThrottle 10000, revalidateOnFocus true, no retry.
- `apps/web/app/lib/api.ts` — typed wrappers around fetcher for each endpoint.
- `apps/web/app/hooks/*` — one hook per endpoint, typed returns {data,isLoading,isValidating,error,mutate}.
- `apps/web/app/layout.tsx` — wraps content in <SWRProvider>.
- `apps/web/next.config.ts` — serverExternalPackages includes @mcpedia/core, @mcpedia/db, @mcpedia/config, @mcpedia/parser, @mcpedia/search, @mcpedia/queue.

## API routes (all force-dynamic, proxy to @mcpedia/core)
- GET /api/sections → listSections()
- GET /api/docs?section=&status= → listDocuments() with filters
- GET /api/search?q=&mode=&section=&limit= → search.service
- GET /api/related?slug=&limit= → getRelated()
- GET /api/revisions?slug=&limit= → listRevisions()
- GET /api/tags?limit= → GROUP BY tags aggregation
- GET /api/queue/status → BullMQ counts (fallback zeros when Redis unavailable)

## Cache keys
- "/api/sections"
- "/api/docs" (with query suffix when filtered)
- ["search", q, mode, section] — null when !q
- "/api/related?slug=..."
- "/api/revisions?slug=..."
- "/api/queue/status" (poll 5s)

## Mutation invalidation
After POST/PUT /api/docs: mutate("/api/docs"), mutate("/api/sections"), mutate(k => k[0]==="search").
After POST /api/revisions/restore: mutate(k => String(k).includes("/api/revisions")) + router.refresh().

## Components
- SearchBar, DocumentCard, SectionCard, TagCloud, QueueBadge, EmptyState — presentational, no fetch inside.
- RelatedGrid, RevisionList — `"use client"` SWR islands.
- Dashboard: RSC page + QueueStrip + TagCloud islands.
