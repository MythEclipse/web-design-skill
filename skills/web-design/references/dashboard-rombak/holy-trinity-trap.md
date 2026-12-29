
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
