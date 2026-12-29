# Verifying a Next.js standalone build locally (without CI)

`next build` with `output: "standalone"` produces `.next/standalone/server.js`.
Two gotchas make you think the app is "broken" when it isn't:

## Gotcha 1: CSS / static 404
The standalone output expects `static/` and `public/` copied next to it:
```bash
cp -r .next/static .next/standalone/.next/static
cp -r public .next/standalone/public   # only if the app uses /public
```
Without this, `/_next/static/chunks/*.css` returns 404 and every page renders
**unstyled** (looks like a naked/broken HTML doc). That is a test-harness artifact,
NOT an app bug — the real deployed build has these assets.

## Gotcha 2: stale server on the test port
A previous `node server.js` on the same port (e.g. 4199) may not have actually
died. Your newly `cp`'d build won't be served — you'll test OLD code.

```bash
# before starting the new server
ss -tlnp 2>/dev/null | grep 4199        # find the pid holding the port
kill -9 <pid>
```
Note: `process(action="kill")` may report "already_exited" because of a zsh
gitstatus init error in the wrapper, but the underlying node process can still be
alive and holding the port. Trust `ss`, not just the kill response.

## Run
```bash
cd .next/standalone && PORT=4199 HOSTNAME=127.0.0.1 node server.js
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:4199/<route>/
```

## Don't confuse RSC 404 with a real 404
App Router streams the not-found boundary (`<title>404: This page could not be
found.</title>`) into EVERY RSC payload. Raw HTML / accessibility-snapshot output
will contain that string on pages that are actually fine. Judge by the rendered UI
(browser screenshot or snapshot of real headings), not by the presence of the 404
string in the raw HTML.
