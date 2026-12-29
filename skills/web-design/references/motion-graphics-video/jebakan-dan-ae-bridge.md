# Jebakan yang sudah memakan korban; After Effects lewat bridge Higgsfield

## Jebakan yang sudah memakan korban

Detail dan perbaikannya di `references/motion-graphics-video/techniques.md` bagian "Jebakan":
bloom threshold rendah → layar putih; nebula additive → menumpuk lewat bloom;
selector CSS lebih spesifik mengalahkan state awal `opacity:0` → elemen
muncul mendahului animasinya; module JS di-cache browser → edit "tidak
ngefek" (pakai server `Cache-Control: no-store`); objek 3D pipih diputar
penuh di sumbu Y → jadi sebatang garis (goyangkan, jangan putar penuh);
kotak filter SVG default memotong ekor blur (lebarkan `x/y/width/height`).

## After Effects — langsung lewat bridge Higgsfield

Bila After Effects sudah terbuka, MCP bridge `ae_*` Higgsfield tersambung, dan user
meminta animasi/explainer dibangun di AE, bangun langsung lewat perintah bridge. Baca
`references/motion-graphics-video/ae-bridge-higgsfield.md`: kerangka comp lewat satu Lottie kecil, null
`CAM` per panggung (anchor & position di-nol-kan SEBELUM parenting), ilustrasi
dari SVG-kode → PNG 2× (`scripts/motion-graphics-video/ae/bridge/aset-svg.py` + `svg2png.cjs`), karakter
sebagai shape asli AE bersendi (`scripts/motion-graphics-video/ae/bridge/rig-tokoh.py`, ±90 op per tokoh),
keyframe bagian tubuh dalam ruang induk, verifikasi lewat contact sheet (relay
bila r2.dev diblokir). Hukum kartun panggung tetap berlaku penuh. Bridge tidak
bisa menyimpan/merender dan tidak bisa menyusun ulang urutan layer — sebutkan itu
dan buat layer dari belakang ke depan. Build 10 panggung ≈ 1 jam, 0 kredit.
