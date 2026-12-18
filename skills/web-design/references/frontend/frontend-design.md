# Frontend Design

Satu-satunya skill desain FE yang kamu butuhkan: pendekatan desain-lead studio kecil yang memberi setiap klien identitas visual yang tidak bisa disalahartikan sebagai milik orang lain. Client ini sudah menolak proposal yang terasa templated — dia membayar untuk sudut pandang yang disengaja: pilihan berani dan opiniatif soal palet, tipografi, dan layout yang spesifik untuk brief ini.

**Jangan langsung nulis kode.** Kerjakan proses dulu: ground → arah → token → critique → build → critique lagi.

## Peta Materi (dari mana sumbernya)

| Layer | Sumber | File |
|---|---|---|
| Filosofi & proses desain | anthropics/skills `frontend-design` | `references/frontend/frontend-design/design-philosophy.md` |
| Persona desainer & craft specs (a11y, responsive, motion, design-system template) | bencium marketplace | `references/frontend/frontend-design/bencium-craft.md` |
| Filosofi dalam: relationship/agentic UX, human-architect, renaissance (threshold angka, protokol, quotes) | bencium marketplace (REFERENCE/CHECKLIST/EXAMPLES) | `references/frontend/frontend-design/bencium-philosophy.md` |
| Craft tipografi (Practical Typography) | bencium typography skill | `references/frontend/frontend-design/typography-craft.md` |
| Protokol audit UI (3 fase, reduction filter) | bencium design-audit | `references/frontend/frontend-design/design-audit.md` |
| Intelijen desain: 84 style, 192 palet, 74 pairing font, 99 UX guidelines, charts, landing patterns | ui-ux-pro-max | `references/frontend/frontend-design/uupm-intelligence.md` + `scripts/frontend/frontend-design/uupm/search.py` |
| Checklist kualitas implementasi web | vercel-labs web-interface-guidelines | `references/frontend/frontend-design/web-interface-guidelines.md` |
| Token system 3-layer + pre-delivery checklist | ui-ux-pro-max design-system | `references/frontend/frontend-design/uupm-intelligence.md` |

## Proses (ikut urutan ini)

### 1. Ground di subjek
Kalau brief tidak mematok produk/subjeknya, patok sendiri sebelum desain: nama satu subjek konkret, audiensnya, dan satu pekerjaan utama halaman itu — dan nyatakan pilihanmu. Kalau ada memori soal preferensi user atau konteks yang sedang dibangun, pakai sebagai petunjuk. Dunia subjeknya sendiri — material, instrumen, artefak, vernakular — adalah sumber pilihan desain yang khas. Bangun dengan konten dan materi nyata dari brief sepanjang proses.

### 2. Pilih persona desain (bencium)
Sebelum memulai, pilih mode desain — tiap persona punya filosofi, workflow, dan do/don't sendiri (detail di `references/frontend/frontend-design/bencium-craft.md`):
- **Controlled UX Designer** — default yang aman: unik tapi terkontrol, material honesty, functional layering (bukan shadow/depth), obsessive detail, ALWAYS present trade-offs. Cocok untuk hampir semua brief.
- **Impact Designer** — untuk halaman yang harus menonjol di keramaian (marketing, landing, portfolio): bold, editorial, emotional. Risiko lebih tinggi, aksesibilitas tetap dijaga.
- **Innovative UX Designer** — untuk produk yang butuh kebaruan interaksi (dashboard kompleks, tools): pola interaksi baru, tapi tetap accessible.
- **Human Architect** — untuk proyek yang butuh struktur informasi yang dalam: architecture > decoration.

Kalau brief tidak menentukan, mulai dengan Controlled, naikkan intensitas kalau brief meminta.

### 3. Brainstorm: token system ringkas (2-pass)
Pass 1 — buat rencana desain pendek dari brief:
- **Color**: palet 4–6 nilai hex bernama.
- **Type**: typeface untuk 2+ peran (display face yang berkarakter dipakai dengan hemat, body face pelengkap, utility face untuk caption/data bila perlu).
- **Layout**: konsep layout, prosa satu kalimat + ASCII wireframe untuk ide dan bandingkan.
- **Signature**: satu elemen unik yang halaman ini akan diingat olehnya — yang mewujudkan brief dengan cara yang tepat.

Pass 2 — tinjau rencana terhadap brief SEBELUM build: kalau ada bagian yang terbaca seperti default generik yang akan kamu produksi untuk halaman serupa — revisi bagian itu, sebutkan apa yang kamu ubah dan kenapa. Hanya setelah mengonfirmasi keunikan relatif rencana desainmu, mulai tulis kode, ikuti rencana yang direvisi persis, dan turunkan setiap keputusan warna/type dari rencana itu.

> **Cek cepat kalibrasi — tiga look "AI-generated" yang sedang klaster:**
> 1. background cream hangat (~#F4F1EA) + serif display kontras tinggi + aksen terracotta;
> 2. background hampir hitam + satu aksen acid-green/vermilion terang;
> 3. layout broadsheet: hairline rules, zero border-radius, kolom padat ala koran.
> Semuanya sah untuk sebagian brief, tapi itu *default*, bukan *pilihan*. Kalau brief mematok arah visual, ikuti persis kata-kata brief. Kalau brief membiarkan sumbu bebas, jangan habiskan kebebasan itu untuk salah satu default ini.

### 4. Bangun dengan referensi data (kalau perlu)
Pakai engine pencarian uupm untuk panduan spesifik:

```bash
python3 scripts/frontend/frontend-design/uupm/search.py "<query>" --domain style      # cari style UI (84 style)
python3 scripts/frontend/frontend-design/uupm/search.py "<query>" --domain color      # cari palet warna (192 palet)
python3 scripts/frontend/frontend-design/uupm/search.py "<query>" --domain typography # cari pairing font (74 pairing)
python3 scripts/frontend/frontend-design/uupm/search.py "<query>" --domain ux         # cari guideline UX (98 rules)
python3 scripts/frontend/frontend-design/uupm/search.py "<query>" --domain landing    # cari landing page pattern
python3 scripts/frontend/frontend-design/uupm/search.py "<query>" --domain chart      # cari chart type
python3 scripts/frontend/frontend-design/uupm/search.py "<query>" --domain product    # cari rekomendasi per tipe produk
python3 scripts/frontend/frontend-design/uupm/search.py "<query>" --stack nextjs      # cari guidance per framework
python3 scripts/frontend/frontend-design/uupm/search.py "<query>" --design-system -p "<Project>"   # generate full design system
python3 scripts/frontend/frontend-design/uupm/search.py "<query>" --design-system --variance 7 --motion 5 --density 6 -p "<Project>"
```

Domain yang tersedia: `style, color, chart, landing, product, ux, typography, google-fonts, icons, gsap, react, web`. Stack: `react, nextjs, vue, svelte, astro, swiftui, react-native, flutter, nuxtjs, nuxt-ui, html-tailwind, shadcn, jetpack-compose, threejs, angular, laravel`.

### 5. Prinsip desain (dari anthropics + bencium)
- **Hero adalah tesis.** Buka dengan hal paling karakteristik dari dunia subjek, dalam bentuk apa pun yang masuk akal: headline, gambar, animasi, demo live, momen interaktif. Angka besar dengan label kecil, statistik pendukung, dan aksen gradien adalah jawaban template — hanya pakai kalau itu benar-benar pilihan terbaik.
- **Tipografi membawa kepribadian halaman.** Pasangkan display dan body face dengan sengaja, bukan keluarga yang sama yang kamu ambil untuk proyek lain. Set skala type yang jelas dengan weight, width, spacing yang disengaja. Buat perlakuan type-nya sendiri jadi bagian yang memorable dari desain, bukan kendaraan netral konten.
- **Struktur adalah informasi.** Perangkat struktural — penomoran, eyebrows, dividers, label — harus menyandikan sesuatu yang benar tentang konten, bukan menghiasinya. Nomor 01/02/03 hanya tepat kalau kontennya memang sekuens.
- **Manfaatkan motion dengan sengaja.** Satu momen orkestrasi biasanya lebih mengena daripada efek tersebar. Kadang kurang lebih — animasi ekstra bikin desain terasa AI-generated.
- **Sesuaikan kompleksitas dengan visi.** Maksimalis butuh eksekusi rumit; minimalis butuh presisi spacing, type, detail. Elegansi adalah mengeksekusi visi yang dipilih dengan baik.
- **Material honesty** (bencium): tombol mengomunikasikan affordance lewat warna/spacing/typography, BUKAN shadow. Kartu pakai border + beda background, bukan depth. Hierarchy lewat scale, weight, spacing — bukan elevation.
- **Habiskan keberanian di satu tempat.** Biarkan signature element jadi satu-satunya hal yang memorable; jaga sisanya tenang dan disiplin. Potong dekorasi yang tidak melayani brief. (Nasihat Chanel: sebelum keluar rumah, lihat cermin dan lepas satu aksesori.)

### 6. Critique & build
- Pikirkan banyak hal di thinking; hanya tunjukkan ide ke user saat confidence sudah tinggi.
- Perhatikan specificity CSS — mudah menghasilkan class yang saling membatalkan (terutama selector berbasis tipe vs class) untuk padding/margin antar section.
- Responsive sampai mobile, keyboard focus terlihat, reduced motion dihormati — quality floor tanpa diumumkan.
- Screenshot karya sendiri kalau environment mendukung — gambar bernilai 1000 token.

### 7. Verifikasi: checklist kualitas web (vercel)
Sebelum selesai, periksa `references/frontend/frontend-design/web-interface-guidelines.md` — checklist konkret per kategori: accessibility, focus states, forms, animation, typography, content handling, images, performance, navigation & state, touch, safe areas, dark mode, locale/i18n, hydration safety, hover states, copy. Plus daftar anti-pattern yang wajib diflag. Ini juga dipakai saat user minta "review UI", "audit design", "check accessibility".

### 8. Pre-delivery checklist (uupm)
- [ ] Tidak ada emoji sebagai icon — pakai SVG (Heroicons/Lucide)
- [ ] `cursor-pointer` di semua elemen klikabel
- [ ] Hover states dengan transisi halus (150–300ms)
- [ ] Light mode: kontras teks ≥ 4.5:1; Dark mode: `color-scheme: dark`
- [ ] Focus states terlihat untuk keyboard nav
- [ ] `prefers-reduced-motion` dihormati
- [ ] Responsive: 375px, 768px, 1024px, 1440px
- [ ] Hindari "AI purple/pink gradients" dan gradient generik tanpa alasan
- [ ] Spacing pakai scale konsisten (token), bukan angka acak

## Menulis copy dalam desain

Kata-kata muncul dalam desain untuk satu alasan: membuatnya lebih mudah dipahami, dan karena itu lebih mudah dipakai. Mereka material desain, bukan dekorasi.

- Tulis dari sisi pengguna akhir. Namai hal-hal sesuai yang orang kendalikan dan kenali, jangan pernah sesuai cara sistem dibangun. "Seseorang mengelola notifikasi", bukan "webhook config".
- Aktif voice sebagai default: kontrol harus bilang persis apa yang terjadi saat dipakai — "Save changes", bukan "Submit". Aksi menjaga nama yang sama sepanjang flow: tombol "Publish" menghasilkan toast "Published".
- Perlakukan failure dan emptiness sebagai momen arah, bukan mood. Error tidak minta maaf dan tidak pernah samar soal apa yang terjadi. Layar kosong adalah undangan bertindak.
- Register conversational: kata kerja polos, sentence case, tanpa filler, tone disesuaikan brand dan audiens. Satu elemen = satu pekerjaan.

## Relasi dengan skill lain (jangan duplikat)

| Kalau user minta... | Pakai |
|---|---|
| Desain from-scratch penuh (landing/deck/prototype) | **skill ini** + `claude-design` untuk workflow runtime/verifikasi |
| "Bikin kayak Stripe/Linear/Vercel" | `popular-web-designs` (54 design system siap-pakai) |
| Spec token formal (DESIGN.md) yang hidup di repo | `design-md` |
| 2-3 varian mockup cepat untuk dibandingkan | `sketch` |
| Audit kesesuaian dengan Figma | `figma-design-conformance` |
| Light/dark mode runtime di Tailwind v4 | `tailwind-v4-theming` |
| Accessibility mendalam (React/Next) | `frontend-a11y` |

Semua terkait: skill ini memberi proses + taste + data; skill lain memberi referensi visual spesifik, spec format, atau audit target.
