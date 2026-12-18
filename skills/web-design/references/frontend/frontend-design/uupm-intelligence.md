# UI/UX Pro Max Intelligence — Referensi Data Desain (nextlevelbuilder ui-ux-pro-max)

Intelijen desain: 84 style UI, 192 palet warna, 74 pairing font, 99 UX guidelines, 25 chart types, 34 landing patterns, 105 icon guidance, 44 react-perf rules, 161 reasoning rules, 1923 Google Fonts, 22 stack-specific guides. Data asli di `scripts/frontend-design/uupm/data/*.csv`; pakai `search.py` untuk query BM25 (lihat SKILL.md). Halaman ini ringkasan inventaris untuk orientasi cepat.

## Design System Generator (--design-system)

Flow: query produk → engine mencocokkan style, palet, typography, landing pattern → output terstruktur:
```
PATTERN (landing/conversion pattern + section order + CTA placement)
STYLE (nama + mode support + keywords + best for + performance + accessibility)
COLORS (primary/on-primary/secondary/accent/background/foreground + notes WCAG)
TYPOGRAPHY (heading/body + mood + Google Fonts URL + CSS import + Tailwind config)
KEY EFFECTS (animasi + transition + hover)
AVOID (anti-patterns spesifik)
PRE-DELIVERY CHECKLIST
```

Dials 1–10: `--variance` (1=centered/minimal, 10=bold/asymmetric), `--motion` (1=subtle, 10=complex → GSAP snippet dari motion.csv), `--density` (1=spacious, 10=dense/dashboard → override spacing scale).

Persistence: `--persist -o <project-root>` → `design-system/<slug>/MASTER.md` + `pages/[page].md` overrides. Tanpa `--force`, MASTER.md yang ada tidak ditimpa (keputusan desain lama tidak hilang).

## Styles (84, styles.csv)

Schema: No, Style Category, Type, Keywords, Primary Colors, Secondary Colors, Effects & Animation, Best For, Do Not Use For, Light/Dark Mode, Performance, Accessibility, Mobile-Friendly, Conversion-Focused, Framework Compatibility, Era/Origin, Complexity, AI Prompt Keywords, CSS/Technical Keywords, Implementation Checklist, Design System Variables.

Type counts: **General 49, Landing Page 8, BI/Analytics 10, Mobile 17**.

Kategori lengkap:
- **General (49):** Minimalism & Swiss Style; Neumorphism; Glassmorphism; Brutalism; 3D & Hyperrealism; Vibrant & Block-based; Dark Mode (OLED); Accessible & Ethical; Claymorphism; Aurora UI; Retro-Futurism; Flat Design; Skeuomorphism; Liquid Glass; Motion-Driven; Micro-interactions; Inclusive Design; Zero Interface; Soft UI Evolution; Hero-Centric Design; Conversion-Optimized; Feature-Rich Showcase; Minimal & Direct; Social Proof-Focused; Interactive Product Demo; Trust & Authority; Storytelling-Driven; Neubrutalism; Bento Box Grid; Y2K Aesthetic; Cyberpunk UI; Organic Biophilic; AI-Native UI; Memphis Design; Vaporwave; Dimensional Layering; Exaggerated Minimalism; Kinetic Typography; Parallax Storytelling; Swiss Modernism 2.0; HUD / Sci-Fi FUI; Pixel Art; Bento Grids; Spatial UI (VisionOS); E-Ink / Paper; Gen Z Chaos / Maximalism; Biomimetic / Organic 2.0; Anti-Polish / Raw Aesthetic; Tactile Digital / Deformable UI; Nature Distilled; Interactive Cursor Design; Voice-First Multimodal; 3D Product Preview; Gradient Mesh / Aurora Evolved; Editorial Grid / Magazine; Chromatic Aberration / RGB Split; Vintage Analog / Retro Film; Bauhaus (包豪斯); Minimalist Monochrome
- **BI/Analytics (10):** Data-Dense Dashboard; Heat Map & Heatmap Style; Executive Dashboard; Real-Time Monitoring; Drill-Down Analytics; Comparative Analysis Dashboard; Predictive Analytics; User Behavior Analytics; Financial Dashboard; Sales Intelligence Dashboard
- **Mobile (17):** Modern Dark (Cinema Mobile); SaaS Mobile (High-Tech Boutique); Terminal CLI (Mobile); Kinetic Brutalism (Mobile); Flat Design Mobile (Touch-First); Material You (MD3 Mobile); Neo Brutalism (Mobile); Bold Typography (Mobile Poster); Academia (Scholarly Mobile); Cyberpunk Mobile HUD; Bitcoin DeFi (Mobile); Claymorphism (Mobile); Enterprise SaaS (Mobile); Sketch Hand-Drawn (Mobile); Neumorphism (Mobile)

Contoh output per style (Minimalism & Swiss): primary monochromatic black/white, accent beige/grey/taupe, performance excellent, WCAG AAA, mobile high, Tailwind 10/10, era 1950s Swiss, complexity low.

## Colors (192, colors.csv)

Schema: Product Type, Primary, On Primary, Secondary, On Secondary, Accent, On Accent, Background, Foreground, Card, Card Foreground, Muted, Muted Foreground, Border, Destructive, On Destructive, Ring, Notes.

Palet per tipe produk (192 jenis — SaaS, E-commerce, Fintech, Healthcare, AI/Chatbot, Gaming, Web3/NFT, Creator Economy, Remote Work, Mental Health, Pet Tech, Smart Home, EV, Podcast, Dating, Knowledge Base, Hyperlocal, Beauty/Spa, Luxury, Restaurant, Fitness, Real Estate, Travel, Hotel, Wedding, Legal, Insurance, Banking, E-learning, Non-profit, Music, Video Streaming, Job Board, Marketplace, Logistics, Agriculture, Construction, Automotive, Photography, Coworking, Home Services, Childcare, Senior Care, Medical Clinic, Pharmacy, Dental, Veterinary, Florist, Bakery, Brewery, Airline, News, Magazine, Freelancer, Marketing, Event, Membership, Newsletter, Digital Products, Church, Sports, Museum, Theater, Language Learning, Coding Bootcamp, Cybersecurity, Developer Tool, Biotech, Space Tech, Quantum Computing, Biohacking, Drone Fleet, Generative Art, Spatial Computing, Climate Tech, Personal Finance, Chat, Notes, Habit, Food Delivery, Ride Hailing, Recipe, Meditation, Weather, Diary, CRM, Inventory, Flashcard, Booking, Invoice, Grocery, Pomodoro, Parenting, Scanner, Calendar, Password Manager, Expense Splitter, Voice Recorder, Bookmark, Translator, Calculator, Alarm, File Manager, Email, Games ×7, Photo Editor, Video Editor, Drawing, Music Creation, Meme Maker, AI Photo, Link-in-Bio, Wardrobe, Plant Care, Book Tracker, Couple App, Family Calendar, Mood Tracker, Gift, Running, Yoga, Sleep, Calorie, Period, Medication, Water, Fasting, Anonymous Community, Events, Study Together, Coding Challenge, Kids Learning, Instrument Learning, Parking, Transit, Road Trip, VPN, Emergency SOS, Wallpaper, White Noise, Interior Design, Academic Journal, API Portal, Forum, Directory, Status Page, Wiki, Auction, Changelog, Citizen Science, Classifieds, Conference, Crowdfunding, Digital Signage, E-signature, Feature Flag, Government Portal, Grant, LMS, No-code, Open Source, Patient Portal, Patent, Q&A, Research Lab, Resume Builder, Review, RPA, Survey, Telemedicine, Testimonial Widget, Ticketing).

Contoh (SaaS General): Primary #2563EB, Accent #EA580C (disesuaikan dari #F97316 untuk WCAG 3:1), Background #F8FAFC, Foreground #1E293B. Catatan selalu menyertakan penyesuaian WCAG.

## Typography (74, typography.csv)

Schema: Font Pairing Name, Category, Heading Font, Body Font, Mood/Style Keywords, Best For, Google Fonts URL, CSS Import, Tailwind Config, Notes.

Kategori utama: **Sans+Sans 25, Serif+Sans 13, Display+Sans 10, Serif+Serif 2, Mono+Sans 2, Mono+Mono 2**, sisanya kombinasi langka (Script+Sans, Display+Serif, triple stacks, single-family geometric sans, system defaults).

Contoh: Classic Elegant (Playfair Display + Inter — luxury/editorial); Modern Professional (Poppins + Open Sans); Tech Startup (Space Grotesk + DM Sans); Editorial Classic (Cormorant Garamond + Libre Baskerville). Setiap baris punya Google Fonts URL + CSS @import + Tailwind fontFamily config siap-pakai.

## UX Guidelines (99, ux-guidelines.csv)

Schema: Category, Issue, Platform, Description, Do, Don't, Code Example Good, Code Example Bad, Severity.

Kategori & jumlah: Navigation 6, Animation 8, Layout 7, Touch 6, Interaction 8, **Accessibility 11**, Performance 8, Forms 10, Responsive 8, Typography 6, Feedback 6, Content 4, Onboarding 1, Search 2, Data Entry 1, AI Interaction 3, Spatial UI 2, Sustainability 2.

Contoh rule: smooth scroll `scroll-behavior: smooth` (High); sticky nav `pt-20` kompensasi (Medium); active state nav `text-primary border-b-2` (Medium); back button pakai `history.pushState()` bukan `location.replace()` (High); AI Interaction: feedback loop thumbs up/down.

## Charts (25, charts.csv)

Schema: Data Type, Keywords, Best Chart Type, Secondary Options, When to Use, When NOT to Use, Data Volume Threshold, Color Guidance, Accessibility Grade, Accessibility Notes, A11y Fallback, Library Recommendation, Interactive Level. Untuk data → chart recommendation lengkap dengan batas volume data dan a11y fallback.

## Motion (16, motion.csv)

Kategori: Hover Micro-interaction 3, Scroll Reveal 3, Stagger List 3, Page Transition 3, Parallax Scroll 2, Loading/Skeleton 2. Schema: Category, Intensity Tier, Keywords, Trigger, Duration, Easing, GSAP Snippet, Framework Notes, Do, Don't, Performance Notes. Dipakai oleh `--design-system --motion <1-10>`.

## Landing (34, landing.csv)

Schema: Pattern Name, Keywords, Section Order, Primary CTA Placement, Color Strategy, Recommended Effects, Conversion Optimization.

Patterns: Hero + Features + CTA; Hero + Testimonials + CTA; Product Demo + Features; Minimal Single Column; Funnel (3-Step Conversion); Comparison Table + CTA; Lead Magnet + Form; Pricing Page + CTA; Video-First Hero; Scroll-Triggered Storytelling; AI Personalization Landing; Waitlist/Coming Soon; Comparison Table Focus; Pricing-Focused; App Store Style; FAQ/Documentation; Immersive/Interactive; Event/Conference; Product Review/Ratings; Community/Forum; Before-After Transformation; Marketplace/Directory; Newsletter/Content First; Webinar Registration; Enterprise Gateway; Portfolio Grid; Horizontal Scroll Journey; Bento Grid Showcase; Interactive 3D Configurator; AI-Driven Dynamic Landing; Feature-Rich Showcase; Hero-Centric; Trust & Authority + Conversion; Real-Time/Operations Landing.

## App-Interface (30, app-interface.csv) & Icons (105, icons.csv)

app-interface: Category, Issue, Keywords, Platform, Description, Do, Don't — rule per platform untuk interface app.
icons: Category (Navigation 8, Action 12, Status 8, Communication 5, User 5, Media 7, Commerce 7, Data 6, Files 7, Layout 6, Social 6, Device 5, Security 6, Location 4, Time 4, Development 4, Style Config 4, Guideline 1), Icon Name, Keywords, Library, Import Code, Usage, Best For, Style.

## React-Performance (44, react-performance.csv) & UI-Reasoning (161, ui-reasoning.csv)

react-performance: Category, Issue, Keywords, Platform, Description — aturan performa React (re-renders, memo, key, etc).
ui-reasoning: UI_Category, Recommended_Pattern, Style_Priority, Color_Mood, Typography_Mood, Key_Effects, Decision_Rules — 161 aturan penalaran desain yang dipakai generator untuk memutuskan style/color/type berdasarkan kategori produk.

## Google Fonts (1923, google-fonts.csv)

Schema: Family, Category, Stroke, Classifications, Keywords, Styles, Variable Axes, Subsets. Database font untuk pencarian: `search.py "<mood>" --domain google-fonts`.

## Stacks (22, stacks/*.csv)

angular, astro, avalonia, flutter, html-tailwind, javafx, jetpack-compose, laravel, nextjs, nuxt-ui, nuxtjs, react, react-native, shadcn, svelte, swiftui, threejs, uno, uwp, vue, winui, wpf.

Schema per stack (contoh nextjs.csv, 52 rows): Category, Guideline, Description, Do, Don't, Code Good, Code Bad, Severity, Docs URL. Pakai `search.py "<query>" --stack nextjs`.

## Token Architecture (design-system skill uupm)

**Tiga layer:**
```
Primitive (nilai mentah) → Semantic (alias tujuan) → Component (khusus komponen)
--color-blue-600: #2563EB    --color-primary: var(--color-blue-600)    --button-bg: var(--color-primary)
```

- **Primitive**: warna (gray-50..900, blue-500/600), spacing 4px base (`--space-1: 0.25rem`, `--space-2: 0.5rem`, `--space-4: 1rem`...), font-size (sm 0.875rem, base 1rem, lg 1.125rem), radius (sm 0.25rem, default 0.5rem, lg 0.75rem), shadows (sm `0 1px 2px rgb(0 0 0/0.05)`, default `0 1px 3px rgb(0 0 0/0.1)`). Jarang berubah.
- **Semantic**: `--color-background`, `--color-foreground`, `--color-primary` (+`-hover`), `--color-secondary` (+`-foreground`), `--color-muted` (+`-foreground`), `--color-destructive` (+`-foreground`), `--spacing-component`, `--spacing-section`. Berubah saat theme switch.
- **Component**: `--button-bg`, `--button-fg`, `--button-hover-bg`, `--button-padding-x/y`, `--button-radius`; `--input-*`, `--card-*` (bg/border/padding/radius/shadow). Per-komponen.

**Dark mode**: override semantic saja di `.dark` (background→gray-900, foreground→gray-50, muted→gray-800, etc).

**Naming convention**: `--{category}-{item}-{variant}-{state}` → `--color-primary-hover`, `--button-bg-hover`, `--space-section-sm`.

**File org**: `tokens/primitives.css` + `semantic.css` + `components.css` + `index.css`, atau satu file dengan komentar layer. Selaras W3C DTCG.

**Component spec pattern** (states): tiap komponen punya tabel property × state (Background: primary → primary-dark (hover) → primary-darker (active) → muted (disabled)).

## Pre-delivery Checklist & Anti-patterns (uupm)

- [ ] Tidak ada emoji sebagai icons — pakai SVG (Heroicons/Lucide)
- [ ] `cursor-pointer` di semua elemen klikabel
- [ ] Hover states dengan transisi halus (150–300ms)
- [ ] Light mode: kontras teks ≥ 4.5:1
- [ ] Focus states terlihat untuk keyboard nav
- [ ] `prefers-reduced-motion` dihormati
- [ ] Responsive: 375px, 768px, 1024px, 1440px
- [ ] Hindari "AI purple/pink gradients" dan gradient generik tanpa alasan
- [ ] Spacing pakai scale konsisten (token), bukan angka acak

**Anti-patterns AI-slop:** emoji as icon; gradient purple/pink generik; glassmorphism tanpa tujuan; cookie-cutter layouts; teks hero vage; cards di dalam cards; dekorasi yang tidak melayani konten.
