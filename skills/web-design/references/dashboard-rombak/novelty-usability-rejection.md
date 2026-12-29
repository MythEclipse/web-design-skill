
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
