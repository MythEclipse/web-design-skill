# Pitfalls, related, callback ownership, nested closure ownership

## Pitfalls

- **Trunk 0.21 — `public/` not auto-copied**: Trunk 0.21's `[[asset]]` dir configuration may not copy `frontend/public/` to the output dir. After `trunk build`, manually copy: `cp -r frontend/public/providers frontend-dist/`. This applies to any static assets (images, fonts, etc.) you want served from the WASM app root.
- **Leptos 0.6 Router — ONE `Routes` only**: Leptos 0.6 only allows a single `<Routes/>` component per app. Nesting `<Routes/>` causes a blank page with the console warning `"You should only render the <Routes/> component once in your app."` Use a layout component with `<Outlet/>` for auth guards or nested layouts instead.
- **Cloning in closures**: In Leptos 0.6, clone the value before the closure if it's used inside `move |_|`. Name the clone with `_edit` suffix pattern: `let p_edit = p.clone();` vs the original `p` used in the template.
- **.into_view()**: Both branches of an `if/else` inside `view! { ... }` must return the same type. Use `view! { ... }.into_view()` on each branch.
- **`class:` syntax**: Leptos 0.6 supports `class:NAME=condition` for conditional class application. No need for `format!()` tricks.
- **EventHandler on checkbox**: Leptos 0.6 CSR uses `on:click` not `on:change` for Toggle components.
- **Props**: Use `#[prop(optional, into)]` for optional component props; Leptos panics at runtime if required props are missing.
- **Closure lifetime in view! macro**: Variables used inside nested closures in `view! { ... }` need `'static` lifetimes. Pattern:
  1. `let results = model_test_results.clone();` — clone the RwSignal, not the HashMap (it lives forever)
  2. Inside the closure, use `results.with(|m| m.get(&key).cloned())` instead of capturing a local HashMap clone
  3. Extract booleans/strings from Option before passing to closures: `let test_ok = test_result.as_ref().map(|r| r.ok).unwrap_or(false);`
  4. For `title=` attributes, clone the string first: `let err_title = r.error.clone().unwrap_or_default();` — Leptos needs `'static` for attributes
- **`ev.stop_propagation()`**: Essential when a clickable card contains clickable children. Every nested button must stop propagation to avoid triggering the parent card's click handler.
- **Multiple `class=` attributes on one element**: Leptos 0.6 supports multiple `class=` attributes — they concat. Use for base classes + conditional: `class="base classes" class=if cond { "extra" } else { "" }`.
- **`disabled=` on buttons**: Works in Leptos CSR. Use `disabled=is_testing` to prevent double-clicks during async operations.
- **Session expiry after server restart**: JWT tokens are generated randomly at startup (`rand::thread_rng()`), so restarting the server invalidates all existing dashboard tokens. The frontend will get 401 and redirect to login — this is expected behavior, not a bug. During active development with frequent server restarts, always expect to re-login after each restart.
- **Server slow startup**: AIRouter runs DB migrations on startup which can take 30+ seconds on slow PostgreSQL connections. Don't assume the server is ready immediately after starting — always health-check with `curl -s http://localhost:3000/health` before testing.
- **`reqwest::Client` test handler**: Prefer `reqwest::Client::new()` or `Client::builder().timeout(...).build().unwrap_or_else(|_| Client::new())` — `build()` can fail with TLS "builder error" in some environments.
- **Free provider base URLs**: Some providers (opencode_free, mimo_free) store empty `base_url` in DB because their URLs are hardcoded in the implementation. Test endpoints must map these explicitly: `match row.provider_type.as_str() { "opencode_free" => "https://opencode.ai/zen/v1", ... }`.
- **External API 403 vs internal auth error**: When a test endpoint returns an error, distinguish between AIRouter's auth middleware rejecting the request (HTTP 401 "Invalid or missing API key") vs the upstream provider API rejecting the test call (e.g. mimo returns HTTP 403 "Illegal access"). The backend test handler wraps upstream errors in `{ ok: false, error: "HTTP 403: ..." }` — this is NOT a bug in AIRouter, it's the external API blocking the request (IP block, model unavailable, geo-restriction, etc.). Always verify by testing with `curl` from the server: `curl -s -X POST http://localhost:3000/api/dashboard/providers/{id}/test -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" -d '{"model":"..."}'`. If the response has `"ok": false` with an upstream HTTP status, the problem is at the provider, not our middleware.
- **Server slow startup**: AIRouter runs DB migrations on startup which can take 30+ seconds on slow PostgreSQL connections. Don't assume the server is ready immediately after starting — always health-check with `curl -s http://localhost:3000/health` before testing.
- **Session expiry after server restart**: JWT tokens are generated randomly at startup (`rand::thread_rng()`), so restarting the server invalidates all existing dashboard tokens. The frontend will get 401 and redirect to login — this is expected behavior, not a bug.

### Free Providers with Custom Auth (MiMo Free / Opencode Free)

Free providers that require JWT bootstrap authentication (no plain API key) need special handling. **MiMo Free** uses a fingerprint → bootstrap → JWT flow:

1. **Fingerprint**: `sha256(hostname|os|arch|user)` — stable per machine, computed via `sha2::{Sha256, Digest}` + `hex::encode`
2. **Bootstrap**: `POST https://api.xiaomimimo.com/api/free-ai/bootstrap` with `{"client": "<fingerprint>"}` → receives `{"jwt": "..."}`
3. **Cache**: JWT cached in memory for 1h via `Mutex<Option<CachedJwt>>`, auto-refresh on expiry (conservative 300s buffer before expiry)
4. **Chat headers**: `Authorization: Bearer ***, `X-Mimo-Source: mimocode-cli-free`, `x-session-affinity: ses_<24-char random>`, `Accept: text/event-stream` (streaming) or `application/json`
5. **Anti-abuse marker**: System message `"You are MiMoCode, an interactive CLI tool that helps users with software engineering tasks."` must be present — without it, API returns 403 "Illegal access"
6. **Endpoint**: `https://api.xiaomimimo.com/api/free-ai/openai/chat` — NOT `/v1/chat/completions` (already full URL)
7. **Model**: `mimo-auto`
8. **403 retry**: On 403 response, auto-refresh JWT and retry once
9. **Rate limit / expiry**: If JWT expires or rate-limited, just regenerate via bootstrap

Implementation pattern in `src/provider/mimo_free.rs`:
- Struct fields include `jwt_cache: Mutex<Option<CachedJwt>>`
- `get_jwt()` — check cache first, bootstrap on miss/expiry
- `refresh_jwt()` — force-rebootstrap (called on 403 retry)
- `send_with_auth(body)` — common helper: get JWT, POST with headers, retry on 403
- Both `chat_completion` and `chat_completion_stream` delegate to `send_with_auth`

**Pitfall**: MiMo's base URL is the **full chat endpoint** (`/api/free-ai/openai/chat`), not a base URL. Test endpoints and route handlers must NOT append `/chat/completions` to it. Always special-case `mimo_free` (and similar providers with hardcoded full endpoints) in URL construction.
- **Fingerprint in test endpoint**: The dashboard `test_provider` handler also needs the full MiMo auth flow (bootstrap JWT, system marker, special headers) — not just a simple Bearer token header. This is duplicated between the provider implementation and the test handler.
- **URL scheme handling**: User-configured `base_url` may lack `http://` or `https://` prefix. Always check and prepend: `if !url.starts_with("http") { url = format!("https://{}", url); }`.
- **Auth key pattern (Axum backends)**: API keys are stored as SHA-256 hashes in DB (`api_keys.key_hash`) using `sha2::Sha256`. Validation happens by hashing the incoming Bearer token and comparing against stored hashes. If auth fails after DB key update, restart the server (hashes load at startup via `load_key_hashes()`).
- **`move` closures capture by value**: A variable captured in a `move` closure inside `view!` is no longer available outside the closure. Clone before the closure to keep a copy for the outer scope.

## Related

- `skill_view('web-design', 'references/html-prototypes-and-decks.md')` — for creating one-off HTML/CSS mockups
- for SVG architecture diagrams use the `architecture-diagram` skill (not part of web-design)
## Callback Ownership in Components (`Box<dyn Fn>` vs `Rc<dyn Fn>`)

When a component receives `Box<dyn Fn(...)>` callbacks as props and needs to use them in nested closures inside `view!`, you hit a fundamental Rust limitation: **`Box<dyn Fn>` does not implement `Clone`**.

Without cloning, nested `move |_|` closures consume the callback from the outer `move ||` closure, making the outer closure `FnOnce` — which the `view!` macro rejects because child closures must be `Fn` (called reactively on every render).

### The Workaround: Convert to `Rc<dyn Fn>` on Receipt

```rust
use std::rc::Rc;

#[component]
pub fn MyCard(
    on_save: Box<dyn Fn(String) + 'static>,
    on_delete: Box<dyn Fn(String) + 'static>,
) -> impl IntoView {
    // Convert to Rc immediately — Rc implements Clone
    let on_save: Rc<dyn Fn(String) + 'static> = Rc::from(on_save);
    let on_delete: Rc<dyn Fn(String) + 'static> = Rc::from(on_delete);

    // Now clone before each inner move |_| closure
    view! {
        <div>
            <button on:click=move|_| on_delete("item".to_string())>"Delete"</button>
            {move || {
                let on_save = on_save.clone();  // Rc::clone — works
                view! {
                    <button on:click=move|_| on_save("data".to_string())>"Save"</button>
                }
            }}
        </div>
    }
}
```

### The `Fn` vs `FnOnce` Trap

The `view!` macro requires child closures (`{move || { ... }}`) to implement `Fn`. An outer `move ||` closure that captures a non-`Copy` type (`String`, `Box<dyn Fn>`, `Vec`) and then also passes it to an inner `move|_|` (event handler) closure will degrade to `FnOnce` — the inner `move` tries to take ownership from the outer `move`, which can only happen once.

**Fix**: Clone the value inside the outer closure body, before the inner `move` closure:

```rust
// BROKEN — outer becomes FnOnce because inner move takes ownership
{move || {
    <button on:click=move|_| some_callback(name.clone())>...
}}
// name is String, captured by outer move ||, then inner move |_|
// takes ownership — outer becomes FnOnce

// FIXED — clone on the outer side, only the clone is moved inside
{move || {
    let name = name.clone();    // clone HERE, in outer closure body
    <button on:click=move|_| some_callback(name.clone())>...
}}
// name is cloned in outer scope — the inner move |_| captures the local clone
```

### Deeply Nested `view!` → Extract to Sub-component

When the `view!` macro reaches extreme nesting depth (interleaved `view!`, `{if}`, `{move ||}`, `.map()`, conditional blocks), the Rust parser may hit limits with E0765 (unterminated double quote string) or similar parsing errors in the generated macro expansion.

**Fix**: Extract deep content into a separate `#[component]` sub-component. Each component gets its own clean `view!` invocation, breaking the nesting chain:

```rust
// Extract deeply nested expanded card content
#[component]
fn ExpandedCardContent(
    ptype: String,
    pid: String,
    models: Vec<String>,
    on_test: Rc<dyn Fn(String, String) + 'static>,
) -> impl IntoView {
    view! {
        <div class="space-y-1 text-xs">
            {models.into_iter().map(|m| {
                view! {
                    <button on:click=move|_| on_test(pid.clone(), m.clone())>
                        {m}
                    </button>
                }
            }).collect::<Vec<_>>()}
        </div>
    }
}

// Parent just references the sub-component
view! {
    <div class="card">
        <ExpandedCardContent
            ptype=ptype.clone()
            pid=pid.clone()
            models=models.clone()
            on_test=on_test.clone()
        />
    </div>
}
```

**Rule of thumb**: If the expanded section inside `{move || { ... }}` exceeds ~15 lines of view! content, extract to a component. This also improves compilation performance and reduces the chance of parser edge cases.

### Verifying closure types in view!

When the compiler gives `E0525: expected a closure that implements Fn, but this closure only implements FnOnce`, the culprit is almost always an outer `{move || { ... }}` child closure in `view!` capturing a non-`Copy` type that an inner `move |_|` handler also uses.

Use the `Rc` workaround for callbacks and the "clone before inner move" pattern for strings/vecs to keep the outer closure `Fn`.

## Nested Closure Ownership Pattern

In nested `.map()` closures inside `view!`, variables captured by `move` are consumed. Clone before each closure scope:

```rust
items.into_iter().map(|p| {
    let pid  = p.id.clone();   // outer scope
    let pid2 = pid.clone();    // for inner model loop
    let pid3 = pid.clone();    // for delete button (separate move closure)

    view! {
        <div on:click=move|_| { /* uses pid */ }>
            {models.into_iter().map(|m| {
                let pid_test = pid2.clone();  // clone INSIDE the map closure
                let mdl = m.clone();
                view! {
                    <button on:click=move|_| { handle_test(&pid_test, &mdl); }>
                    // pid_test is moved here — pid2 still available for outer scope
                }
            }).collect::<Vec<_>>()}
            <button on:click=move|_| { delete_id.set(Some(pid3.clone())); }>
            // pid3 is a separate clone — doesn't conflict with pid2
        </div>
    }
})
```

**Rule**: Each `move|ev|` closure consumes its captured variables. If the same value is used in multiple closures, create a separate `.clone()` for each.
