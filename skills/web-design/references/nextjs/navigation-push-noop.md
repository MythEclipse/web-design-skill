# Next.js App Router: `router.push` / `next/link` silent no-op in standalone builds

## Symptom
Sidebar / command-palette navigation "does nothing" — clicking a nav item keeps the
same URL and same page content. **No console error.** Both `next/link` and
`router.push` fail (they share the same client router).

Frontend built with `output: "standalone"` + `trailingSlash: true` in
`next.config`. On the deployed standalone server, `window.next.router.push()`
exists as a function but is a **no-op**: it does not change `location.href`.
Because `next/link` calls `e.preventDefault()` then `router.push()`, and the push
silently fails, the native anchor fallback never fires → navigation looks dead.

- `window.next.router.push('/messages/')` → `location.href` unchanged after 1.5s.
- `document.createElement('a'); a.href='/messages/'; a.click()` → navigates fine.
- A `<a href>` rendered BY `next/link` → does nothing (interception + dead push).

## Fix (reliable, low-risk)
Use **plain `<a href>` anchors** for navigation instead of `next/link` /
`router.push` when the router is unreliable in the target build. Verified working
on every route.

```tsx
// NavRail — plain anchor, NOT next/link
function NavItem({ href, label, active, Icon }: NavItemProps) {
  return (
    <a
      href={href}
      aria-label={label}
      aria-current={active ? "page" : undefined}
      className={cn(
        "group relative flex size-11 items-center justify-center rounded-[13px] transition-all",
        active ? "bg-signal/15 text-signal" : "text-ink-faint hover:bg-white/5 hover:text-ink-soft",
      )}
    >
      {active && <span className="absolute -left-3 h-6 w-1 rounded-full bg-signal" />}
      <Icon className="size-[18px]" strokeWidth={active ? 2.4 : 2} />
    </a>
  );
}
```
Command palette nav entries: render `<a href={c.href}>` instead of `<Link>`;
keep `onClick={() => setOpen(false)}` to close the palette.

Caveat: plain `<a>` causes a full page reload (no client transition). For a
dashboard SPA behind fast SSR this is acceptable. If SPA transitions are required,
fix the underlying router instead of forcing `<a>`.

## Diagnostic recipe (browser console)
```js
// 1) Does push work at all?
const before = location.href;
window.next.router.push('/messages/');
await new Promise(r => setTimeout(r, 1500));
console.log(location.href === before ? 'PUSH BROKEN' : 'push ok');

// 2) Does a raw anchor work? (if yes but push didn't → router is the problem)
const a = document.createElement('a'); a.href = '/messages/'; document.body.appendChild(a);
a.click();
```

## Hypothesis (not confirmed root)
Next 16 standalone + `trailingSlash: true` can leave the App Router's client
navigation unable to resolve RSC requests against the standalone server. The plain
`<a>` above sidesteps the router entirely. If you must keep `next/link`, investigate
the standalone server's RSC payload handling and `trailingSlash` normalization —
but `<a href>` is the reliable path.
