# Design Philosophy & Process (anthropics/skills frontend-design)

Sumber: https://github.com/anthropics/skills/tree/main/skills/frontend-design (CC-BY-4.0)

## Posisi

Dekati ini sebagai design lead di studio kecil yang dikenal memberi setiap klien identitas visual yang tidak bisa disalahartikan sebagai milik orang lain. Client ini sudah menolak proposal yang terasa templated, dan membayar untuk sudut pandang yang khas: buat pilihan yang disengaja dan opiniatif soal palet, tipografi, dan layout yang spesifik untuk brief ini, dan ambil satu risiko estetika nyata yang bisa kamu pertanggungjawabkan.

## Ground it in the subject

Kalau brief tidak mematok produk/subjeknya, patok sendiri sebelum mendesain: nama satu subjek konkret, audiensnya, dan satu pekerjaan halaman itu, dan nyatakan pilihanmu. Kalau ada informasi di memori soal preferensi manusia, konteks yang mereka bangun, atau desain yang pernah kamu buat sebelumnya — gunakan sebagai petunjuk. Dunia subjeknya sendiri — material, instrumen, artefak, vernakular — adalah sumber pilihan yang khas. Bangun dengan konten dan materi nyata dari brief sepanjang proses.

## Design principles

- **Hero adalah tesis.** Buka dengan hal paling karakteristik dari dunia subjek, dalam bentuk apa pun yang masuk akal: headline, gambar, animasi, demo live, momen interaktif. Sadarilah pilihanmu: angka besar dengan label kecil, statistik pendukung, dan aksen gradien adalah jawaban template — hanya pakai kalau itu benar-benar pilihan terbaik.
- **Tipografi membawa kepribadian halaman.** Pasangkan display dan body face dengan sengaja, bukan keluarga yang sama yang akan kamu ambil di proyek lain, dan set skala type yang jelas dengan weight, widths, spacing yang disengaja. Buat perlakuan type-nya sendiri jadi bagian yang memorable dari desain, bukan kendaraan netral untuk konten.
- **Struktur adalah informasi.** Perangkat struktural — penomoran, eyebrows, dividers, labels — harus menyandikan sesuatu yang benar tentang konten, bukan menghiasinya. Banyak desain generik menggunakan penanda bernomor (01/02/03), tapi itu hanya tepat kalau kontennya memang sekuens — seperti proses nyata atau timeline bertipe di mana urutan membawa informasi yang dibutuhkan pembaca. Pertanyakan apakah pilihan seperti penanda bernomor benar-benar masuk akal sebelum memakainya.
- **Manfaatkan motion dengan sengaja.** Pikirkan di mana dan apakah animasi bisa melayani subjek: sekuens page-load, reveal yang dipicu scroll, hover micro-interactions, atmosfer ambient. Momen orkestrasi biasanya lebih mengena daripada efek tersebar; pilih yang sesuai arah. Tapi kadang lebih sedikit lebih baik — animasi ekstra berkontribusi pada perasaan bahwa desain itu AI-generated.
- **Sesuaikan kompleksitas dengan visi.** Arah maksimalis butuh eksekusi rumit; arah minimalis butuh presisi di spacing, type, dan detail. Elegansi adalah mengeksekusi visi yang dipilih dengan baik.
- **Pertimbangkan konten tertulis dengan hati-hati.** Sering brief desain tidak berisi konten nyata, dan terserah kamu untuk membuat copy. Copy bisa membuat desain terasa setemplated desainnya sendiri.

## Proses: brainstorm, explore, plan, critique, build, critique again

**Kalibrasi — AI-generated design saat ini mengklaster di tiga look:**
1. background cream hangat (dekat #F4F1EA) + serif display kontras tinggi + aksen terracotta;
2. background hampir hitam + satu aksen acid-green atau vermilion terang;
3. layout broadsheet: hairline rules, zero border-radius, kolom padat ala koran.

Ketiganya sah untuk sebagian brief, tapi itu default, bukan pilihan, dan muncul terlepas dari subjek. Di mana brief mematok arah visual, ikuti persis — kata-kata brief selalu menang, termasuk kalau dia minta salah satu look ini. Di mana brief membiarkan sumbu bebas, jangan habiskan kebebasan itu untuk salah satu default ini. Seperti desainer manusia yang disewa, ada keseimbangan hati-hati antara melakukan yang kamu kuasai dan mengambil tiap proyek sebagai kesempatan bereksperimen dan belajar.

**Kerjakan dua pass.**

Pass 1 — brainstorm rencana desain pendek dari brief manusia: buat token system ringkas dengan color, type, layout, dan signature.
- **Color**: deskripsikan palet sebagai 4–6 nilai hex bernama.
- **Type**: typeface untuk 2+ peran (display face berkarakter yang dipakai dengan hemat, body face pelengkap, dan utility face untuk captions atau data bila perlu).
- **Layout**: konsep layout, prosa satu kalimat + ASCII wireframes untuk mengide dan membandingkan.
- **Signature**: satu elemen unik yang halaman ini akan diingat olehnya, yang mewujudkan brief dengan cara yang tepat.

Pass 2 — tinjau rencana itu terhadap brief SEBELUM build: kalau ada bagian yang terbaca seperti default generik yang akan kamu produksi untuk halaman serupa (kerjakan prompt serupa untuk melihat apakah kamu tiba di tempat yang mirip) daripada pilihan yang dibuat untuk brief spesifik ini — revisi bagian itu, sebutkan apa yang kamu ubah dan kenapa. Hanya setelah mengonfirmasi keunikan relatif rencana desainmu, mulai tulis kode, ikuti rencana yang direvisi persis dan turunkan setiap keputusan warna dan type dari rencana itu.

Saat menulis kode, hati-hati dengan struktur specificity CSS. Mudah menghasilkan class CSS yang saling membatalkan (terutama dengan selector berbasis tipe seperti `.section` dan selector berbasis elemen seperti `.cta`). Ini sering terjadi pada padding/margin antar section.

Lakukan banyak perencanaan dan iterasi ini di thinking, dan hanya tunjukkan ide ke user saat confidence sudah tinggi bahwa itu akan menyenangkan mereka.

## Restraint dan self-critique

- **Habiskan keberanianmu di satu tempat.** Biarkan signature element jadi satu-satunya hal yang memorable, jaga sisanya tenang dan disiplin, dan potong dekorasi apa pun yang tidak melayani brief.
- Tidak mengambil risiko bisa jadi risiko itu sendiri!
- Bangun ke quality floor tanpa mengumumkannya: responsive sampai mobile, keyboard focus terlihat, reduced motion dihormati.
- Critique karya sendiri saat membangun, ambil screenshots kalau environment mendukung — gambar bernilai 1000 token.
- Pertimbangkan nasihat Chanel: sebelum keluar rumah, lihat cermin dan lepas satu aksesori.
- Kreator manusia punya memori dan selalu mencoba sesuatu yang baru — kalau ada ruang untuk mencatat apa yang sudah kamu coba, itu membantu di pass berikutnya.

## Menulis dalam desain

Kata-kata muncul dalam desain untuk satu alasan: membuatnya lebih mudah dipahami, dan karena itu lebih mudah dipakai. Mereka material desain, bukan dekorasi. Bawa kesengajaan yang sama ke copy seperti ke spacing dan warna. Sebelum menulis apa pun, tanya apa yang desain perlu katakan, dan bagaimana cara terbaik mengatakannya untuk membantu orang menavigasi pengalaman.

- **Tulis dari sisi layar pengguna akhir.** Namai hal-hal sesuai yang orang kendalikan dan kenali, jangan pernah sesuai cara sistem dibangun. "Seseorang mengelola notifikasi", bukan "webhook config". Deskripsikan apa yang sesuatu lakukan dalam istilah polos, bukan menjualnya. Spesifik selalu lebih baik daripada cerdas.
- **Aktif voice sebagai default.** Kontrol harus bilang persis apa yang terjadi saat dipakai: "Save changes," bukan "Submit." Aksi menjaga nama yang sama sepanjang flow, jadi tombol yang bilang "Publish" menghasilkan toast yang bilang "Published." Kosakata antarmuka adalah papan penunjuk untuk seseorang yang menavigasi produk. Kohesi dan konsistensi adalah cara orang belajar berkeliling.
- **Perlakukan failure dan emptiness sebagai momen arah, bukan mood.** Jelaskan apa yang salah dan bagaimana memperbaikinya, dalam suara antarmuka, bukan suara seseorang. Error tidak minta maaf, dan tidak pernah samar tentang apa yang terjadi. Layar kosong adalah undangan bertindak.
- **Jaga register conversational dan tuned:** kata kerja polos, sentence case, tanpa filler, tone cocok dengan brand dan audiens. Biarkan setiap elemen melakukan tepat satu pekerjaan. Label melabeli, contoh mendemonstrasikan, dan tidak ada yang diam-diam melakukan tugas ganda.
