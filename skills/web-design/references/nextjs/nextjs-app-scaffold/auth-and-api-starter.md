# Next.js starter — verified file skeletons (Next 16, Bun 1.3, Tailwind v4)

Concrete, version-verified shapes from the 2026-09 scaffold session. Adapt to
newer majors after checking the pitfalls in SKILL.md.

## providers.tsx (client, mounted in app/layout.tsx)

```tsx
"use client";
import * as React from "react";
import { QueryClientProvider } from "@tanstack/react-query";
import { ThemeProvider } from "next-themes";
import { NuqsAdapter } from "nuqs/adapters/next/app";
import { TooltipProvider } from "@/components/ui/tooltip";
import { Toaster } from "@/components/ui/sonner";
import { getQueryClient } from "@/lib/query-client";

export function Providers({ children }: { children: React.ReactNode }) {
  const queryClient = React.useMemo(() => getQueryClient(), []);
  return (
    <QueryClientProvider client={queryClient}>
      <ThemeProvider attribute="class" defaultTheme="system" enableSystem
        disableTransitionOnChange>
        <NuqsAdapter>
          <TooltipProvider delay={0}>
            {children}
            <Toaster richColors closeButton position="bottom-right" />
          </TooltipProvider>
        </NuqsAdapter>
      </ThemeProvider>
    </QueryClientProvider>
  );
}
```

Layout: `<html suppressHydrationWarning>` + `<body><Providers>{children}</Providers></body>`.

## lib/query-client.ts — per-request server / shared browser

```ts
import { isServer, QueryClient } from "@tanstack/react-query";
function makeQueryClient() {
  return new QueryClient({ defaultOptions: { queries: {
    staleTime: 60_000, gcTime: 5 * 60_000,
    refetchOnWindowFocus: false, retry: 1 } } });
}
let browserQueryClient: QueryClient | undefined;
export function getQueryClient() {
  if (isServer) return makeQueryClient();
  return (browserQueryClient ??= makeQueryClient());
}
```

## lib/auth.ts (better-auth 1.7, no DB)

```ts
import { betterAuth } from "better-auth/minimal";
import { memoryAdapter } from "better-auth/adapters/memory";

export const auth = betterAuth({
  database: memoryAdapter({}),   // swap to drizzleAdapter(db, {provider:"pg"}) when DB exists
  secret: process.env.BETTER_AUTH_SECRET,
  baseURL: process.env.BETTER_AUTH_URL,
  emailAndPassword: { enabled: true },
  session: { expiresIn: 60*60*24*7, updateAge: 60*60*24,
    cookieCache: { enabled: true, maxAge: 5*60 } },
  advanced: { cookiePrefix: "nextjs-template" },
});
export type Session = typeof auth.$Infer.Session;
```

`app/api/auth/[...all]/route.ts`: `export const { GET, POST } = toNextJsHandler(auth)`
(from `better-auth/next-js`).

Client (`lib/auth-client.ts`): `createAuthClient({ baseURL: process.env.NEXT_PUBLIC_BETTER_AUTH_URL ?? "http://localhost:3000" })`,
re-export `useSession, signIn, signUp, signOut`.

## lib/http.ts (ky 2 — note `prefix`)

```ts
import ky from "ky";
export const apiClient = ky.create({
  prefix: "/api",            // ky 2: NOT prefixUrl
  timeout: 15_000,
  retry: { limit: 2, methods: ["get"], statusCodes: [408,429,500,502,503,504] },
});
// helpers: get/post/put/patch/delete → apiClient.<m>(url, {json: body}).json<T>()
```

## app/api/openapi/route.ts (static OpenAPI doc, dynamic)

`export const dynamic = "force-dynamic"`; return `NextResponse.json({ openapi:
"3.1.0", info: {...}, paths: {...} })`. Minimal `paths`: `/api/health` (get,
operationId `getHealth`) + `/api/auth/{action}` (path param) → describes all
your routes. Codegen: `bunx openapi-typescript http://localhost:3000/api/openapi
-o types/api.ts` (dev server must run; see SKILL.md port pitfall).

Typed client: `createClient<paths>({ baseUrl: "/" })` from openapi-fetch.

## CodeBlock (shiki 4, async server component)

```tsx
import { codeToHtml } from "shiki";
export async function CodeBlock({ code, lang = "text", theme = "github-dark", className }) {
  const html = await codeToHtml(code, { lang, theme });
  return <div className={className} dangerouslySetInnerHTML={{ __html: html }} />;
}
```

Shiki escapes input → innerHTML is safe (no sanitizer).

## Dockerfile (standalone, multi-stage)

```dockerfile
FROM oven/bun:1.3.14 AS base
WORKDIR /app
FROM base AS deps
COPY package.json bun.lock ./
RUN bun install --frozen-lockfile
FROM base AS builder
COPY --from=deps /app/node_modules ./node_modules
COPY . .
ENV NEXT_TELEMETRY_DISABLED=1
RUN bun run build
FROM base AS runner
ENV NODE_ENV=production NEXT_TELEMETRY_DISABLED=1
RUN addgroup --system --gid 1001 nodejs && adduser --system --uid 1001 nextjs
COPY --from=builder /app/public ./public
COPY --from=builder --chown=nextjs:nodejs /app/.next/standalone ./
COPY --from=builder --chown=nextjs:nodejs /app/.next/static ./.next/static
USER nextjs
EXPOSE 3000
ENV PORT=3000 HOSTNAME=0.0.0.0
CMD ["node", "server.js"]
```

Requires `output: "standalone"` in next.config.ts. `.dockerignore` must NOT
exclude app/components/lib (builder needs source); exclude node_modules, .next,
coverage, .git, .env*, .planning, *.log.

## E2E + CI quick shapes

- playwright.config: `use.baseURL: "http://127.0.0.1:3100"`,
  `webServer: { command: "PORT=3100 bun run dev", url: "http://127.0.0.1:3100",
  reuseExistingServer: !process.env.CI }`.
- GitHub Actions: checkout@v5 → oven-sh/setup-bun@v2 (`bun-version: 1.3.14`)
  → `bun install --frozen-lockfile` → `bun run lint && bun run typecheck &&
  bun run test && bun run build && bun run format:check`. Concurrency group
  `ci-${{ github.ref }}` + `cancel-in-progress: true`.
