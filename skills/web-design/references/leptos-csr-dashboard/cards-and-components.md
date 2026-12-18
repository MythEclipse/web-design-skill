# Expandable card, model test button, provider logo icon, section grouping

## Expandable Card Pattern (click-to-toggle)

A card that toggles between a compact summary and an expanded detail view:

### Signals

```rust
let expanded_id = create_rw_signal(Option::<String>::None); // tracks which card is expanded
```

### Card Structure

The card container itself gets `on:click` to toggle. Inner interactive elements (buttons) call `ev.stop_propagation()` to prevent the card's toggle from firing.

```rust
<div on:click=move|_| {
    let eid = expanded_id.get();
    if eid.as_deref() == Some(&pid) {
        expanded_id.set(None);   // collapse
    } else {
        expanded_id.set(Some(pid.clone()));  // expand this card
    }
}>
    // ── Header (always visible) ──
    <div class="flex items-start justify-between">
        <div class="flex items-center gap-2.5 min-w-0">
            <div class="w-9 h-9 rounded-lg ...">{initial}</div>
            <div class="min-w-0">
                <h3 class="font-semibold text-sm truncate">{p.name}</h3>
                <span class=cb_cls>{cb_label}</span>
            </div>
        </div>
        // Chevron icon rotates when expanded
        <svg class:rotate-180=is_expanded class="w-4 h-4 text-muted transition-transform" .../>
    </div>

    // ── Collapsed view ──
    {if !is_expanded {
        view! { <div>compact summary here</div> }.into_view()
    } else {
        // ── Expanded view ──
        view! {
            <>
                <div>expanded detail: model list, extra info</div>
                // Buttons with stopPropagation
                <button on:click=move|ev| { ev.stop_propagation(); do_something(); }>...</button>
            </>
        }.into_view()
    }}
</div>
```

### Key Points

- Use `ev.stop_propagation()` **on every button click** inside the card to prevent the card's `on:click` from also firing.
- Use `is_expanded` as a boolean outside view! macro: `let is_expanded = expanded_id.as_deref() == Some(&pid);` (not reactive — snapshot for template rendering).
- The chevron uses `class:rotate-180=is_expanded` for smooth 180° rotation animation.
## Model Test Button Pattern (Inline with Provider Logo)

Inside an expanded provider card, each model gets a test button with the provider's icon logo and inline result display.

### State Tracking

```rust
let model_test_results = create_rw_signal(std::collections::HashMap::<String, TestProviderResponse>::new());
let testing_model = create_rw_signal(Option::<String>::None); // "provider_id:model"

let handle_test_model = move |provider_id: &str, model: &str| {
    let key = format!("{}:{}", provider_id, model);
    if testing_model.with(|t| t.as_deref() == Some(&key)) { return; } // debounce
    testing_model.set(Some(key.clone()));
    spawn_local({
        let key = key.clone();
        let testing_model = testing_model.clone();
        let model_test_results = model_test_results.clone();
        async move {
            let result = test_provider_model(provider_id, model).await;
            match result {
                Ok(r) => model_test_results.update(|m| { m.insert(key.clone(), r); });
                Err(e) => model_test_results.update(|m| {
                    m.insert(key.clone(), TestProviderResponse { ok: false, latency_ms: 0, model: model.to_string(), error: Some(e) });
                });
            }
            testing_model.set(None);
        }
    });
};
```

### UI (Inline Row + Provider Logo Button)

Each model is a horizontal row with model name, a test button showing the provider's icon + "Test", and an inline result badge:

```rust
// Inside expanded card view! { ... }
// ptype and pname come from ProviderDetail (provider_type, name)
{if !models.is_empty() {
    let ptype2 = ptype.clone();
    let pname2 = pname.clone();
    view! {
        <div class="pt-2">
            <span class="text-secondary block mb-1.5">Models</span>
            <div class="flex flex-col gap-1">
                {models.into_iter().map(|m| {
                    let mdl = m.clone();
                    let pid_test = pid2.clone();
                    let tk = format!("{}:{}", pid2, mdl);
                    let res = results.with(|r| r.get(&tk).cloned());
                    let busy = testing.as_deref() == Some(&tk);
                    view! {
                        <div class="flex items-center gap-2 py-1.5 px-2.5 rounded-lg bg-surface-2/50 hover:bg-surface-2 transition-colors">
                            <span class="text-xs text-primary font-mono flex-1">{m.clone()}</span>
                            <button on:click=move|ev| { ev.stop_propagation(); handle_test_model(&pid_test, &mdl); }
                                class="inline-flex items-center gap-1.5 px-2.5 py-1 text-xs font-medium rounded-md text-secondary hover:text-accent hover:bg-accent-bg active:scale-[0.97] transition-all duration-150 border border-transparent hover:border-accent/30"
                                title="Test model">
                                <ProviderIcon provider_type=ptype2.clone() name=pname2.clone() size=16/>
                                {if busy { "Testing…" } else { "Test" }}
                            </button>
                            {res.map(|r| view! {
                                <span class="text-xs font-mono"
                                    style=if r.ok { "color:#22C55e" } else { "color:#ef4444" }>
                                    {if r.ok { format!("✓ {}ms", r.latency_ms) } else { "✗".to_string() }}
                                </span>
                            })}
                        </div>
                    }
                }).collect::<Vec<_>>()}
            </div>
        </div>
    }.into_view()
} else { view! { <div class="pt-2 text-xs text-muted">"No models configured"</div> }.into_view() }}
```

**Key differences from old hover-tooltip pattern:**
- Each model gets its **own row** (vertical list), not a flex-wrap tag
- **Provider logo** (16px ProviderIcon) inside the test button, not a tiny SVG icon
- Test result shown **inline** (✓ 234ms / ✗) instead of a hover tooltip
- Row has `bg-surface-2/50` with `hover:bg-surface-2` for subtle hover effect
- Clone `ptype` and `pname` before the inner closure (`ptype2`, `pname2`) to avoid move conflicts
## Provider Logo Icon Pattern (Image + Signal Fallback)

Render both an `<img>` and a colored-initial fallback. Use Leptos `on:load`/`on:error` events with signals for clean show/hide — no `Closure::wrap` needed.

```rust
// In components/provider_icon.rs
use leptos::*;

/// Map provider_type to the actual icon PNG path
fn icon_path(provider_type: &str) -> String {
    match provider_type {
        "cloudflare" => "/providers/cloudflare-ai.png".to_string(),
        "mimo_free" => "/providers/mimo-free.png".to_string(),
        "opencode_free" => "/providers/opencode.png".to_string(),
        "azure_openai" | "openai_compat" => "/providers/openai.png".to_string(),
        _ => format!("/providers/{}.png", provider_type),
    }
}

#[component]
pub fn ProviderIcon(
    provider_type: String,
    name: String,
    #[prop(optional)] color: Option<String>,
    #[prop(optional)] size: Option<i32>,
) -> impl IntoView {
    let sz = size.unwrap_or(36);
    let bg = color.unwrap_or_else(|| "#60a5fa".to_string());
    let fallback_text = name.chars().next().map(|c| c.to_string()).unwrap_or_default();
    let src = icon_path(&provider_type);

    let img_loaded = create_rw_signal(false);
    let img_errored = create_rw_signal(false);

    view! {
        <div class="relative shrink-0 rounded-lg overflow-hidden"
             style=format!("width: {}px; height: {}px", sz, sz)>
            // Fallback layer — visible only while image hasn't loaded yet
            {move || (!img_loaded.get()).then(|| view! {
                <div class="absolute inset-0 w-full h-full flex items-center justify-center text-sm font-bold rounded-lg"
                     style=format!("background-color: {}15; color: {}", bg, bg)>
                    {fallback_text.clone()}
                </div>
            })}

            // Image layer — shows when loaded, hides on error
            <img src=src alt=name.clone()
                 class="absolute inset-0 w-full h-full object-cover rounded-lg"
                 style=move || if img_errored.get() { "display: none" } else { "display: block" }
                 on:load=move |_| { img_loaded.set(true); img_errored.set(false); }
                 on:error=move |_| { img_loaded.set(false); img_errored.set(true); } />
        </div>
    }
}
```

**Key points:**
- **Use Leptos events** (`on:load`, `on:error`) + signals — no `create_effect`, `Closure::wrap`, or `img_ref` needed
- Fallback letter shows **only while image hasn't loaded yet** — no overlap when the PNG is transparent
- When image loads successfully: fallback hides, image shows
- When image fails: image hides (`display: none`), fallback stays
- Use `style=move || ...` for dynamic styles based on signals (reactive)
- The `fallback_text` uses `.clone()` because the closure inside `.then()` moves it
- For provider icon path mapping, use a match function to handle special cases
## Section Grouping Pattern (Categorized Cards)

Group items into sections with colored accent bars, counts, and category headers:

```rust
const CATEGORY_ORDER: &[&str] = &["free", "free-tier", "api-key", "oauth", "web-cookie"];

let sections = create_memo(move |_| {
    let items = providers.get();
    let mut secs: Vec<(&str, Vec<ProviderDetail>)> = Vec::new();
    for cat in CATEGORY_ORDER {
        let grouped: Vec<ProviderDetail> = items.iter()
            .filter(|p| p.category == *cat)  // NOTE: *cat to deref &&str
            .cloned()
            .collect();
        if !grouped.is_empty() { secs.push((cat, grouped)); }
    }
    secs
});

// In view!:
{move || sections.get().into_iter().map(|(cat, items)| {
    let accent = category_accent(cat);  // e.g. "#22C55e"
    let (_, label) = category_style(cat);  // badge style + label text
    view! {
        <section>
            <div class="flex items-center gap-3 mb-4">
                <div class="w-1 h-6 rounded-full shrink-0"
                     style=format!("background-color: {}", accent)></div>
                <h2 class="text-lg font-semibold text-primary">{label}</h2>
                <span class="text-xs text-muted bg-surface-2 px-2 py-0.5 rounded-full font-mono">
                    {items.len()}
                </span>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4">
                {items.into_iter().map(|p| { /* card */ }).collect::<Vec<_>>()}
            </div>
        </section>
    }
}).collect::<Vec<_>>()}
```

**Pitfall**: `for cat in CATEGORY_ORDER` yields `cat: &&str` (double reference). Use `*cat` to deref when comparing with `String`: `.filter(|p| p.category == *cat)`.
