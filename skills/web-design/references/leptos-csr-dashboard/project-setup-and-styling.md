# Triggers, project structure, build and check, card grid pattern, CSS variable conventions

## Triggers

- Working on a Leptos CSR frontend (`leptos = { version = "0.6", features = ["csr"] }`)
- Converting a table-based page to a card grid layout
- Need to build or check a Wasm frontend
- Unsure about Leptos `view!` macro patterns for conditional rendering
## Project Structure

Typical Leptos CSR project:

```
frontend/
├── Cargo.toml          # [lib] crate-type = ["cdylib", "rlib"]
├── Trunk.toml
├── index.html
└── src/
    ├── lib.rs           # #[wasm_bindgen(start)] pub fn main()
    ├── app.rs           # Router setup
    ├── api/mod.rs       # API client functions
    ├── pages/           # Page components (dashboard, providers, routes, etc.)
    └── components/      # Reusable UI components (card, modal, sidebar, etc.)
```
## Build & Check

```bash
# Ensure rustup's cargo is on PATH (system rustc may lack wasm target)
export PATH="$HOME/.cargo/bin:$PATH"

# Check (requires wasm32-unknown-unknown target)
cd frontend && cargo check --target wasm32-unknown-unknown

# Build for production
cd frontend && trunk build --dist ../frontend-dist

# Dev server with auto-reload
cd frontend && trunk serve --dist ../frontend-dist
```

**Pitfall**: If `cargo check` fails with `can't find crate for 'core'`, the `wasm32-unknown-unknown` target stdlib isn't reachable. Ensure `~/.cargo/bin` is first in PATH — system-installed rustc (e.g. Arch Linux `/usr/bin/rustc`) may not include wasm targets even if rustup has them.
## Card Grid Pattern (Table → Card Conversion)

Replace table-based pages with responsive card grids like 9router.

### Card Styling (used in airouter project)

```rust
<div class="bg-surface border border-border-subtle rounded-[14px] p-5
            transition-all duration-200 hover:border-surface
            hover:-translate-y-0.5 hover:shadow-lg group">
```

### Grid Layout

```rust
<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4 animate-fade-in-up">
```

### Hover-Reveal Actions

Buttons hidden until card hover, like 9router pattern:

```rust
<button class="opacity-0 group-hover:opacity-100 transition-opacity ...">Edit</button>
```

### Conditional Rendering in `view!` Macro

#### If/else (both branches need `.into_view()`):

```rust
view! {
    {if !empty {
        view! {
            <div class="grid ...">
                {items.into_iter().map(|item| {
                    view! { ... }
                }).collect::<Vec<_>>()}
            </div>
        }.into_view()
    } else {
        view! {
            <div class="text-center ...">
                <p>"Empty state"</p>
            </div>
        }.into_view()
    }}
}
```

#### Conditional class on an element:

```rust
// Apply class only when condition is true
<svg class:rotate-180=is_expanded ... />

// Alternative: use `class:class-name=condition`
```

#### Conditional content via `.then()`:

```rust
{has_combo.then(|| {
    view! {
        <button>...</button>
    }
})}
```
## CSS Variable Conventions (airouter project)

The project uses custom CSS variables — do not use standard Tailwind color classes directly:

| Class | Purpose |
|-------|---------|
| `bg-bg` | Page background |
| `bg-surface` | Card/surface background |
| `bg-surface-2` | Slightly darker surface (tables, inputs) |
| `bg-surface-3` | Hover/active surface |
| `bg-accent-bg` | Accent background (tags, badges) |
| `bg-danger-bg` | Danger/delete background |
| `text-primary` | Main text color |
| `text-secondary` | Secondary/muted text |
| `text-muted` | Helper/hint text |
| `text-accent` | Accent/primary interactive text |
| `text-success` | Success/active indicator |
| `text-warning` | Warning/attention |
| `text-danger` | Danger/destructive |
| `border-border` | Default border |
| `border-border-subtle` | Subtle card border |
| `border-surface` | Border variant on surfaces |
| `border-accent/30` | Accent border (30% opacity) |
| `border-danger/30` | Danger border |
| `shadow-soft` / `shadow-elev` | Shadow presets |

Category badges use pattern `bg-{color}/10 text-{color} border-{color}/30`.

### Category Badge Helper (Rust pattern)

```rust
let category_badge = |cat: &str| -> (&'static str, &'static str) {
    match cat {
        "free" => ("inline-flex px-2 py-0.5 text-xs font-medium rounded-lg border bg-[rgba(34,197,94,0.1)] text-success border-success/30", "Free"),
        "free-tier" => ("inline-flex px-2 py-0.5 text-xs font-medium rounded-lg border bg-[rgba(229,106,74,0.1)] text-accent border-accent/30", "Free Tier"),
        "api-key" => ("inline-flex px-2 py-0.5 text-xs font-medium rounded-lg border bg-[rgba(96,165,250,0.1)] text-[#60a5fa] border-[rgba(96,165,250,0.3)]", "API Key"),
        "oauth" => ("inline-flex px-2 py-0.5 text-xs font-medium rounded-lg border bg-[rgba(251,191,36,0.1)] text-warning border-warning/30", "OAuth"),
        "web-cookie" => ("inline-flex px-2 py-0.5 text-xs font-medium rounded-lg border bg-[rgba(239,68,68,0.1)] text-danger border-danger/30", "Web Cookie"),
        _ => ("inline-flex px-2 py-0.5 text-xs font-medium rounded-lg border bg-gray-500/10 text-gray-400 border-gray-500/30", "Unknown"),
    }
};
```
