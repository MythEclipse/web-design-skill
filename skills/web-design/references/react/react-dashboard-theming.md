# React Dashboard Theming

Pattern untuk implementasi dark mode di React dashboard menggunakan CSS variables, Tailwind CSS, dan React hooks.

## Arsitektur

### Triple-Bind Pattern

1. **CSS Variables (styles.css)** — define `:root` (light) dan `[data-theme="dark"]` (dark) dengan OKLCH color space
2. **Tailwind `darkMode: "class"`** — utility class `dark:` untuk per-component overrides
3. **React `useTheme` hook** — toggle, persistence (localStorage), system preference detection

### Kenapa OKLCH?

OKLCH memberikan perceptually uniform color space — transisi antara light/dark lebih smooth, dan saturation/chroma bisa diatur secara independen dari lightness. Ini penting untuk aksesibilitas dan konsistensi visual.

## Step-by-step Implementation

### 1. CSS Variables — Dual Theme

```css
:root {
  --background: 1 0 0;
  --foreground: 0.141 0.005 285.823;
  --primary: 0.623 0.214 259.815;
  --border: 0.92 0.004 286.32;
}

[data-theme="dark"] {
  --background: 0.147 0.004 285.823;
  --foreground: 0.92 0.004 286.32;
  --primary: 0.623 0.214 259.815;
  --border: 0.25 0.008 286.034;
}
```

### 2. Tailwind Config

```js
export default {
  darkMode: "class",
  theme: {
    extend: {
      colors: {
        background: "oklch(var(--background))",
        foreground: "oklch(var(--foreground))",
        primary: { DEFAULT: "oklch(var(--primary))", foreground: "oklch(var(--primary-foreground))" },
      },
    },
  },
};
```

### 3. useTheme Hook

```tsx
export type Theme = "light" | "dark";
export type ThemeMode = Theme | "system";

function applyTheme(theme: Theme) {
  const root = document.documentElement;
  root.setAttribute("data-theme", theme);
  if (theme === "dark") {
    root.classList.add("dark");
  } else {
    root.classList.remove("dark");
  }
}

export function useTheme() {
  const [mode, setModeState] = useState<ThemeMode>(loadThemeMode);
  const theme = useMemo(() => mode === "system" ? getSystemTheme() : mode, [mode]);

  useEffect(() => { applyTheme(theme); }, [theme]);

  useEffect(() => {
    if (mode !== "system") return;
    const mq = window.matchMedia("(prefers-color-scheme: dark)");
    const handler = () => applyTheme(resolveTheme("system"));
    mq.addEventListener("change", handler);
    return () => mq.removeEventListener("change", handler);
  }, [mode]);

  return { theme, mode, setMode, toggle, isDark: theme === "dark" };
}
```

### 3b. Boot script tanpa flash — sebelum React hidup

`useEffect(() => applyTheme(theme))` berjalan **setelah** paint pertama, jadi tema yang tersimpan tampil satu frame sebagai tema default (kedip putih di dark mode, kedip gelap di light mode). Resolusi tema harus di `<head>`, dan React membaca hasilnya kembali:

```html
<script>
  (function () {
    try {
      var theme = localStorage.getItem("app-theme");
      if (!theme) theme = matchMedia("(prefers-color-scheme: light)").matches ? "light" : "dark";
      var root = document.documentElement;
      root.dataset.theme = theme;
      root.style.colorScheme = theme; // form control native ikut tema
      var meta = document.querySelector('meta[name="theme-color"]');
      if (meta) meta.setAttribute("content", theme === "light" ? "#f7f9f1" : "#10120f");
    } catch (e) {}
  })();
</script>
```

```ts
// hook: jangan memutuskan ulang, cukup baca yang sudah ditetapkan script
const initialTheme = (): Theme => (document.documentElement.dataset.theme === "light" ? "light" : "dark");
```

Tiga hal yang harus ikut berubah bersama `data-theme`: `style.colorScheme` (kontrol native: scrollbar, date picker, autofill), `<meta name="theme-color">` (chrome browser mobile), dan nilai `prefers-color-scheme` di `color-scheme` CSS. Tanpa itu tema terang tetap menampilkan kontrol gelap.

### 4. Theme Toggle + Persistence

- Storage key: `bete-dashboard-theme`
- Nilai: `"light" | "dark" | "system"`
- System preference via `window.matchMedia("(prefers-color-scheme: dark)")`

## Best Practices

### Accent: pisahkan teks dari isian

Satu token aksen tidak cukup untuk dua tema. Warna yang enak sebagai isian tombol di ground gelap hampir selalu gagal sebagai teks di ground terang. Pisahkan menjadi tiga peran:

| Token | Fungsi | Dark | Light |
|---|---|---|---|
| `--signal` | aksen sebagai **teks**: link, label status, focus ring, caret | `#c6f36b` | `#3d6606` |
| `--fill` | aksen sebagai **isian**: tombol, swatch, selection | `#c6f36b` | `#c6f36b` |
| `--on-fill` | tinta di atas isian aksen | `#10120f` | `#10120f` |

Lalu sapu semua pemakaian: `color:`/`outline-color`/`caret-color` → `--signal`, `background:` → `--fill`, dan teks di atasnya → `--on-fill`. Jangan pakai `--basalt` sebagai tinta di atas isian: di tema terang token itu berubah jadi kertas, dan tombolnya jadi teks putih di atas lime.

### Aksen per-item di atas kertas terang

Warna khas tiap produk/bot datang dari data (`--accent`), dipilih untuk ground gelap. Di tema terang campur ke arah tinta, jangan ditimpa:

```css
:root[data-theme="light"] .item-accent-text {
  color: color-mix(in oklab, var(--accent, var(--signal)) 42%, var(--bone));
}
```

42% adalah titik aman yang terukur: lime `#c6f36b` → 5.4:1, biru `#8ed8ff` → 6.1:1 di atas permukaan terang. Identitas hue tetap, silau hilang.

### Transition
```css
* {
  transition: background-color 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
}
```

### Glow/Particle Elements — Dark Mode Subtle
```css
:root { --particle-primary: 0.623 0.214 259.815 / 0.1; }
[data-theme="dark"] { --particle-primary: 0.623 0.214 259.815 / 0.06; }
```

### Gradient Text
Gunakan `var(--brand-gradient-from)` dan `var(--brand-gradient-to)` CSS variables yang bisa berbeda di light vs dark mode.

### Glass Card
```css
.glass-card {
  background-color: oklch(var(--card) / 0.7);
  border: 1px solid oklch(var(--border));
  backdrop-filter: blur(4px);
}
```

## Pitfalls

- **Tailwind v4**: Import via `@import "tailwindcss"` di CSS, bukan di PostCSS config.
- **OKLCH browser support**: Chrome 111+, Firefox 113+, Safari 15.4+. Untuk fallback, tambahkan warna solid di depan.
- **System preference override**: Hook hanya listen ke system saat mode === "system". Jangan override saat user pilih manual light/dark.
- **Framer Motion `as const`**: TypeScript error `type: string` vs `AnimationGeneratorType` — gunakan `as const` assertion pada object variants atau `"spring" as const`.
- **Transition hanya di properties, bukan variables**: `transition` hanya bekerja di CSS properties konkret (`background-color`, dll), bukan di `--custom-properties`.
- **Scrollbar**: Dark mode perlu set `--scrollbar-track` dan `--scrollbar-thumb` terpisah via CSS variables.
- **`* { transition }` global**: resep transisi di atas, kalau dipasang ke semua elemen, ikut menganimasikan hover dan perubahan layout yang tidak ada hubungannya dengan tema — dan membuat switch tema terasa berat. Batasi ke properti warna pada permukaan yang perlu, atau nyalakan hanya selama pergantian (`[data-theme-switching] *`).
- **Placeholder tidak ikut token**: `::placeholder` memakai abu-abu bawaan user agent, jadi lolos audit dark-only dan gagal di light (3:1). Set eksplisit: `::placeholder { color: var(--ink-quiet); opacity: 1 }`.
- **Kontras harus diukur ulang per tema, bukan sekali**: `getComputedStyle` mengembalikan `oklab(...)` untuk nilai `color-mix()`, sehingga helper yang mencomot angka dari string melaporkan rasio palsu (20:1 untuk teks 5:1). Konversi ke linear sRGB dulu, atau hitung campurannya di luar browser.
- **Detector/audit desain harus dijalankan di kedua tema**: temuan seperti palet krem dan placeholder low-contrast hanya muncul saat tema terang aktif; run dark-only akan melaporkan "bersih" pada halaman yang tidak bersih.
- **Lebar dan target sentuh ikut diuji di kedua tema**: sweep 320/360/390/768/1440 plus zoom teks 200%; tombol toggle dan switch bahasa minimal 44px (WCAG 2.5.8 minta 24px, tapi 44px yang nyaman di layar sentuh).
- **Jangan biarkan library yang merender boot `<script>`.** next-themes menyuntikkan elemen `<script>` ke dalam pohon React; React 19 menolak mengeksekusi script yang dirender komponen dan mencetak `Encountered a script tag while rendering React component` di setiap load. Resolusi pra-paint harus berupa `<script>` inline statis di `<head>` (lihat §3b), dan React hanya membaca hasilnya. Di repo yang melarang React hooks, simpan state runtime di TanStack `Store` — `{ mode: "light"|"dark"|"system", resolved }` — dengan `startTheme()` dipanggil sebelum `createRoot`; fungsi itu menyalin nilai yang sudah ditulis script, lalu subscribe ke `matchMedia` dan event `storage` untuk preferensi OS dan sinkronisasi antar-tab.
- **Buktikan toggle di browser, bukan di kode**: klik → class + `colorScheme` + localStorage berubah, reload tetap, hapus nilai tersimpan lalu ganti `prefers-color-scheme` dan pastikan tema ikut berubah tanpa reload. Tiga langkah itu yang menangkap provider yang tampak benar tapi tidak pernah menyentuh root.

---

## Original frontmatter (pre-merge)

```yaml
name: react-dashboard-theming
description: Use when adding light/dark theming to a web UI.
version: 1.0.0
```
