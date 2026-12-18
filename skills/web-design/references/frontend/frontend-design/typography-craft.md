# UI Typography Craft (bencium typography skill — distilled from Matthew Butterick's *Practical Typography*)

Aturan permanen, bukan tren. Distilasi dari https://practicaltypography.com. Terapkan otomatis pada SEMUA UI dengan teks terlihat; saat review, flag pelanggaran.

## Karakter

### Quotes & Apostrof — Selalu Curly
- Straight quotes adalah artefak typewriter. Gunakan `&ldquo;` `&rdquo;` untuk double, `&lsquo;` `&rsquo;` untuk single.
- Apostrof selalu menunjuk ke bawah — identik dengan closing single quote `&rsquo;`. Smart-quote engines salah memasukkan opening quotes sebelum decade abbreviations ('70s) dan word-initial contractions ('n). Fix dengan `&rsquo;` eksplisit.
- `<q>` tag otomatis menerapkan curly quotes saat `<html lang="en">` diset.
- **PITFALL JSX**: Unicode escape (`\u2019`, `\u201C`) TIDAK bekerja di JSX text content — render literal `\u2019`. Yang bekerja: (1) karakter UTF-8 asli langsung di source (preferred), (2) ekspresi JSX `Don{'\u2019'}t`, (3) entity HTML `&rsquo;` hanya di file HTML. Di string literal JavaScript, `\u2019` bekerja normal.

### Dash & Hyphen — Tiga Karakter Berbeda
| Karakter | HTML | Pakai untuk |
|---|---|---|
| - (hyphen) | `-` | Kata majemuk (cost-effective), line breaks |
| – (en dash) | `&ndash;` | Rentang (1–10), koneksi (Sarbanes–Oxley Act) |
| — (em dash) | `&mdash;` | Sentence breaks—seperti ini |

Jangan pernah mengaproksimasi dengan `--` atau `---`. Hyphen untuk compound names (marriage); en dash untuk joint authorship.

### Ellipsis — Satu Karakter
`&hellip;` (…), bukan tiga titik. Spasi sebelum dan sesudah; gunakan `&nbsp;` di sisi yang menempel teks. Untuk dialog terputus, prefer em dash daripada ellipsis.

### Math & Measurement
`&times;` untuk perkalian, `&minus;` untuk pengurangan. Foot/inch marks — SATU-SATUNYA pengecualian curly quotes: harus STRAIGHT `&#39;` (foot), `&quot;` (inch). Gunakan `&nbsp;` antar nilai: `6&#39;&nbsp;10&quot;`.

### Trademark & Copyright
Simbol asli: `&copy;` `&trade;` `&reg;`, jangan pernah (c) (TM) (R). ™/® superscript tanpa spasi sebelum. © inline, diikuti `&nbsp;` lalu tahun. "Copyright ©" redundan — kata ATAU simbol, bukan keduanya.

### Punctuation Lain
- Semicolons menggabungkan independent clauses. Colons memperkenalkan completion. Jangan dicampur.
- Exclamation points: budget SATU per dokumen panjang. Jangan pernah beberapa beruntun.
- Ampersands benar hanya di proper names. Tulis "and" di body text.
- Emoji: OK di email/Slack. Jangan pernah di formal documents atau professional UI copy.

## Spacing

- **Tepat satu spasi setelah punctuation.** Selalu. Dua spasi menciptakan rivers dan merusak keseimbangan teks.
- `&nbsp;` mencegah line break: sebelum numeric refs (`&sect;&nbsp;42`, `Fig.&nbsp;3`), setelah © (`&copy;&nbsp;2025`), setelah honorifics (`Dr.&nbsp;Smith`), antar foot/inch.
- Jangan pernah tahan spacebar. Jangan pernah double carriage return untuk spacing. HTML meng-collapse semua whitespace ke satu spasi (kecuali `&nbsp;`).

## Text Formatting

- **Bold ATAU italic. Mutually exclusive.** Jangan pernah dikombinasikan.
- Gunakan sesedikit mungkin. Jika semuanya emphasized, tidak ada yang emphasized.
- Serif: italic untuk gentle, bold untuk strong. Sans serif: bold saja — italic sans nyaris tidak terlihat.
- Jangan pernah bold seluruh paragraf. Jangan pernah quotation marks untuk emphasis.
- **Underlining — tidak pernah.** Untuk web links: `text-decoration-thickness: 1px; text-underline-offset: 2px`.
- **All caps** — kurang dari satu baris, SELALU letterspaced 5–12% (`letter-spacing: 0.06em`). Kerning harus on. Jangan pernah capitalize seluruh paragraf.
- **Point size**: print 10–12pt; web 15–25px. Default 12pt adalah relic typewriter. Setengah-point berbeda itu penting. Gunakan `clamp()` untuk fluid web sizing.
- **Kerning — selalu on**: `font-feature-settings: "kern" 1; text-rendering: optimizeLegibility;`
- **Alternate figures**: `font-variant-numeric: tabular-nums lining-nums` untuk tabel angka (data tables); oldstyle (`"onum"`) untuk body text.
- **Font selection**: (1) tidak ada goofy fonts (novelty/script/handwriting/circus) di pekerjaan profesional; (2) tidak ada monospaced untuk body text — code only; (3) print body: strongly prefer serif; (4) web body: serif atau sans sama-sama oke di layar modern.
- **Mixing fonts**: maks 2 font. Tiap font peran konsisten. Bisa serif+serif atau sans+sans. Kontras lebih rendah sering lebih efektif daripada kontras tinggi.

## Page Layout

- **Body text first** — set body text sebelum apa pun. Empat keputusan menentukan segalanya: font, point size, line spacing, line length.
- **Line length — 45–90 karakter.** Faktor #1 readability yang salah dipahami desainer. #1 flaw di responsive web layouts. Ukur dalam karakter, bukan inci. Test alfabet: 2–3 lowercase alphabets per line. CSS: `max-width: 65ch`.
- **Line spacing — 120–145% dari point size.** `line-height: 1.2` sampai `1.45`. Single (~117%) terlalu tight; double (~233%) terlalu loose.
- **Margins**: web pakai `max-width` pada text containers plus `padding`. Jangan takut white space — margin generous terlihat profesional.
- **Text alignment**: left-align untuk web (default). Justified butuh `hyphens: auto` — browser engines kasar. Centered: hemat, hanya untuk judul pendek (< 1 baris). Jangan pernah center seluruh blok teks.
- **Paragraph separation — indent ATAU space, jangan keduanya**: first-line indent 1–4× point size (`text-indent: 1.5em`), atau space antar paragraf 50–100% ukuran font (`margin-bottom: 0.75em`). Jangan pernah double `<br>`.
- **Headings — maks 3 level**: (1) jangan all-caps headings kecuali sangat pendek + letterspaced; (2) jangan underline; (3) jangan center; (4) tekankan dengan space di atas dan bawah; (5) pakai bold, bukan italic; (6) increment point size terkecil yang dibutuhkan (body 11pt → heading 13pt, bukan 18pt); (7) `hyphens: none` pada headings; (8) space di atas > space di bawah (heading terkait dengan teks yang mengikuti); (9) keep heading dengan paragraf berikutnya; (10) tiered numbers (1.1, 2.1) daripada roman numerals (I.A.1.a.i).
- **Tables — hapus borders, tambah padding**: data menciptakan implied grid; borders menambah clutter. Simpan hanya rule tipis di bawah header row. `padding: 0.5em 1em`. Tabular figures untuk kolom angka. Right-align numbers.
- **Flow control**: widows/orphans — `orphans: 2; widows: 2` di print CSS. Soft hyphens `&shy;` untuk kata yang membingungkan hyphenation engines.
- **Columns**: web columns awkward (indefinite bottom edge). Grids memandu, bukan menjamin — aligning ugly ke grid tetap menghasilkan ugly.

## Responsive Web Typography

**Aturan tidak berubah dengan ukuran layar.** Line length, line spacing, hierarchy yang sama.

1. Skala `font-size` dan container `width` bersamaan
2. Selalu `max-width` pada text containers — jangan pernah edge-to-edge text
3. Jangan gunakan `ch` unit untuk pengukuran persis (hanya mengukur zero width)
4. `clamp()` untuk fluid scaling: `font-size: clamp(16px, 2.5vw, 20px)`
5. Mobile minimum: `padding: 0 1rem` pada text containers
6. Kegagalan umum: images/nav diskalakan hati-hati, body text diabaikan

## Screen Considerations

"Sans serif untuk screens" benar untuk 72dpi dan sekarang usang — serif bekerja baik di layar modern. Dark mode: kurangi weight sedikit. Test di macOS dan Windows (antialiasing berbeda).

## Maxims of Page Layout

1. **Body text first** — 4 propertinya menentukan segalanya
2. **Foreground vs background** — jangan biarkan chrome mengungguli body text
3. **Smallest visible increments** — half-points penting
4. **When in doubt, try both** — buat sampel, jangan berteori
5. **Consistency** — hal yang sama terlihat sama
6. **Relate new to existing** — setiap elemen mengonstrain elemen berikutnya
7. **Keep it simple** — 3 warna dan 5 font? Pikirkan lagi
8. **Imitate what you like** — tiru tipografi bagus dari dunia nyata
