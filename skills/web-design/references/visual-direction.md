---
name: visual-direction
description: "Visual direction, design personas, type, palettes & styles."
---

# Frontend Design

Satu-satunya skill desain FE yang kamu butuhkan: pendekatan desain-lead studio kecil yang memberi setiap klien identitas visual yang tidak bisa disalahartikan sebagai milik orang lain. Client ini sudah menolak proposal yang terasa templated — dia membayar untuk sudut pandang yang disengaja: pilihan berani dan opiniatif soal palet, tipografi, dan layout yang spesifik untuk brief ini.

**Jangan langsung nulis kode.** Kerjakan proses dulu: ground → arah → token → critique → build → critique lagi.

## Peta Materi (dari mana sumbernya)

| Layer | Sumber | File |
|---|---|---|
| Filosofi & proses desain | anthropics/skills `frontend-design` | `references/visual-direction/design-philosophy.md` |
| Persona desainer & craft specs (a11y, responsive, motion, design-system template) | bencium marketplace | `references/visual-direction/design-personas-and-craft.md` |
| Filosofi dalam: relationship/agentic UX, human-architect, renaissance (threshold angka, protokol, quotes) | bencium marketplace (REFERENCE/CHECKLIST/EXAMPLES) | `references/visual-direction/design-philosophy.md` |
| Craft tipografi (Practical Typography) | bencium typography skill | `references/visual-direction/typography-craft.md` |
| Protokol audit UI (3 fase, reduction filter) | bencium design-audit | `references/visual-direction/design-audit.md` |
| Intelijen desain: 89 style (80 searchable, 51 active), 194 palet, 74 pairing font, 141 UX guidelines, charts, landing patterns | ui-ux-pro-max | `references/visual-direction/style-database-guide.md` + `references/visual-direction/style-database/scripts/search.py` |
| Checklist kualitas implementasi web | vercel-labs web-interface-guidelines | `references/ui-baseline-and-review.md` |
| Token system 3-layer + pre-delivery checklist | ui-ux-pro-max design-system | `references/visual-direction/style-database-guide.md` |

## Proses (ikut urutan ini)

### 1. Ground di subjek
Kalau brief tidak mematok produk/subjeknya, patok sendiri sebelum desain: nama satu subjek konkret, audiensnya, dan satu pekerjaan utama halaman itu — dan nyatakan pilihanmu. Kalau ada memori soal preferensi user atau konteks yang sedang dibangun, pakai sebagai petunjuk. Dunia subjeknya sendiri — material, instrumen, artefak, vernakular — adalah sumber pilihan desain yang khas. Bangun dengan konten dan materi nyata dari brief sepanjang proses.

### 2. Pilih persona desain (bencium)
Sebelum memulai, pilih mode desain — tiap persona punya filosofi, workflow, dan do/don't sendiri (detail di `references/visual-direction/design-personas-and-craft.md`):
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
Pakai engine pencarian ui-ux-pro-max (data & script di `references/visual-direction/style-database/`):

```bash
S=references/visual-direction/style-database/scripts/search.py
python3 "$S" "<query>" --domain style      # cari style UI (89 style, 80 searchable)
python3 "$S" "<query>" --domain color      # cari palet warna (194 palet)
python3 "$S" "<query>" --domain typography # cari pairing font (74 pairing)
python3 "$S" "<query>" --domain ux         # cari guideline UX (141 rules)
python3 "$S" "<query>" --domain landing    # cari landing page pattern (34)
python3 "$S" "<query>" --domain chart      # cari chart type (25)
python3 "$S" "<query>" --domain product    # cari rekomendasi per tipe produk (194)
python3 "$S" "<query>" --stack nextjs      # cari guidance per framework (23 stack)
python3 "$S" "<query>" --design-system -p "<Project>"   # generate full design system
python3 "$S" "<query>" --design-system --variance 7 --motion 5 --density 6 -p "<Project>"
```

Domain yang tersedia: `style, color, chart, landing, product, ux, typography, google-fonts, icons, gsap, react, web`. Stack: `react, nextjs, vue, svelte, astro, swiftui, react-native, flutter, nuxtjs, nuxt-ui, html-tailwind, shadcn, jetpack-compose, threejs, angular, laravel, javafx, wpf, winui, avalonia, uno, uwp, pyside6-qss`.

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
Sebelum selesai, periksa `references/ui-baseline-and-review.md` — checklist konkret per kategori: accessibility, focus states, forms, animation, typography, content handling, images, performance, navigation & state, touch, safe areas, dark mode, locale/i18n, hydration safety, hover states, copy. Plus daftar anti-pattern yang wajib diflag. Ini juga dipakai saat user minta "review UI", "audit design", "check accessibility".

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
| 2-3 varian mockup cepat untuk dibandingkan | `references/html-prototypes-and-decks/sketch-variants.md` |
| Light/dark mode runtime di Tailwind v4 | `tailwind-v4-theming` |
| Accessibility mendalam (React/Next) | `references/accessibility.md` |
| Feed chat/log ala Discord (urutan, scroll, mobile) | `references/react/realtime-and-ws-patterns.md` |

Semua terkait: skill ini memberi proses + taste + data; skill lain memberi referensi visual spesifik, spec format, atau audit target.

---

# Frontend Design Direction

Use this skill when the work is not just making UI function, but making it feel
purposeful, polished, and appropriate to the product domain.

Source: salvaged from stale community PR #1659 by `linus707`.

Note: ECC intentionally does not rebundle the canonical Anthropic
`frontend-design` skill. Install that from `anthropics/skills` when you want the
official upstream skill. This skill is the ECC-specific design-direction salvage
of the useful local guidance from #1659.

## When to Use

- The user asks to build a web page, app, dashboard, artifact, component, or UI.
- The user asks to make an interface more polished, distinctive, beautiful, or
  less generic.
- The implementation needs visual hierarchy, typography, color, motion, layout,
  and interaction choices.
- The current UI works but reads as flat, generic, templated, or mismatched to
  the audience.

## Design Direction

Before coding, choose a specific direction:

1. Purpose: what job does the interface do?
2. Audience: who repeats this workflow, and what do they need to scan first?
3. Tone: utilitarian, editorial, playful, industrial, refined, technical,
   maximal, minimal, dense, calm, or another explicit direction.
4. Memorable detail: one design idea that makes the result feel intentional.
5. Constraints: framework, accessibility, performance, responsiveness, and
   existing design system.

Match the direction to the domain. A SaaS operations tool should usually be
dense, quiet, and scannable. A portfolio, launch page, game, or editorial piece
can be more expressive. Do not force a landing-page composition onto a tool that
needs repeated daily use.

## Implementation Guidance

- Build the actual usable experience as the first screen unless the user
  explicitly asks for marketing copy.
- Use existing project components, tokens, icon libraries, and routing patterns
  before introducing a new visual system.
- Use real or generated visual assets when the interface depends on images,
  products, places, people, gameplay, charts, or inspectable media.
- Prefer contextual typography and spacing over generic oversized hero text.
- Keep palettes multi-dimensional: avoid a UI dominated by one hue family.
- Use CSS variables or existing design tokens so the direction remains
  coherent across states.
- Design responsive constraints explicitly: grids, aspect ratios, min/max
  sizes, stable toolbars, and fixed-format controls should not shift when labels
  or hover states appear.
- Use motion sparingly but deliberately. Prefer high-signal transitions that
  clarify state over decorative animation.
- Verify text fit on mobile and desktop. Long labels must wrap or resize
  cleanly rather than overflowing.

## Anti-Patterns

- Do not default to common generated patterns: purple gradients, decorative
  blobs, oversized cards, vague hero copy, or stock-like atmospheric media.
- Do not add UI cards inside other cards.
- Do not use a single decorative style everywhere when the domain calls for
  restraint.
- Do not hide the primary product, tool, object, or workflow behind generic
  marketing sections.
- Do not add a new dependency for a design flourish unless it clearly pays for
  itself.
- Do not describe the UI's features inside the UI when the controls can speak
  for themselves.

## When the direction has to be structural

Choosing a direction is not enough when the real problem is that every surface is
the same rounded card in a three-column grid. That failure is structural, and
this skill's advice ("do not add cards inside cards") names the symptom without
giving the method.

Load **`anti-template-ui-composition`** for the method: how to diagnose a
templated UI, how to pick a form from the question the data answers (share vs
ranking vs path vs time series vs gauge vs wire), type as the layout, rules
instead of containers, one earned accent, absence-never-coloured, and the chart
rules that stop a form from lying. It is stack-agnostic.

## Review Checklist

- The first viewport immediately communicates the product, workflow, or object.
- The visual hierarchy supports scanning and repeated use.
- Typography fits the container and does not overlap adjacent content.
- Color choices have contrast and do not collapse into a one-note palette.
- Icons are used for familiar tool actions where available.
- Responsive layout has stable dimensions for boards, grids, toolbars,
  controls, tiles, and counters.
- Assets render and carry the subject matter instead of acting as filler.
- Motion improves orientation and does not mask sluggishness.
- The result matches the repo's existing frontend conventions unless there is a
  clear reason to depart.

## Bundled Databases & Taste Libraries

| resource | load |
|---|---|
| Style/color/font/UX BM25 search DB (89 styles, 194 palettes, 74 font pairs, 141 UX rules) | `references/visual-direction/style-database/scripts/search.py` |
| Distinctive art-direction library (palettes, moves, blocks, patterns, scripts) | `references/visual-direction/direction-library/index.md` |
| Taste extraction & refinement workflows | `references/visual-direction/taste-extraction/extract-taste/SKILL.md` · `.../refine-taste/SKILL.md` |
