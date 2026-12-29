# Dashboard Rombak (Ground-Up, bukan Re-Skin)

Skill khusus untuk satu kelas tugas yang sering salah dikerjakan: **user minta
rombak layout dashboard, tapi hasilnya cuma re-skin template lama**. Skill ini
mencegah itu.

## When to Use

Gunakan skill ini saat user meminta rombak layout dashboard secara struktural —
"rombak penuh fe", "recreate", "layout beda total", "jangan boring", "bukan
cuma style", "gak boleh ada yang sama dengan sekarang", "bikin sekeren mungkin".
Khususnya kalau targetnya dashboard/admin console yang sudah punya struktur
template. JANGAN pakai untuk tweak minor / ganti tema warna (pakai
`references/visual-direction.md` / `references/light-dark-theming.md`).

## Kapan pakai

User bilang (atau mengisyaratkan): "rombak penuh fe", "recreate", "layout beda
total", "jangan boring", "bukan cuma style", "gak boleh ada yang sama dengan
sekarang", "bikin sekeren mungkin". Khususnya kalau targetnya dashboard/admin
console yang sudah punya struktur template.

JANGAN pakai untuk tweak minor, perbaikan komponen, atau ganti tema warna doang
— itu `references/visual-direction.md` / `references/light-dark-theming.md`.

## Prinsip inti: Re-skin ≠ Rombak

Yang user anggap "rombak penuh" adalah **perubahan struktur spasial**, bukan
perubahan warna/komponen. Kalau setelah kamu kerjakan layout masih punya:

- top status bar
- left nav rail
- main content (grid / cards / panel)
- right utility panel
- bottom command/prompt bar

…maka itu **masih template dashboard standar (Holy Trinity)**. Hanya ganti
warna/font/komponen = re-skin. User akan bilang "stub ampas", "cuma edit satu
halaman", "masih boring". (Lihat `#holy-trinity-trap.md` untuk
contoh nyata kegagalan + perbaikan.)

## Varian: rombak untuk orang awam

Kalau user minta dashboard "dipahami orang yang tidak paham X" — itu
bukan rombak struktural, melainkan lapisan pemahaman di atas struktur
familiar. JANGAN terapkan metafora eksotis dari langkah 2; ikuti
`#layperson-overhaul.md` (hero narasi + verdict per item +
glosarium inline, tanpa endpoint baru).

## Proses yang benar

1. **Ground + arah visual eksplisit.** Kalau user belum kasih plan, tawarkan
   opsi vibe/layout (clarify) ATAU — kalau user bilang "anda buat plan-nya
   sekeren mungkin" — pilih sendiri tapi JANGAN default ke Holy Trinity.
   Biarkan user memilih / menyetujui arah SEBELUM bangun besar.

2. **Pilih structural metaphor yang BUKAN template.** Ide yang terbukti beda:
   - **Ambient / generative**: full-bleed canvas/WebGL haze sebagai background,
     content mengambang (headline raksasa, metric cluster floating, event ribbon
     drift). Tidak ada container, tidak ada grid.
   - **Node graph / constellation**: channel = node, event = edge pulse.
   - **Scrollytelling / horizontal timeline**: waktu jalan sebagai sumbu.
   - **Spatial / map**: koordinat 2D, bukan daftar vertikal.
   Jangan pakai: tab-panel, card-grid, bento, sidebar lebar, navbar.

3. **Anti-default check (wajib, sebelum commit):**
   - [ ] Tidak ada top bar / nav rail / side panel / bottom prompt bar?
   - [ ] Tidak ada card dengan shadow/border-radius standar?
   - [ ] Tidak ada grid 12-kolom / bento?
   - [ ] Layout beda secara spasial dari dashboard lama (bukan cuma warna)?
   Jika satu saja "tidak", kembali ke langkah 2.

4. **Bangun + verifikasi visual SUNGGUHAN.** Jangan claim selesai dari reading
   code. Deploy, lalu:
   - `browser_navigate` ke URL live
   - `browser_vision` (atau `vision_analyze` screenshot) untuk konfirmasi:
     "Apakah ini masih template dashboard?" — kalau ya, gagal.
   - Screenshot path bisa dikirim ke user via `MEDIA:<path>`.

5. **Scope routing biar gak regress.** Kalau hanya satu route yang dirombak
   (mis. `/dashboard`), gunakan conditional rendering di layout root
   (`usePathname()` branch) supaya route lain tetap pakai shell lama. Jangan
   ubah shell global dan rusak halaman lain.

6. **Commit hanya file scope.** Biome/`tsc` auto-format sering menyeret banyak
   file lain ke `git status`. `git checkout -- <file>` untuk file yang bukan
   bagian intent sebelum commit. Jangan commit 15 file ter-format acak.

7. **Biome HARUS zero warning, bukan cuma zero error.** User eksplisit:
   "warning pun harus bersih". Setelah rapih kode, jalankan `biome check` dan pastikan
   - Rule yang memang intentional (positional list key, overlay dismiss, voice-clip
     caption) → set `"off"` di `biome.json` (sudah ada blok `a11y`/`suspicious`).
   - `<img>` → ganti `div` `background-image` (hindari `noImgElement`).
   - List map tanpa key stabil → tambah `key` bener (bukan index kalau ada id).
   - Format drift (svg attribute multi-line, dll) → `biome check --write`.
   Jangan tinggal warning sebagai "nanti" — selesaikan di sesi yang sama.

8. **Pitfall navigasi sidebar (Next standalone).** Kalau user bilang "nav gak
   jalan / gak pindah", jangan asumsi CSS/overlay. Di build `output:"standalone"`
   + `trailingSlash:true`, `router.push`/`next/link` bisa jadi **no-op** (lihat
   `nextjs-ssr-live-state` → `references/nextjs/navigation-push-noop.md`). Fix: pakai plain
   `<a href>` untuk nav rail + command palette. Verifikasi dengan klik browser
   (bukan cuma baca kode).

9. **Warn user kalau plan mereka hilang.** Kalau user bilang "dari plan sudah
   saya bilang rombak" tapi plan tidak ada di `.hermes/plans/` atau sesi lama
   (auto-reset), JUJUR: "plan tidak ditemukan, saya butuh Anda paste / setuju
   arah" — jangan nebak lalu bangun besar yang salah sasaran.

10. **Eksekusi kontinu antar fase.** Jangan berhenti minta konfirmasi setiap
    fase selesai — jalankan semua fase sampai verifikasi akhir, lalu lapor
    sekali di ujung (apa yang berubah, apa yang terverifikasi, apa yang sisa).
    Berhenti di tengah hanya kalau benar-benar terblokir (butuh kredensial,
    keputusan, atau input yang hanya user yang punya).


- Background ambient: `<canvas>` absolute `-z-10` full-bleed, `requestAnimation
  Frame` drift + vignette radial gradient. Lihat `#ambient-field.md`.
- Floating overlay: `absolute` positioning (bottom-left headline, top-right
  metric cluster, center ribbon, bottom command) — bukan flex container bertingkat.
- WS live: `ws.on("message_created", ...)` → update state (signal tint, load).
- SSR seed tetap: `page.tsx` server fetch → `view.tsx` client. Jangan rusak pola
  ini.

## Verifikasi akhir (checklist)

- [ ] `tsc --noEmit` clean
- [ ] `biome check` clean — **0 errors AND 0 warnings** (user: "warning pun harus bersih")
- [ ] `next build` sukses
- [ ] CI hijau (build-and-deploy)
- [ ] Browser screenshot: BUKAN template dashboard
- [ ] User tidak bilang "stub ampas" / "masih boring"

## Relasi

| Kalau user minta... | Pakai |
|---|---|
| Proses desain umum + taste + data | `references/visual-direction.md` |
| Ganti tema warna doang | `references/light-dark-theming.md` |
| A11y mendalam | `references/accessibility.md` |
| Rombak layout penuh (struktural) | **skill ini** |
| Rombak UI seluruh aplikasi (semua halaman) di atas token semantik | `references/ui-rebuild.md` |
| Dipahami orang awam (struktur tetap + lapisan narasi) | `#layperson-overhaul.md` |
| Lanjutkan arah yang sudah disetujui ke route lain | `#extending-accepted-direction-to-more-routes.md` |
| Pola HUD taktis + lifecycle GSAP | `#tactical-hud-gsap-pattern.md` |

---

# Holy Trinity trap — kenapa re-skin dianggap ampas

## Konteks
User: "rombak fe nya lah masih belum beda layoutnya masih boring layout, padahal
dari plan juga saya sudah bilang rombak, malah hanya style saja yg diubah."
Dan setelah v1: "yah stub ampas dan anda hanya mengedit satu halaman, ingat ya
awas saja anda berani mengerjakan hasil 'lebih simple' lagi."

## V1 yang GAGAL (re-skin, dianggap ampas)
Struktur yang dibangun masih template dashboard standar:
- TopBar 48px (brand + guild + ws status + clock + focus mode tabs)
- LeftRail 80px (icon+label nav)
- Hero strip (headline + mono counters)
- EventFeed (vertical timeline list — sebenarnya data grid berbaris)
- RightRail 320px collapsible (ai verdicts / voice / mod queue / socket)
- DashCommandLine bottom 44px

Visual AI-vision sendiri yang konfirmasi: "This is a high-quality re-skin of the
standard 'top bar + side rail + main + side rail + bottom prompt' template."
User benar: struktur spasial = template. Cuma ganti warna/font/komponen.

## V2 yang LULUS (ground-up rombak)
- Hapus TopBar, LeftRail, RightRail, bottom prompt bar — semua shell lama.
- AmbientField: full-bleed `<canvas>` WebGL haze (drift + vignette radial
  gradient), warna ngikut signal moderasi, densitas ngikut load server.
- Floating overlay (absolute positioning, bukan flex container):
  - metric cluster floating top-right (no box)
  - event ribbon drift di tengah
  - command whisper di very bottom
- Layout root: `usePathname()` branch — `/dashboard` exact pakai AmbientShell
  (full-bleed, no chrome); route lain tetap ClassicShell (gak regress).

Verifikasi: browser_vision konfirmasi "not a standard dashboard template".

## Pelajaran
1. "Rombak penuh" = perubahan STRUKTUR SPASIAL. Bukan warna/komponen.
2. Kalau masih ada top bar + rail + main + panel + prompt = gagal, se-rendah
   apa pun kualitas eksekusinya.
3. Verifikasi visual SUNGGUHAN (browser_screenshot + vision) sebelum claim
   selesai. Jangan claim dari reading code.
4. Jangan over-engineer komponen (EventFeed dengan ring buffer + now-marker +
   severity) kalau strukturnya sendiri salah — buang waktu.
5. User menghargai kejujuran: pas plan hilang dari `.hermes/plans/`, bilang
   "plan tidak ditemukan"而不是 nebak.

---

# Layperson Overhaul (dipahami orang awam)

Varian rombak: user tidak minta layout beda total, melainkan dashboard yang
"terlihat berguna dan dapat dipahami bahkan orang yang tidak paham"
domainnya. Ini BUKAN rombak struktural — pertahankan struktur familiar
(jarang dipakai + dipoles, sesuai `novelty-usability-rejection.md`), tambah
lapisan pemahaman di atasnya. Tanpa endpoint backend baru: semua derivasi
client-side dari data yang sudah ada.

## Prosedur

1. **Hero narasi dulu.** Satu kartu teratas menjawab "hari ini ada apa?"
dalam N kalimat santai, digenerate client-side dari endpoint terkaya
(mis. teks briefing pagi → 3 bullet). Angka jadi pendukung, bukan pemeran
utama.
2. **Verdict per item.** Petakan skor numerik ke kata tunggal yang tak
ambigu (mis. composite > 5 → "Dilirik", < -5 → "Dilepas", else
"Netral") + 1 kalimat alasan yang dirakit dari sinyal breakdown
terkuat. Fungsi murni client-side, gampang di-test.
3. **Glosarium inline.** Setiap istilah domain jadi tooltip 1 kalimat
bahasa sehari-hari (underline dotted + komponen Tooltip). Satu kamus
terpusat (mis. `ISTILAH: Record<string,string>`) agar copy konsisten di
semua halaman.
4. **Angka mentah didemosikan, bukan dihapus.** Taruh di kartu bawah /
section lipat dengan label jujur — audiens ahli tetap terlayani.
5. **CTA di setiap empty state.** Fallback "belum ada data" selalu bawa
aksi lanjutan ("Atur notifikasi saya"), jangan jalan buntu.
6. **Bahasa ikut user.** Verdict + tooltip + hero memakai bahasa user
sehari-hari; kata verdict harus satu kata yang tidak bisa ditafsir dua
arah.
7. **Substansi di tiap kartu, bukan cuma label.** Verdict + alasan saja
terbaca simpel/murahan — tiap kartu wajib memuat nilai konkret (harga
terakhir, angka + satuan), 1 kalimat alasan yang menyebut angkanya, dan
satu kalimat konteks pasar di hero (berapa dilirik vs dilepas + total
agregat). Label tanpa angka = tempelan.
8. **Grafik harus ber-satuan manusia.** Format tick sumbu dalam unit
singkat (Rp200B, bukan 200000000000), tulis periode data + sumber di
bawah grafik. Auto-scale bawaan chart yang dramatis + tick mentah 12
digit membuat data benar terlihat rusak.

## Upgrade: poles narasi via LLM (saat template terasa robotik)

Kalau hero/rules summary terasa templat, tambah lapisan poles LLM — TETAP
grounded, LLM hanya memoles kata, tidak pernah menghitung:

1. Backend poles SEKALI per periode (mis. sekali per briefing harian),
   cache hasilnya (kolom DB / field di payload), sajikan cache seterusnya
   — jangan panggil LLM tiap page load.
2. Best-effort: kegagalan LLM apa pun → string kosong → FE fallback ke
   ringkasan rules. LLM tidak pernah di path kritis (aturan/skor lokal dulu).
3. Prompt grounded: "setiap angka WAJIB dari data — jangan mengarang",
   batasi panjang (tepat 3 kalimat / maks 150 kata), bahasa ikut user.
4. FE: pakai narasi bila non-kosong, else rules. Satu field opsional
   (mis. `narasi`, `narasi_awam`) menumpang respons yang sudah ada —
   tetap tanpa endpoint baru bila bisa.
5. Generate sinkron saat user klik (mis. tombol report) rawan timeout
   cold-start — lebih aman precompute + cache, atau siapkan retry di FE.

## Pitfall

- Agregat saran risiko dari kategori terbesar dulu, baru item tunggal — saran yang hanya cek bobot top-1 (mis. "sebaran lumayan" karena top ticker < 40%) berbohong saat satu kategori mendominasi (mis. 3 sektor tapi satu sektor 65%).
- Baca definisi `variant` di `ui/*.tsx` lokal SEBELUM pakai nama variant
dari dok upstream — port shadcn mengganti nama variant (Badge pakai
`error`, bukan `destructive`); nama yang salah gagal di typecheck.
- Nilai halaman data-driven SETELAH resource settle: first paint selalu
menampilkan fallback loading walau API 200 berisi data — query ulang DOM
setelah jeda sebelum menilai kosong/penuh.
- Pisahkan warna sinyal vs warna bukti — badge verdict konsisten se-app
(mis. hijau = kabar baik, merah = waspada); bar proporsi "bukti dari mana"
pakai hue netral yang berbeda, karena user membaca warna yang sama sebagai
arti yang sama.
- Cap fan-out LLM per request sinkron — tiap panggilan menambah satu
round-trip belasan detik; N × panggilan melewati read-timeout reverse-proxy
(60s) menjadi 504 dengan baris yang sudah ter-persist tapi tak lengkap.
Hitung derivasi DULU, persist SEKALI dalam satu write (atau precompute +
cache), supaya reload/retry selalu dapat payload lengkap.

---

# Novelty vs usability — arah radikal yang ditolak user

## Kronologi
1. User pilih arah via clarify: **Constellation Node Graph** (three.js force
   layout, navigasi = terbang antar node), semua 9 route sekali jalan,
   theme toggle dipertahankan. Plan 13 task ditulis & disetujui.
2. Dieksekusi penuh dan SHIP dengan semua gerbang hijau:
   - biome 0 error 0 warning, tsc clean, bun:test modul murni pass,
     build sukses, smoke 9×200 lokal + live, GHA "Build & Deploy (Nix)" hijau.
   - browser_vision konfirmasi "not a standard dashboard template" (lolos
     checklist anti-default skill ini).
3. User tetap menolak: *"jelek ternyata tidak memudahkan user experience,
   ganti lagi ke yg memudahkan user tapi keren, hapus juga bekas refrensi
   refrensi sebelumnya."*
4. Dibalikkan total ke commit basis usable sebelum eksperimen (`git checkout
   <base> -- src package.json pnpm-lock.yaml` + rm direktori baru), deps
   `three`/`d3-force` dicabut lagi, grep residu = 0. Satu-satunya yang
   dipertahankan: glass surface sedikit lebih transparan agar ambient
   starfield lama terlihat.

## Pelajaran inti
- **Gerbang teknis TIDAK menangkap kegagalan UX.** Semua cek (lint/build/smoke/
  CI/vision "bukan template") lolos, produk tetap ditolak. Satu-satanya gate
  untuk usability adalah USER memakainya; anggap rombak eksotis sebagai PoC
  berumur pendek, siap dibalikkan.
- **"Keren" yang diminta user = polish DI ATAS struktur usable** (ambient hidup,
  glow aksen, skeleton, stagger, micro-interaction) — BUKAN metafora navigasi
  baru. Struktur familiar (rail/topbar/panel) adalah fitur, bukan musuh;
  yang dilarang user adalah RE-SKIN kosong, bukan struktur itu sendiri.
- **Selalu kerjakan di atas commit basis yang bersih.** Karena tiap phase
  di-commit atomic, rollback = checkout file dari base commit + rm direktori
  baru + cabut deps, bukan forensik manual.
- **Hapus bekas sampai nol**: grep semua nama modul/import/deps eksperimen
  setelah revert; jangan sisakan file mati atau dependensi yatim.
- Kontras dengan insiden 2026-08-15 (holy-trinity-trap.md): saat itu re-skin
  ditolak karena TIDAK beda struktural. Sekarang perubahan struktural radikal
  juga ditolak karena TIDAK memudahkan. Titik manisnya: struktur operasional
  familiar + perubahan visual/interaksi yang nyata + polish detail.

## Checklist tambahan (di luar checklist anti-default)
- [ ] Metaphor eksotis sudah dikonfirmasi user MAU dipakai harian (bukan cuma
      "keren") SEBELUM eksekusi penuh? Kalau ragu → ship sebagai branch/PoC
      terpisah, jangan langsung ke main.
- [ ] Rollback path jelas: commit basis mana yang di-restore kalau user tolak?
- [ ] Setelah rollback: grep residu 0 + deps dicabut + smoke ulas 9 route.

---

# Mono + game-menu RESOLUTION (2026-08-24) — what the user accepted

Companion to `novelty-usability-rejection.md`. After the constellation
rollback, THIS direction shipped and was accepted. Commits 5f42c17,
1c8c0ca, 440ec41; live-verified on imphnen.asepharyana.my.id.

## The accepted brief
User: "temanya hitam putih tapi dengan animasi mirip menu game yang keren
untuk sidebar dan isinya juga keren, pastikan ringan di mobile."

## What that translated to (all polish ON TOP of the usable shell)
1. **Monochrome theme** — semantic tokens (`--color-signal/amber/vermilion`)
   became luminance greys in globals.css (dark+light); WebGL haze greyed via
   SIGNAL_RGB triplets; danger = inverted black/white badge + pulse (no red).
2. **Game-menu sidebar animation** — CSS-only `.game-nav-item` (corner
   brackets via clip-path ::before/::after, one-shot light sweep child span,
   staggered entrance via inline `--i` index var), `.game-marker` active
   triangle ▸ with nudge loop; mobile dock = white top bar for active tab;
   `.game-frame` cut-corner panel decoration on hero.
3. **Mobile lightness gate** — AmbientCanvas WebGL early-return when
   <768px / pointer:coarse / saveData / deviceMemory≤4; glass blur 18→8px
   <md; shorter durations; shimmer/scan-line hidden <md.
4. **Bugfix found during visual verify** — `usePathname()` returns
   `/dashboard/` (trailingSlash:true) so strict `isActivePath` never matched;
   nav active state was silently dead in prod. Normalize trailing slash.

See the GMW frontend skill (`gmw-frontend-design-system`) for the mobile-lightness gate details.

## Why this matters for future redesigns
- "Keren" from this user = decisive THEME + characterful ANIMATION +
  PERFORMANCE, applied to the familiar shell — not a new navigation metaphor.
- Verify visually by asking about the SPECIFIC requested feature ("corner
  brackets and triangle marker visible on the active item?") — DOM geometry
  check first (getBoundingClientRect), vision second; tiny 7–11px markers get
  missed by generic screenshot review.

---

# Extending an already-accepted rombak direction to more routes

Companion to `novelty-usability-rejection.md` and `mono-gamemenu-resolution.md`.
Those cover the FIRST design decision (what direction to take, and why a
radical navigation metaphor got rejected). This file covers the FOLLOW-UP
task: user says "rombak route X juga" / "lanjutin ke route lain" after a
tactical-HUD + GSAP + monochrome direction is ALREADY accepted on some routes.

This is a follow-up guide for extending an already-approved dashboard direction to additional routes. See the **Relasi** table in `references/ui-rebuild.md` for its routing entry.

## Principle: this is an EXTENSION, not a new design decision

Don't re-litigate the visual language. Check which routes are stale vs
already revamped:
```
git log --oneline -1 -- src/app/(dashboard)/<route>
```
Routes with an old commit message are next in line; routes with the GSAP/HUD
commit are done. Reuse the established hooks (e.g. `useStaggerReveal` in
`src/hooks/use-gsap-animation.ts`) instead of hand-rolling GSAP per component.

## Give each route ONE distinct micro-interaction motif

its own atomic commit + CI + live-verify:

| Route class | Motif |
|---|---|
| roster/list | per-item bar-fill (`width` tied to a derived score) + stagger reveal |
| live-presence (voice/speakers) | `useGSAP` `gsap.timeline({repeat:-1, yoyo:true})` pulse loop scoped ONLY to currently-active nodes; `tl.kill()` + `gsap.set(nodes, {clearProps: "..."})` on the effect cleanup return |
| log/feed | reuse the existing `.scan-line` CSS utility if present — check `globals.css` before adding a new animation class, it may already be in the reduced-motion kill-list |
| alert/queue | inverted-mono badge (`bg-ink text-canvas`, no color) + `gsap.timeline({repeat:-1, yoyo:true})` opacity pulse, gated to only run while count > 0 |
| metrics/leaderboard | GSAP count-up (`gsap.to({val:0}, {val:target, onUpdate: () => el.textContent = ...})`) synced with a `scaleX` bar-fill reveal, `transformOrigin: "left center"` |
| low-traffic/reference | plain CSS accordion via `grid-template-rows: 0fr` → `1fr` transition on the wrapping div — no JS animation needed, cheap and correct; don't reach for GSAP height tweens here |

## Non-negotiables even in a batch sweep

- One atomic commit PER ROUTE, even when the user's ask is "rombak semua
  route sisa sekaligus". Keeps `git revert` clean if the user rejects just
  one route's direction.
- Full per-route pipeline every time: format → `biome check --write` → lint
  (0 errors AND 0 warnings) → `tsc --noEmit` → build → commit → push →
  `gh run watch` → live `browser_vision` check on the deployed URL.
- Never claim a route "shipped" from reading code — always confirm via a real
  live screenshot/vision check that the route renders, nav/theme-toggle/
  command-palette still work, and the motif is visible.

## Pitfall: `gh run watch <id>` times out on multi-job matrix workflows

runs 4-6 parallel jobs, ~2-4min each) routinely blow past the foreground
180s cap on `gh run watch`. This is NOT a failure signal — just re-issue the
exact same `gh run watch <id> --exit-status` call again. It either resumes
streaming remaining job output or immediately returns "Run ... has already
completed with 'success'". Don't fall back to polling `gh run list` in a
loop; the re-watch call is simpler and gives the same pass/fail signal in one
shot.

---

# Ambient field — background generatif (bukan template)

Working code pattern untuk background ambient generative yang BUKAN template.

## AmbientField.tsx (full-bleed canvas haze)

```tsx
"use client";
import { useEffect, useRef } from "react";

type Signal = "neutral" | "signal" | "amber" | "vermilion";
const SIGNAL_RGB: Record<Signal, [number, number, number]> = {
  neutral: [0.52, 0.49, 0.46],
  signal: [0.78, 0.85, 0.62],
  amber: [0.95, 0.78, 0.42],
  vermilion: [0.86, 0.32, 0.28],
};

export function AmbientField({ load = 0.3, signal = "signal" }: { load?: number; signal?: Signal }) {
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const loadRef = useRef(load);
  const signalRef = useRef<[number, number, number]>(SIGNAL_RGB[signal]);
  const rafRef = useRef<number>(0);

  useEffect(() => { loadRef.current = load; }, [load]);
  useEffect(() => { signalRef.current = SIGNAL_RGB[signal]; }, [signal]);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    if (!ctx) return;
    let w = 0, h = 0;
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const resize = () => {
      w = canvas.clientWidth; h = canvas.clientHeight;
      canvas.width = w * dpr; canvas.height = h * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    };
    resize();
    const ro = new ResizeObserver(resize);
    ro.observe(canvas);

    const N = 90;
    const pts = Array.from({ length: N }, () => ({
      x: Math.random(), y: Math.random(),
      z: Math.random() * 0.8 + 0.2,
      vx: (Math.random() - 0.5) * 0.0004,
      vy: (Math.random() - 0.5) * 0.0004,
      r: Math.random() * 1.5 + 0.5,
    }));

    const draw = () => {
      const [cr, cg, cb] = signalRef.current;
      const speed = 0.4 + loadRef.current * 1.6;
      ctx.fillStyle = "rgba(244, 240, 234, 0.06)";
      ctx.fillRect(0, 0, w, h);
      for (const p of pts) {
        p.x += p.vx * speed; p.y += p.vy * speed;
        if (p.x < 0) p.x += 1; if (p.x > 1) p.x -= 1;
        if (p.y < 0) p.y += 1; if (p.y > 1) p.y -= 1;
        const px = p.x * w, py = p.y * h;
        const rad = p.r * p.z * (1 + loadRef.current);
        const alpha = 0.05 + p.z * 0.12;
        ctx.beginPath(); ctx.arc(px, py, rad, 0, Math.PI * 2);
        ctx.fillStyle = `rgba(${Math.round(cr*255)}, ${Math.round(cg*255)}, ${Math.round(cb*255)}, ${alpha})`;
        ctx.fill();
      }
      const grad = ctx.createRadialGradient(w/2, h/2, 0, w/2, h/2, Math.max(w,h)*0.6);
      grad.addColorStop(0, `rgba(${Math.round(cr*255)}, ${Math.round(cg*255)}, ${Math.round(cb*255)}, 0.03)`);
      grad.addColorStop(1, "rgba(0,0,0,0)");
      ctx.fillStyle = grad; ctx.fillRect(0, 0, w, h);
      rafRef.current = requestAnimationFrame(draw);
    };
    rafRef.current = requestAnimationFrame(draw);
    return () => { cancelAnimationFrame(rafRef.current); ro.disconnect(); };
  }, []);

  return (
    <canvas ref={canvasRef} aria-hidden
      className="pointer-events-none absolute inset-0 -z-10 h-full w-full" />
  );
}
```

## View layout (floating overlay, bukan container)

```tsx
<div className="relative h-[calc(100svh-3rem)] w-full overflow-hidden bg-[var(--color-canvas)]">
  <AmbientField load={load} signal={signal} />

  {/* metric cluster — top right, floating, no box */}
  <div className="absolute right-6 top-6 flex flex-col items-end gap-1 font-mono text-right">
    <span className="text-[10px] uppercase tracking-[0.3em] text-[var(--color-ink-soft)]">watched</span>
    <span className="display text-5xl font-medium tabular-nums leading-none text-[var(--color-ink)]">
      {total.toLocaleString()}
    </span>
    {/* clean / warn / flag counts */}
  </div>

  {/* headline — bottom left, massive */}
  <div className="absolute bottom-20 left-6 max-w-[60vw]">
    <h1 className="display text-[clamp(3rem,9vw,7rem)] font-medium leading-[0.95] tracking-tight text-[var(--color-ink)]">
    </h1>
  </div>

  {/* event ribbon — center drift */}
  <div className="absolute left-1/2 top-1/2 w-[min(90vw,900px)] -translate-x-1/2 -translate-y-1/2">
    {/* seed events mapped from activity.daily */}
  </div>

  {/* command whisper — very bottom */}
  <div className="absolute inset-x-0 bottom-0"><DashCommandLine /></div>
</div>
```

## Layout root (scope routing biar gak regress)

```tsx
// (dashboard)/layout.tsx
const pathname = usePathname();
const isConsole = pathname === "/dashboard" || pathname === "/dashboard/";
// isConsole → <AmbientShell>{children}</AmbientShell>  (no TopBar/LeftRail)
// else → <ClassicShell>...  (Spine + StatusBar + padded main)
```

AmbientShell: `<div className="h-[calc(100svh-3rem)] w-full overflow-hidden">{children}</div>`
— tidak ada shell chrome sama sekali.

---

# Tactical HUD & GSAP Reactive Stages Pattern

Pola rombak dashboard berbasis **Tactical HUD** yang mengombinasikan layout spasial dengan lifecycle animasi GSAP (`@gsap/react` / `useGSAP`).

## 1. Ergonomi Spasial (Non-Holy Trinity)
- **Top HUD Telemetry Bar:** Status koneksi real-time, active node badge, versi build tanpa memakan vertical viewport.
- **Staggered Metric Cluster:** Mengelompokkan stream telemetry (messages, flagged, 24h unique users, audio buffers) menggunakan visual tile ber-stagger.
- **Side Integrity Gauge:** Menggunakan SVG Radial Gauge untuk rasio kebersihan pesan / health score.
- **Hover Micro-interactions:** Nav rail dock dengan GSAP entry stagger dan tactical HUD tooltip `› Label`.

## 2. GSAP Lifecycle & Cleanup
- Gunakan `useGSAP` dengan `{ scope: containerRef, dependencies: [...] }` untuk mencegah memory leak saat WebSocket/SWR memicu state update.
- Respect `prefers-reduced-motion` secara eksplisit sebelum menjalankan tweens.
- Gunakan `clearProps: "transform,filter"` di akhir animasi agar DOM tidak terkunci CSS transform inline.
