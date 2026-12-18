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
