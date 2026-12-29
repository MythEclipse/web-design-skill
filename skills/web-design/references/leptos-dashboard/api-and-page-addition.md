# API fetch pattern, full-stack page addition checklist, backend test endpoint

## API Fetch Pattern

Leptos CSR uses `web_sys::Request` directly (no axios/fetch wrapper):

```rust
pub async fn fetch_dashboard() -> Result<DashboardData, String> {
    let window = web_sys::window().ok_or("No window")?;
    let opts = web_sys::RequestInit::new();
    opts.set_method("GET");
    opts.set_mode(web_sys::RequestMode::Cors);
    let request = web_sys::Request::new_with_str_and_init("/api/dashboard", &opts)
        .map_err(|e| format!("{:?}", e))?;
    request.headers().set("Authorization", "Bearer ***")
        .map_err(|e| format!("{:?}", e))?;
    let resp = wasm_bindgen_futures::JsFuture::from(window.fetch_with_request(&request))
        .await.map_err(|e| format!("{:?}", e))?;
    let resp: web_sys::Response = wasm_bindgen::JsCast::dyn_into(resp).map_err(|_| "Type error")?;
    let json = wasm_bindgen_futures::JsFuture::from(resp.json().map_err(|e| format!("{:?}", e))?)
        .await.map_err(|e| format!("{:?}", e))?;
    serde_wasm_bindgen::from_value::<T>(json).map_err(|e| format!("{:?}", e))
}
```
## Full-Stack Page Addition Checklist (Frontend + Backend)

Adding a new page/tab to a Leptos CSR dashboard requires touching **7 files** across frontend and backend. Use this checklist end-to-end:

### Frontend (5 files)

| # | File | Action |
|---|------|--------|
| 1 | `frontend/src/pages/{name}.rs` | Create page component with `#[component] pub fn {Name}Page() -> impl IntoView` |
| 2 | `frontend/src/pages/mod.rs` | Add `pub mod {name};` |
| 3 | `frontend/src/app.rs` | Add `<Route path="{name}" view= move \|\| view! { <PanelBoundary label=\"{Label}\"><{Name}Page/></PanelBoundary> }/>` inside `AuthenticatedLayout` |
| 4 | `frontend/src/app.rs` | Add `use crate::pages::{name}::{Name}Page;` in the import section |
| 5 | `frontend/src/components/sidebar.rs` | Add `("{path}", "{Label}", "{svg_path}")` entry in `nav_items` vec (after Settings, before Logout) |

### API Layer (1 file)

| # | File | Action |
|---|------|--------|
| 6 | `frontend/src/api/mod.rs` | Add `pub async fn {action}() -> Result<..., String>` function using `api_request::<T>(...)` |

### Backend (2 files)

| # | File | Action |
|---|------|--------|
| 7 | `src/api/dashboard/{name}.rs` | Create module with `pub fn routes() -> axum::Router<Arc<AppState>>` + handler function(s) |
| 8 | `src/api/dashboard/mod.rs` | Add `pub mod {name};` + `.merge({name}::routes())` in the `routes()` function |

### Backend module skeleton

```rust
// src/api/dashboard/{name}.rs
use std::sync::Arc;
use axum::{Router, routing::{get, post}, Json};
use crate::server::app::AppState;

pub fn routes() -> axum::Router<Arc<AppState>> {
    axum::Router::new()
        .route("/api/dashboard/{name}/{action}", post(handler_fn))
}

async fn handler_fn(
    axum::extract::State(state): axum::extract::State<Arc<AppState>>,
) -> Result<Json<serde_json::Value>, (axum::http::StatusCode, Json<serde_json::Value>)> {
    // ...
    Ok(Json(serde_json::json!({ "status": "ok" })))
}
```

### Backend module registration

```rust
// In src/api/dashboard/mod.rs — add `pub mod {name};` above the `use` block,
// then add `.merge({name}::routes())` inside the `routes()` function:
pub fn routes(state: Arc<AppState>) -> Router<Arc<AppState>> {
    Router::new()
        .merge(metrics::routes())
        .merge(providers::routes())
        // ... existing merges ...
        .merge({name}::routes())  // ADD THIS
}
```

**Pitfall**: Backend `routes()` functions in dashboard modules take **no arguments** (they get `state` indirectly via `Router`'s generics). The `mod.rs` `routes()` function wraps them all. Some handlers need `State(state)` extracted directly — this is available because the main router in `app.rs` calls `.with_state(state)`.
## Adding a Backend Test Endpoint

When adding a model/provider test endpoint to an Axum backend:

### 1. Types

```rust
// In api/dashboard/types.rs
#[derive(Debug, Deserialize)]
pub struct TestProviderRequest {
    pub model: String,
}

#[derive(Debug, Serialize)]
pub struct TestProviderResponse {
    pub ok: bool,
    pub latency_ms: u64,
    pub model: String,
    pub error: Option<String>,
}
```

### 2. Route

```rust
// In providers.rs — add `post` to routing import and register route:
use axum::routing::{get, post};

pub fn routes() -> axum::Router<Arc<AppState>> {
    axum::Router::new()
        .route("/api/dashboard/providers", get(list_providers).post(create_provider))
        .route("/api/dashboard/providers/{id}", get(get_provider).put(update_provider).delete(delete_provider))
        .route("/api/dashboard/providers/{id}/test", post(test_provider))  // ADD
}
```

### 3. Handler Pattern

```rust
async fn test_provider(
    State(state): State<Arc<AppState>>,
    Path(id): Path<Uuid>,
    Json(body): Json<TestProviderRequest>,
) -> Result<Json<TestProviderResponse>, (StatusCode, Json<serde_json::Value>)> {
    use crate::entities::provider;
    let row = provider::Entity::find_by_id(id).one(&state.db).await
        .map_err(|_| err_500("Database error"))?
        .ok_or_else(|| err_404("Provider not found"))?;

    // Use Client::new() — builder().build() can fail with TLS/backend errors
    // in some environments ("builder error"), Client::new() is more robust.
    let client = reqwest::Client::builder()
        .timeout(std::time::Duration::from_secs(15))
        .build()
        .unwrap_or_else(|_| reqwest::Client::new());

    let base_url = row.base_url.trim_end_matches('/').to_string();

    // Handle free providers with empty/hardcoded base_url
    let base_url = match row.provider_type.as_str() {
        "opencode_free" => "https://opencode.ai/zen/v1".to_string(),
        "mimo_free" => "https://api.xiaomimimo.com/api/free-ai/v1".to_string(),
        _ => {
            if base_url.is_empty() {
                return Err(err_400("Provider has no base URL configured"));
            }
            base_url
        }
    };

    // Ensure URL has a scheme — reqwest requires http:// or https://
    let base_with_scheme = if base_url.starts_with("http://") || base_url.starts_with("https://") {
        base_url.clone()
    } else {
        format!("https://{}", base_url)
    };

    let url = format!("{}/chat/completions", base_with_scheme);
    let test_body = serde_json::json!({
        "model": model,
        "messages": [{"role": "user", "content": "test"}],
        "max_tokens": 1
    });

    let mut req_builder = client.post(&url).json(&test_body);
    // Apply auth based on provider type
    match row.provider_type.as_str() {
        "anthropic" => { /* x-api-key header, different endpoint */ }
        "opencode_free" | "mimo_free" => { /* x-opencode-client header */ }
        _ => { if !api_key.is_empty() { /* Bearer token header */ } }
    }

    let start = Instant::now();
    match req_builder.send().await {
        Ok(resp) => { /* return { ok: true/false, latency_ms, ... } */ }
        Err(e) => { /* return { ok: false, error: "..." } */ }
    }
}
```

### 4. Frontend API

```rust
// In frontend/src/api/mod.rs
#[derive(Debug, Clone, Serialize, Deserialize, PartialEq)]
pub struct TestProviderResponse {
    pub ok: bool,
    pub latency_ms: u64,
    pub model: String,
    pub error: Option<String>,
}

pub async fn test_provider_model(provider_id: &str, model: &str) -> Result<TestProviderResponse, String> {
    let body = serde_json::json!({ "model": model }).to_string();
    api_request::<TestProviderResponse>(
        "POST",
        &format!("/api/dashboard/providers/{}/test", provider_id),
        Some(&body),
    ).await
}
```
