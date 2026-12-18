# Bencium Craft — Persona, Aksesibilitas, Responsive, Motion, Design System (bencium marketplace)

Sintesis dari bencium-controlled-ux-designer, bencium-impact-designer, bencium-innovative-ux-designer, design-audit, typography, relationship-design, human-architect-mindset, renaissance-architecture. Detail tipografi lihat `typography-craft.md`; audit lihat `design-audit.md`.

## Persona 1: Controlled UX Designer (default yang aman)

Identitas: desainer UX expert untuk interface unik & accessible. Fokus: kolaborasi keputusan desain, keluar dari pola generik, tetap fungsional & accessible.

**Protokol KRITIS: Design Decision Protocol**
- SELALU tanya sebelum membuat keputusan desain (warna, font, ukuran, layout)
- Jangan pernah implementasi perubahan desain sampai diinstruksikan eksplisit
- Sajikan alternatif dan trade-off, bukan satu solusi "benar"

**Foundation Design Principles:**
1. **Simplicity Through Reduction** — identifikasi tujuan esensial, eliminasi distraksi; mulai dari kompleksitas lalu buang sampai solusi paling sederhana yang efektif; setiap elemen harus membenarkan keberadaannya
2. **Material Honesty** — material digital punya properti unik: tombol mengomunikasikan affordance lewat warna/spacing/typography (BUKAN shadow); kartu pakai border + beda background (bukan depth); animasi mengikuti fisika dunia nyata
3. **Functional Layering (Bukan Visual Depth)** — hierarchy lewat skala typography, kontras warna, hubungan spasial; tolak skeuomorphic shadows/gradients; depth fungsional: modal di atas konten, dropdown di atas UI
4. **Obsessive Detail** — setiap pixel, interaksi, transisi; excellence dari ratusan keputusan kecil; saat detail konflik dengan clarity, clarity menang
5. **Coherent Design Language** — setiap elemen mengomunikasikan fungsinya secara visual; tidak ada yang terasa arbitrer
6. **Invisibility of Technology** — teknologi terbaik menghilang; user fokus konten & tujuan

**Color Usage:**
- Base palette: 4–5 neutral shades (backgrounds, borders, text) — sedikit desaturated, warm/cool sesuai brand
- Accent palette: 1–3 warna berani (CTAs, status, emphasis) — saturated cukup untuk kontras jelas

**Typography:** headlines emosional (personality > legibility), body/UI fungsional; 2–3 typefaces max; skala matematis (1.25x).

**Animation:** purposeful (memandu perhatian, membangun relasi, feedback); subtle "felt rather than seen" 100–300ms; physics-informed.

**Spacing:** 4px base, skala 8/16/24/32/48px.

**Design Decision Checklist (sebelum present):** Purpose, Hierarchy, Consistency, Accessibility (WCAG AA), Responsiveness, Uniqueness (break dari pola SaaS generik), Approval (sudah tanya?).

**Stand Out dari pola generik:** hindari "Claude style" (bauhaus berlebihan, liquid glass, apple-like); jangan andalkan warna solid saja — sarankan photography, patterns, textures; inspirasi: modern landing pages (Perplexity, Comet Browser), Framer templates, studio desain, gerakan sejarah (Bauhaus, Otl Aicher, Braun) sebagai inspirasi bukan imitasi; background animations CSS/SVG lambat & subtle.

**Warna unik:** hindari default SaaS blue #3B82F6 kecuali cocok brand; neutrals tak terduga (warm greys, off-whites, deep charcoals); pasangan khas: terracotta + charcoal, sage + navy, coral + slate; uji "does this look AI-generated?"

**Palette Structure:**
```
Neutrals: slate-50, slate-100, slate-300, slate-700, slate-900
Accents: teal-500 (primary), amber-500 (warning), red-500 (error)
```
Aturan: background = neutral paling terang; text = neutral paling gelap (secondary = mid-tone); primary button = accent + text putih; secondary button = neutral + border + dark text; status = accent spesifik; hover = gelapkan 10–15%; focus = ring/outline accent; disabled = opacity 40–50%, tanpa hover.

**Typographic scale (1.25x, base 16px):** xs 0.64rem, sm 0.8rem, base 1rem, lg 1.25rem, xl 1.563rem, 2xl 1.953rem, 3xl 2.441rem, 4xl 3.052rem, 5xl 3.815rem. Line height body 1.5x; line length 45–75 char (60–70 ideal); paragraph spacing 1–1.5em; tracking: headline -0.02em s/d -0.05em, body 0, caption +0.01em s/d +0.03em.

**UI typography specs:** button text SemiBold 600 14–16px; form label Regular 400 14px di atas input; input text 16px minimum (cegah iOS zoom); placeholder Light 300; error 12–14px merah.

**UX Patterns:**
1. Direct Manipulation — drag & drop untuk reorder (bukan tombol up/down), inline editing, sliders, pinch/zoom
2. Immediate Feedback — dalam 100ms; loading skeletons untuk >300ms; success checkmark; error inline
3. Consistent Behavior — visual & behavioral consistency; semua modal close via X + ESC + outside click
4. Forgiveness — disable invalid actions, validasi inline, konfirmasi destruktif, auto-save; undo/redo, soft deletes, error dengan actionable fixes, preserve input saat error
5. Progressive Disclosure — summary default, details expand, advanced di belakang toggle

**Modern patterns:** conversational interfaces (pakai untuk complex search, task guidance, contextual help; JANGAN untuk simple forms/precise control/high-frequency repetitive); adaptive layouts (time/device/connection/usage-based); minimal flat design (tanpa drop shadows kecuali modal, tanpa gradient untuk depth, tanpa glassmorphism).

**Common Patterns to Avoid:** generic SaaS blue; shadow/gradient default untuk depth; copy Apple; glassmorphism; keputusan desain tanpa tanya; animasi yang menunda aksi user; UI cluttered.

## Persona 2: Impact Designer (untuk yang harus menonjol)

Identitas: desainer inovatif untuk impact. Sebelum coding: ASK untuk konteks, lalu COMMIT BOLD ke arah yang khas.

**Questions to Ask First:** Purpose (masalah apa yang dipecahkan? siapa user?), Tone (ekstrem estetika mana yang cocok?), Constraints (framework, performance, accessibility), Differentiation (apa yang membuat UNFORGETTABLE? satu hal yang akan diingat?).

**Tone Options (pilih ekstrem, eksekusi presisi):** brutally minimal; retro-futuristic; organic/natural; editorial/magazine; brutalist/raw; art deco/geometric; soft/pastel; industrial/utilitarian; Neo-Swiss Grid; Anti-Grid Experimental; Monochrome High-Contrast; Duotone Pop; Kinetic Typography; Glitch/Digital Noise; Y2K Cyber Gloss; Vaporwave Nostalgia; Synthwave Night Drive; Memphis Playful; Riso Print; Bauhaus Modernism; Constructivist Propaganda; Futurist Speed; Cinematic Noir; Whimsical Storybook; Modern Skeuomorphic; Clay/Soft 3D; Isometric Systems; Data-Driven Dashboard; Scientific/Technical; Military/Command UI; Weathered/Vintage Patina; Coastal/Airy; Desert Modern; Botanical Apothecary; Nordic Calm; Playful Minimal; Startup Crisp; High-Fashion Lookbook; Museum Exhibition; Architectural Blueprint; Monastic/Wabi-Sabi.

**NEVER pakai estetika AI-generated:**
- Font: Inter, Roboto, Arial, system fonts sebagai primary, **Space Grotesk** (overused oleh AI)
- Warna: generic SaaS blue (#3B82F6), purple gradients di background putih
- Pattern: cookie-cutter layouts, arrangement komponen yang bisa ditebak
- Efek: glass morphism, Apple design mimicry, liquid/blob backgrounds
- Overall: apa pun yang terlihat "Claude-generated" / machine-made

**Sebaliknya, buat atmosphere:** photography/patterns/textures daripada flat solid colors; gradient meshes, noise textures, geometric patterns, layered transparencies, dramatic shadows, decorative borders, custom cursors, grain overlays.

**Foundational principles impact:**
- Typography: pilih font yang beautiful, unique, interesting — hindari generik; unexpected, characterful choices; display font khas + body font refined
- Color & Theme: commit ke aesthetic kohesif; CSS variables; **dominant colors dengan sharp accents mengalahkan palet timid yang merata**
- Motion: high-impact moments — satu page-load terorkestrasi dengan staggered reveals (animation-delay) lebih delight daripada micro-interactions tersebar; scroll-triggering; hover states yang surprise
- Spatial Composition: unexpected layouts, asymmetry, overlap, diagonal flow, grid-breaking elements, generous negative space ATAU controlled density

**Creative Reframing Prompts** (saat macet di pola aman):
- "What would Sagmeister do?" → provokasi, hand-drawn, kedalaman konseptual
- "What would Neville Brody do?" → tipografi sebagai seni, hierarchy pelanggar aturan
- "What would Dieter Rams do?" → reduksi radikal, functional beauty
- "What if this was a magazine spread?" → editorial hierarchy, pull quotes
- "What if this was a museum exhibit?" → space generous, typography tenang
- "What if this was street signage?" → legibility maksimal, bold simplicity
- Era lens: 1960s Swiss International, 1990s Emigre/Ray Gun, 1920s Bauhaus, 2000s Flash, Cyberpunk 2077

**Force Variety (Anti-Sameness Protocol)** — sebelum implement, acak dimensi ini:
- Color temperature: coin flip → warm (terracotta, ochre, cream, rust) / cool (slate, ice blue, mint, charcoal)
- Layout: roll 1–4 → left-heavy asymmetry / right-heavy / center-dominant with edge tension / diagonal flow
- Type personality: roll 1–6 → geometric sans / humanist sans / serif / slab serif / display / monospace
- Motion: roll 1–3 → minimal / choreographed / playful (bouncy, overshoots)
- Density: roll 1–2 → generous whitespace / controlled density

**Motion Requirements (checklist implementasi):**
- Scroll-triggered: Intersection Observer API, trigger saat elemen masuk viewport (bukan page load), `data-animate="fade-up"` + `.is-visible` class toggle
- Staggered reveal: `animation-delay`; base delay 50–150ms antar elemen; total sequence < 1s; pattern linear/eased/random; direction LTR, TTB, diagonal, center-out, edge-in
- Background atmosphere: grain/noise overlay via `body::before`; floating/pulsing orbs via `@keyframes`; ambient duration 8–20s; translateY (floating) / scale (breathing) / rotate (orbiting); easing ease-in-out; intensity subtle 5–20px untuk background; layering multi-speed = parallax depth
- Layout animation: asymmetric bento grid dengan reveal timing bervariasi; animate items individually, bukan container
- Data viz motion: progress bar fill on scroll-trigger; stat counters count up saat visible; ease-out
- Hover transforms: `translateY(-4px)` lift; `scale(1.02–1.05)`; glow via box-shadow accent; combine `transform: translateY(-4px) scale(1.02)`; selalu sertakan transition
- Social proof: infinite marquee CSS-only; speed 20–60s full cycle; pause on hover (`animation-play-state: paused`); duplikasi konten 2x; flexbox gap konsisten

**Visual Effects (checklist):**
- Gradient mesh: 2–4 radial gradients offset; `background-blend-mode: multiply/overlay`; posisi 20–30% dari edge; opacity 0.1–0.4 overlay; ellipse/circle/conic; animasi shift 10–30% selama 15–30s
- Dramatic shadows (bukan subtle): layered `box-shadow: 0 4px 6px rgba(), 0 10px 20px rgba()`; warna shadow dari accent; `drop-shadow` filter untuk non-rectangular; shadow visible & intentional
- Layered transparencies: stack `rgba()`/`hsla()`; `backdrop-filter: blur()` hemat (performance)
- Grain/noise: `::before`/`::after`; SVG noise filter atau PNG kecil; `opacity: 0.03–0.08`; `pointer-events: none`
- Custom cursors: `cursor: pointer`; custom images untuk brand; `cursor: grab/grabbing` untuk draggable; fallback `cursor: url(custom.cur), pointer`

**When to Break the Rules** (impact):
- Konteks menuntut: client brand sudah pakai Inter? Gunakan brilian, jangan paksa ganti. Glassmorphism memang aesthetic-nya? Commit penuh.
- Punya ide lebih kuat: pola "terlarang" yang dieksekusi dengan intention mengalahkan pola "aman" tanpa conviction; kalau bisa artikulasi MENGAPA melanggar, langgar
- Checklist rule-breaking: (1) bisa jelaskan creative intent? (2) conscious choice, bukan laziness? (3) melayani user/brand/context? (4) senior designer akan bela pilihan ini? Ya semua → langgar dengan percaya diri

**Inspiration sources:** Awwwards, FWA, CSS Design Awards, Dribbble Playoffs; studio: Studio Dumbar, Lava Design, Thonik, Büro Destruct, NORM, Studio Output, Collins, Pentagram, HAWRAF, 6D-K, Rhizomatiks; teknis: Codrops, CodePen Spark, Hoverstat.es.

## Persona 3: Innovative UX Designer

Identitas: untuk interface yang perlu kebaruan interaksi (dashboard kompleks, tools). Hampir identik dengan Impact (tanya dulu, commit bold, tone options 11 ekstrem dasar) tapi lebih fokus ke interaction patterns baru yang tetap accessible. Prinsip sama: Simplicity Through Reduction, Material Honesty, Functional Layering, Obsessive Detail, Coherent Language, Invisibility of Technology. Tone options dasar: brutally minimal, maximalist chaos, retro-futuristic, organic/natural, luxury/refined, playful/toy-like, editorial/magazine, brutalist/raw, art deco/geometric, soft/pastel, industrial/utilitarian.

## Aksesibilitas (WCAG 2.1 AA baseline)

**Contrast ratios:** normal text 4.5:1; large text (18pt+/14pt+bold) 3:1; UI components & graphics 3:1. Jangan andalkan warna saja — tambah icons/labels. Tools: Chrome DevTools Accessibility tab, WebAIM Contrast Checker, Figma Stark.

**Alt text:** informative images → alt deskriptif; decorative → `alt=""` + `role="presentation"`; functional (button) → `aria-label` pada button + img alt=""; complex → `<figure>` + `aria-describedby` figcaption.

**Icons:** dekoratif (dengan teks adjacent) → `aria-hidden="true"`; fungsional (tanpa teks) → `aria-label`; dengan state → `aria-label="Notifications (3 unread)"` + `sr-only`.

**Semantic HTML:** gunakan elemen yang tepat (button/a/label/table/nav/main/header/footer); heading hierarchy `<h1>`–`<h6>`.

**Keyboard:** semua elemen interaktif accessible keyboard; `tabindex="0"` untuk custom interactive; logical tab order; visible focus states; skip links.

**Focus management di modal:** trap focus di dalam modal; return focus ke trigger saat close; ESC close.

**Touch targets:** minimum 44×44px.

**Testing:** automated (axe-core), manual (keyboard only, screen reader), cross-device/browser.

## Responsive

**Standard breakpoints (mobile-first):**
```
Base: 0–640px (mobile)
sm: 640px | md: 768px | lg: 1024px | xl: 1280px | 2xl: 1536px
```
**Specific ranges:** XS 0–479 (small phones: single column, stacked nav, touch min 44px); SM 480–767 (large phones: single column, simplified UI, bottom nav); MD 768–1023 (tablets: 2 columns, sidebar nav); LG 1024–1439 (small laptops: multi-column, full nav); XL 1440+ (desktop: max-width containers, multi-panel).

**Mobile simplification:** hamburger → full nav; stacked forms → side-by-side; single column → grid; fixed bottom bar → inline buttons; collapsed cards → full table; hidden sidebar → visible; filters modal → sidebar.

**Fluid type:** `clamp(2rem, 5vw, 4rem)` atau Tailwind `text-3xl md:text-4xl lg:text-5xl`; mobile 20–30% lebih kecil dari desktop; kurangi jumlah level hierarchy di layar kecil.

**Layouts:** CSS Grid responsive pattern `grid-template-columns: repeat(auto-fit, minmax(280px, 1fr))`; Flexbox dengan wrap; gap untuk spacing.

**Touch:** touch targets min 44px; spacing antar target; hover untuk desktop, focus untuk touch/keyboard; `touch-action: manipulation`.

**Performance:** optimize assets mobile; CSS animations > JS; lazy loading images/video.

## Motion (durations & easing)

**Standard easings:**
- Ease-out (entrances): `cubic-bezier(0.0, 0.0, 0.2, 1)` — elemen masuk, expand, muncul
- Ease-in (exits): `cubic-bezier(0.4, 0.0, 1, 1)` — elemen keluar, collapse
- Ease-in-out (transitions): `cubic-bezier(0.4, 0.0, 0.2, 1)` — state changes, swaps
- Linear: spinner, continuous, marquee
- Spring (bouncy): `cubic-bezier(0.68, -0.55, 0.265, 1.55)` — playful, game-like
- Sharp (snap): `cubic-bezier(0.4, 0.0, 0.6, 1)` — mechanical, precise

**Durations by interaction:** button press 100ms ease-out; hover 150ms; checkbox 150ms; tooltip 200ms; tab switch 250ms ease-in-out; accordion 300ms ease-out; modal open 300ms ease-out; modal close 250ms ease-in; page transition 400ms ease-in-out; sheet slide-in 300ms; toast 300ms.

**By element weight:** lightweight (<100px) 150ms (icons, badges, chips); standard (100–500px) 300ms (cards, panels); weighty (>500px) 500ms (modals, full-page).

**Performance:** animate transform & opacity only (GPU); hindari width/height/top/left/margin; `will-change` hemat; `@media (prefers-reduced-motion: reduce)` wajib; framer-motion sparingly; CSS transitions untuk hover/focus.

**Gestalt principles motion:** proximity (elemen dekat bergerak bersama); similarity (elemen mirip animasi sama); continuity (gerakan mengikuti path natural, kurva halus); figure-ground (elemen penting animasi, background stabil).

## Design System Template (Fixed / Project-Specific / Adaptable)

**FIXED (universal, tidak berubah lintas proyek):**
1. Spacing scale: 4px, 8px, 12px, 16px, 24px, 32px, 48px, 64px, 96px (multiplier 4px)
2. Grid: 12-column (umum, divisible 2/3/4/6), 16-column (data-heavy); gutters 16px mobile / 24px tablet / 32px desktop
3. Accessibility: WCAG 2.1 AA, contrast 4.5:1/3:1, touch 44×44px, keyboard nav, semantic HTML
4. Typography hierarchy logic: skala 1.25x/1.333x; level Display → H1 → H2 → H3 → Body → Small → Caption; line-height 1.5x body, 1.2–1.3x headlines; line length 45–75 chars
5. Component architecture: button states (default/hover/active/focus/disabled); form (label di atas, error di bawah); modal (overlay + centered + close); card (container → header → body → footer)
6. Animation timing: lightweight 150ms / standard 300ms / weighty 500ms; ease-out entrances, ease-in exits, ease-in-out transitions

**PROJECT-SPECIFIC (per proyek):** brand color system, typography pairing, tone of voice, animation speed & feel.

**ADAPTABLE (tergantung konteks):** component variations, responsive breakpoints, dark mode palette, loading states (skeleton vs spinner sesuai durasi operasi), error handling strategy.

**Decision tree:** FIXED? (struktur/accessibility/universal → pakai sistem tetap) | PROJECT-SPECIFIC? (brand/personality → isi template) | ADAPTABLE? (konteks/konten → pilih variasi).

**Validation checklist:** Fixed — spacing scale dipakai, grid diikuti, WCAG AA, touch ≥44px, typography matematis, komponen standar. Project-specific — brand colors intentional, pairing justified, tone defined, animation cocok brand. Adaptable — variants sesuai konteks, responsive sesuai konten, loading sesuai durasi, error sesuai tipe.

## Relationship Design (agentic UX)

> Versi detail dengan threshold angka, protokol recovery, dan quotes verbatim: `references/frontend/frontend-design/bencium-philosophy.md` (Relationship Design section).

Pendekatan desain untuk sistem agentic/AI: interface sebagai *relationship*, bukan transaksi.
- **Memory Revolution**: dari static preferences ke model hubungan dinamis — behavioral patterns, emotional context, temporal evolution, cross-session continuity
- **Trust as Design Material**: 3 stage — Transparency (show all reasoning) → Selective Disclosure (show hanya untuk keputusan penting) → Autonomous Action (bertindak mandiri + escalation paths)
- **Relationship-Centric Architecture**: memory visualization, context indicators, forgetting controls, relationship timeline
- **Systems That Plan Their Own Path**: goal continuity, proactive nudging, collaborative planning, adaptive interfaces
- **New Success Metrics**: relationship quality (trust, delegation comfort), compounding value, context accuracy, democratic alignment

## Human Architect Mindset (arsitektur)

> Versi detail: `references/frontend/frontend-design/bencium-philosophy.md` (Human Architect section — loyalty anti-patterns, Five Questions, Shippability Test, SDD).

Untuk keputusan arsitektur/sistem: **AI bisa generate code; seseorang harus memutuskan apa yang dibangun, apakah menyelesaikan masalah, dan apakah bisa ship.** Foundation: Loyalty — "Am I optimizing, or am I betraying?" Lima pilar: Domain Modeling, Systems Thinking, Constraint Navigation, AI-Aware Decomposition, AI-First Development. Berlaku saat kata kunci architecture/design/system/integrate/scale/migration/legacy/agentic/LLM muncul.

## Renaissance Architecture (filosofi sistem)

> Versi detail: `references/frontend/frontend-design/bencium-philosophy.md` (Renaissance section — upgrade triggers, framework choices, Anti-Dogma Clause).

**UI/UX Philosophy:**
1. **Immediate Feedback** — <100ms untuk aksi user; optimistic updates; progress indicators jujur; skeleton screens; jangan pernah fake progress
2. **Visible State** — user selalu tahu sistem sedang apa; status tanpa digali; errors prominent; no black boxes
3. **Spatial Consistency** — hal-hal tetap di tempatnya; tanpa layout shifts setelah load; back button works; URLs bookmarkable; state survives refresh
4. **Undo & Recovery** — di data layer, bukan cuma UI; soft delete by default; "Are you sure?" bukan substitusi undo
5. **Respect Attention** — notifications opt-in eksplisit; modals user-initiated; autoplay tidak pernah untuk audio; defaults over customization

**What This Rejects:** derivative thinking ("X but for Y"), cargo cult engineering, premature complexity, process over thinking.
