# Web Interface Guidelines (vercel-labs)

Checklist implementasi UI web berkualitas. Pakai untuk review/audit kode UI ("review my UI", "check accessibility", "audit design", "review UX", "check my site against best practices") DAN sebagai gate sebelum deliver. Output temuan format `file:line` yang ringkas.

## Accessibility

- Icon-only buttons perlu `aria-label`
- Form controls perlu `<label>` atau `aria-label`
- Interactive elements perlu keyboard handlers (`onKeyDown`/`onKeyUp`)
- `<button>` untuk actions, `<a>`/`<Link>` untuk navigation (bukan `<div onClick>`)
- Images perlu `alt` (atau `alt=""` kalau dekoratif)
- Decorative icons perlu `aria-hidden="true"`
- Async updates (toasts, validation) perlu `aria-live="polite"`
- Gunakan semantic HTML (`<button>`, `<a>`, `<label>`, `<table>`) sebelum ARIA
- Headings hierarkis `<h1>`–`<h6>`; sertakan skip link untuk main content
- `scroll-margin-top` pada heading anchors

## Focus States

- Interactive elements perlu visible focus: `focus-visible:ring-*` atau sejenisnya
- Jangan pernah `outline-none` / `outline: none` tanpa focus replacement
- Gunakan `:focus-visible` daripada `:focus` (hindari focus ring saat klik)
- Group focus dengan `:focus-within` untuk compound controls

## Forms

- Inputs perlu `autocomplete` dan `name` yang bermakna
- Gunakan `type` yang benar (`email`, `tel`, `url`, `number`) dan `inputmode`
- Jangan pernah block paste (`onPaste` + `preventDefault`)
- Labels clickable (`htmlFor` atau wrapping control)
- Disable spellcheck pada email, codes, usernames (`spellCheck={false}`)
- Checkboxes/radios: label + control share satu hit target (tanpa dead zone)
- Submit button tetap enabled sampai request dimulai; spinner selama request
- Errors inline di sebelah field; focus error pertama saat submit
- Placeholders diakhiri `…` dan menampilkan contoh pola
- `autocomplete="off"` pada non-auth fields untuk hindari password manager triggers
- Warn sebelum navigasi dengan unsaved changes (`beforeunload` atau router guard)

## Animation

- Hormati `prefers-reduced-motion` (sediakan reduced variant atau disable)
- Animate `transform`/`opacity` saja (compositor-friendly)
- Jangan pernah `transition: all` — daftarkan properties secara eksplisit
- Set `transform-origin` yang benar
- SVG: transform pada `<g>` wrapper dengan `transform-box: fill-box; transform-origin: center`
- Animations interruptible — merespons user input di tengah animasi

## Typography

- `…` bukan `...`
- Curly quotes `"` `"` bukan straight `"`
- Non-breaking spaces: `10&nbsp;MB`, `⌘&nbsp;K`, brand names
- Loading states diakhiri `…`: `"Loading…"`, `"Saving…"`
- `font-variant-numeric: tabular-nums` untuk kolom angka/perbandingan
- Gunakan `text-wrap: balance` atau `text-pretty` pada headings (cegah widows)

## Content Handling

- Text containers handle long content: `truncate`, `line-clamp-*`, atau `break-words`
- Flex children perlu `min-w-0` agar text truncation bekerja
- Handle empty states — jangan render UI rusak untuk string/array kosong
- User-generated content: antisipasi input pendek, sedang, dan sangat panjang

## Images

- `<img>` perlu `width` dan `height` eksplisit (cegah CLS)
- Below-fold images: `loading="lazy"`
- Above-fold critical images: `priority` atau `fetchpriority="high"`

## Performance

- Large lists (>50 items): virtualize (`virtua`, `content-visibility: auto`)
- Tidak ada layout reads di render (`getBoundingClientRect`, `offsetHeight`, `offsetWidth`, `scrollTop`)
- Batch DOM reads/writes; hindari interleaving
- Prefer uncontrolled inputs; controlled inputs harus murah per keystroke
- Tambah `<link rel="preconnect">` untuk CDN/asset domains
- Critical fonts: `<link rel="preload" as="font">` dengan `font-display: swap`

## Navigation & State

- URL mencerminkan state — filters, tabs, pagination, expanded panels di query params
- Links pakai `<a>`/`<Link>` (mendukung Cmd/Ctrl+click, middle-click)
- Deep-link semua stateful UI (kalau pakai `useState`, pertimbangkan URL sync via nuqs atau sejenisnya)
- Destructive actions perlu confirmation modal atau undo window — jangan pernah langsung
- **Hierarchical navigation:** folder tree sidebar → render recursive `<ul>` with `marginLeft`
  or CSS `--depth` variable for indentation; folder nodes (📁) show/hide children; leaf
  nodes link to docs. See `nextjs-ssr-live-state/references/hierarchical-folder-structure.md`

## Touch & Interaction

- `touch-action: manipulation` (cegah double-tap zoom delay)
- `-webkit-tap-highlight-color` diatur dengan sengaja
- `overscroll-behavior: contain` di modals/drawers/sheets
- Saat drag: disable text selection, `inert` pada dragged elements
- `autoFocus` hemat — desktop saja, satu primary input; hindari di mobile

## Safe Areas & Layout

- Full-bleed layouts perlu `env(safe-area-inset-*)` untuk notches
- Hindari scrollbars tak diinginkan: `overflow-x-hidden` pada containers, fix content overflow
- Flex/grid daripada JS measurement untuk layout

## Dark Mode & Theming

- `color-scheme: dark` pada `<html>` untuk dark themes (fix scrollbar, inputs)
- `<meta name="theme-color">` sesuai page background
- Native `<select>`: explicit `background-color` dan `color` (Windows dark mode)

## Locale & i18n

- Dates/times: pakai `Intl.DateTimeFormat`, bukan format hardcoded
- Numbers/currency: pakai `Intl.NumberFormat`, bukan format hardcoded
- Deteksi bahasa via `Accept-Language` / `navigator.languages`, bukan IP
- Brand names, code tokens, identifiers: wrap dengan `translate="no"` agar tidak rusak oleh auto-translation

## Hydration Safety

- Inputs dengan `value` perlu `onChange` (atau `defaultValue` untuk uncontrolled)
- Date/time rendering: guard terhadap hydration mismatch (server vs client)
- `suppressHydrationWarning` hanya di tempat yang benar-benar perlu

## Hover & Interactive States

- Buttons/links perlu `hover:` state (visual feedback)
- Interactive states meningkatkan kontras: hover/active/focus lebih menonjol daripada rest

## Content & Copy

- Active voice: "Install the CLI" bukan "The CLI will be installed"
- Title Case untuk headings/buttons (Chicago style)
- Numerals untuk counts: "8 deployments" bukan "eight"
- Label tombol spesifik: "Save API Key" bukan "Continue"
- Error messages sertakan fix/next step, bukan cuma masalah
- Second person; hindari first person
- `&` daripada "and" di ruang sempit

## Anti-patterns (wajib diflag)

- `user-scalable=no` atau `maximum-scale=1` yang men-disable zoom
- `onPaste` dengan `preventDefault`
- `transition: all`
- `outline-none` tanpa focus-visible replacement
- Inline `onClick` navigation tanpa `<a>`
- `<div>` atau `<span>` dengan click handlers (harus `<button>`)
- Images tanpa dimensions
- Large arrays `.map()` tanpa virtualization
- Form inputs tanpa labels
- Icon buttons tanpa `aria-label`
- Hardcoded date/number formats (pakai `Intl.*`)
- `autoFocus` tanpa justifikasi jelas

## Output Format (saat audit)

Group per file. Format `file:line` (VS Code clickable). Temuan ringkas. State issue + lokasi. Skip penjelasan kecuali fix tidak jelas. Tanpa preamble.

```text
## src/Button.tsx

src/Button.tsx:42 - icon button missing aria-label
src/Button.tsx:18 - input lacks label
src/Button.tsx:55 - animation missing prefers-reduced-motion
src/Button.tsx:67 - transition: all → list properties

## src/Card.tsx

✓ pass
```
