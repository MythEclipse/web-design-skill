---
name: dashboard-rombak
description: Rombak layout dashboard ground-up, bukan re-skin template.
version: 1.0.0
author: Hermes Agent
license: MIT
tags: [dashboard, layout, redesign, frontend, ui, anti-template]
related_skills: [frontend-design, tailwind-v4-theming, frontend-a11y]
metadata:
  hermes:
    tags: [dashboard, layout, redesign, frontend, ui, anti-template]
    related_skills: []
---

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
`frontend-design` / `tailwind-v4-theming`).

## Kapan pakai

User bilang (atau mengisyaratkan): "rombak penuh fe", "recreate", "layout beda
total", "jangan boring", "bukan cuma style", "gak boleh ada yang sama dengan
sekarang", "bikin sekeren mungkin". Khususnya kalau targetnya dashboard/admin
console yang sudah punya struktur template.

JANGAN pakai untuk tweak minor, perbaikan komponen, atau ganti tema warna doang
— itu `frontend-design` / `tailwind-v4-theming`.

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
halaman", "masih boring". (Lihat `references/dashboard-rombak/holy-trinity-trap.md` untuk
contoh nyata kegagalan + perbaikan.)

## Varian: rombak untuk orang awam

Kalau user minta dashboard "dipahami orang yang tidak paham X" — itu
bukan rombak struktural, melainkan lapisan pemahaman di atas struktur
familiar. JANGAN terapkan metafora eksotis dari langkah 2; ikuti
`references/dashboard-rombak/layperson-overhaul.md` (hero narasi + verdict per item +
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
   `nextjs-ssr-live-state` → `references/nextjs/nextjs-ssr-live-state/navigation-push-noop.md`). Fix: pakai plain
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
  Frame` drift + vignette radial gradient. Lihat `references/dashboard-rombak/ambient-field.md`.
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
| Proses desain umum + taste + data | `frontend-design` |
| Ganti tema warna doang | `tailwind-v4-theming` |
| A11y mendalam | `frontend-a11y` |
| Rombak layout penuh (struktural) | **skill ini** |
| Rombak UI seluruh aplikasi (semua halaman) di atas token semantik | `references/full-app-ui-rebuild.md` |
| Dipahami orang awam (struktur tetap + lapisan narasi) | `references/dashboard-rombak/layperson-overhaul.md` |
| Lanjutkan arah yang sudah disetujui ke route lain | `references/dashboard-rombak/extending-accepted-direction-to-more-routes.md` |
| Pola HUD taktis + lifecycle GSAP | `references/dashboard-rombak/tactical-hud-gsap-pattern.md` |
