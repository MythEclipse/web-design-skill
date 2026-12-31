---
name: design-process
description: "Six pre-code decisions, surface modes, type/color craft, AI-slop tells, and copy rules."
---

# Design Process: Making Decisions Instead of Averaging

A page reads as generic when nobody made its decisions; the model fills each gap with the most-seen default. Make the decisions *before* writing code, and every downstream choice becomes specific and coherent.

Empirical patterns from 106 real-world sites live in `references/patterns.md`, and individual studies live in `references/examples/`. **Treat every study as a code and craft reference to learn mechanisms from** — never as a template to clone verbatim.

---

## 1. The Six Pre-Code Decisions

Write these down in the brief, `DESIGN.md`, or a top-of-file comment before coding:

| Decision | Decided | Left open (slop) |
|---|---|---|
| **Business + first action** | "Visitors book a table; the first screen has the booking link and tonight's menu." | "A modern landing page for a restaurant" |
| **Typefaces by role** | "Bricolage Grotesque (display), Besley (prices, quotes), Asta Sans (body)" | Inter, one weight, everything 16px |
| **Colors with jobs (3–5)** | "Lime `#d7f36b` ground, ink `#131510` text, green `#12801f` action, red `#e2382a` stickers only" | "A nice palette", purple-blue gradient |
| **Motion choreography** | "GSAP masked SplitText hero arrival → pinned horizontal ScrollTrigger gallery → Flip filter morphs" | Fade-up on every block, or flat static with zero motion |
| **Section order + counts** | "Opening, menu (6 burgers, 6 sides), griddle, pickles, room, nights, FAQ, visit" | Hero, features, testimonials, pricing, FAQ |
| **Facts to ask for** | "Six prices, hours, address, sourcing, staff, booking policy, allergen notes" | Invented numbers and reviews |

---

## 2. Choose the Surface Mode

Match ambition and layout to what the user is actually doing on the page:

| Mode | Examples | First viewport & craft posture |
|---|---|---|
| **Persuade** | Landing pages, marketing, launches | Expressive, opinionated, bold POV. One unmistakable thesis and primary action. |
| **Experience** | Portfolios, showcases, interactive stories | High craft ambition, memorable signature interaction, editorial pacing. |
| **Operate** | Dashboards, admin consoles, tools | Open **straight into usable content** — no 100vh marketing hero. Dense, sharp, scannable, built with architectural hierarchy and live stateful craft (`Flip`/count-ups). |
| **Read** | Docs, articles, specs | Strong reading rhythm, 60–75ch measure, clear typographic contrast, and crisp navigation/progress chrome. |

---

## 2b. Minimum Complexity & Craft Bar (Strictly No Simple/Monotonous Builds)

Avoiding generic AI slop does **not** mean shipping a bare, empty, minimal page. Every build must clear these five complexity floors:

1. **Zero consecutive identical layouts:** adjacent sections must vary column splits, density, and visual form (e.g., full-bleed interactive hero → `1px` architectural rail split → pinned GSAP scroll chapter → hairline data/editorial band → asymmetric footer).
2. **Visual depth & polarity shifts:** never ship one flat blank ground top-to-bottom. Alternate light ↔ dark or tonal chapters, layer architectural `1px` rails, subtle surface grain/ambient canvas depth, and high-craft visual framing.
3. **Real embedded interactive artifacts:** include genuinely interactive components wired to real state (clickable live workspace tabs, GSAP `Flip` filter/sort morphs, scrubbed `ScrollTrigger` stages, interactive visualizers/calculators, diegetic controls) — never dead static boxes.
4. **Dramatic multi-voice typography:** engineer `3.5x–6x` display-to-micro scale contrast, two-tone luminance split headlines, and 2–3 complementary font voices (display + body + tabular mono metadata).
5. **Zero lazy simplification:** never truncate sections, drop GSAP animations to save lines of code, or substitute 3 generic icon cards for a rich custom composition.

---

## 3. Two-Pass Direction Calibration

- **Pass 1 — Draft the plan:**
  1. **Color:** 4–6 named hex/OKLCH values with explicit jobs (ground, surface, ink, muted, action, optional accent-used-once).
  2. **Type:** 2+ roles (characterful display face used sparingly + readable body face + optional mono/serif accent).
  3. **Layout:** 1-sentence spatial concept + quick ASCII wireframe.
  4. **Signature:** 1 memorable element rooted in the subject's world.
- **Pass 2 — Check against AI visual clusters before coding:**
  1. Warm cream (`~#F4F1EA`) + high-contrast serif display + terracotta accent.
  2. Near-black ground + single acid-green or vermilion accent.
  3. Hairline broadsheet: zero radius, tight newspaper columns, thin rules everywhere.
  - All three are valid *when the brief asks for them*. When the brief leaves the direction open, revise any default choice that could be pasted into an unrelated product unchanged.

---

## 4. Core Craft Rules: Type, Color, Layout & Material Honesty

### Typography (reconciled tracking & scale)
- **Display & large headings (`≥ 36px`):** `clamp(2.75rem, 6vw, 8rem)` where expressive; tight line-height (`0.9–1.1`); slight negative tracking (`-0.02em` to `-0.05em`).
- **Body prose (`16–20px`):** weight `≥ 400` below `18px`, line-height `1.5–1.6` (unitless), **neutral tracking (`0`)**, measure `60–75ch`.
- **Micro-labels (`11–13px`):** uppercase with `+0.08em` to `+0.14em` tracking **only** when carrying real metadata (step, date, course code). Never put an eyebrow above every heading.
- **Font discipline:** 1–2 families for most UIs (3 max with a deliberate accent face). Never default to Inter without a reason. Use `text-wrap: balance` on headings, `text-wrap: pretty` on body, `font-variant-numeric: tabular-nums` on changing numbers.

### Color & Material Honesty
- **Intentional grounds with layered depth.** Avoiding generic purple SaaS gradients does *not* mean shipping an empty sterile white/black page — use tonal surface steps, architectural `1px` rails, ground-polarity shifts, and custom visual artifacts.
- **Contrast floor:** body text `≥ 4.5:1`, large text (`≥ 24px` or `≥ 18.66px` bold) and UI components `≥ 3:1`. Check every pair including buttons and text over photos.
- **Material honesty:** communicate hierarchy and affordance with scale, weight, spacing, border, and surface contrast — not soft drop shadows on every box.
- **Shape language:** pick corners intentionally by role (e.g., square rules + pill buttons, or one shared small radius scale). Avoid identical radius + soft shadow on every card.

### Layout Beyond Template Grids
Replace "hero + 3 icon cards" with a form shaped like the business: menu board (alternating rows), price/spec table, hairline grid, stacked sheets, sticky photo column beside a list, or a ruled timeline. For dashboards and data consoles, load `references/anti-template-layouts.md`.

---

## 5. Copy & Microcopy Craft

- **Headline = a fact** with a number, a place, or a house rule. If a competitor could ship the headline unchanged, rewrite it.
- **Cut adjectives in threes** ("fast, simple, powerful") — replace each with the concrete fact behind it or remove it.
- **Active, specific CTAs:** "Book a booth", "Save API key", "Publish" (with matching toast "Published") — never "Submit", "Learn more", or "Continue".
- **Name things for users, not internals:** "Manage notifications", not "Webhook config".
- **Constructive errors & empty states:** state what happened plainly and offer the next action. Never apologize vaguely or leave a dead end.
- **Zero invented facts:** never fabricate prices, hours, addresses, reviews, stats, or logos. Leave a visible `TODO` and ask the owner.

---

## 6. 36 AI Web Slop Anti-Patterns (Spot & Replace)

### A. Layout & Grid Anti-Patterns (10)
| AI Anti-Pattern | Replace With |
|---|---|
| 3-column equal icon-card grid (`grid-cols-3` of identical rounded boxes) | Menu board, ruled table, alternating split rows, timeline, or list shaped like the domain |
| Fake bento grids (arbitrary `col-span-2` boxes padded with fluff or oversized icons) | Spans earned strictly by distinct data density, or a clean asymmetric split |
| Card-inside-card nesting (Matryoshka rounded borders + uniform padding) | One ground + `2px` section rule + `1px` hairline dividers or `gap-px` grids |
| 4–8 equal KPI tile strip at uniform `24–28px` size | One poster-scale primary number + one secondary figure (see `references/anti-template-layouts.md`) |
| Centered hero + sparkle pill badge (`✨ Introducing…`) + dual buttons + faux browser mockup | Open with what is most yours (real product, work, or thesis) + one clear action |
| Conveyor-belt section order (Hero → Logos → 3-Card Features → Bento → 3 Pricing → 3 Testimonials → FAQ → Gradient CTA → 4-Col Footer) | Order sections strictly by the questions the visitor asks first |
| Cookie-cutter 3-tier pricing cards with glowing/scaled middle "Most Popular" card | Clear comparison table or plain ruled columns sized to the real offer |
| Fake monochrome logo marquee ("Acme / Nexus / Vertex / Quantum") | Real verifiable customers/partners only — otherwise delete the strip |
| Forced equal-height grid boxes leaving awkward whitespace or clipped text | Natural content flow, ruled rows, or aligned baselines instead of empty padded boxes |
| Oversimplified, low-effort monotonous layout (sparse single-column or repeated 2/3-col blocks with zero visual layering, zero interactive depth, and zero choreography) | Enforce the **Minimum Complexity & Craft Bar (§2b)**: varied section cadence, polarity shifts, `3.5x–6x` type scale, embedded interactive artifacts, and multi-scene GSAP choreography |

### B. Visual, Surface & Color Anti-Patterns (7)
| AI Anti-Pattern | Replace With |
|---|---|
| Purple-to-blue / cyan-to-magenta gradients & glowing radial blobs | Flat ground drawn from the subject's trade, with one purposeful accent |
| Second-wave "tasteful AI" clusters (cream + high-contrast serif + terracotta; near-black + acid-green; zero-radius hairline broadsheet) used as a reflex | Intentional choices grounded in the brief — valid only when earned |
| Glassmorphism slop (`backdrop-blur` on every panel regardless of contrast) | Solid, high-contrast surfaces; reserve blur strictly for rare floating overlays |
| Identical `rounded-2xl shadow-lg border` on every container | Intentional shape language varied by role (e.g., square rules + pill actions) |
| Animated glowing / rotating conic-gradient borders on static cards | Static `1px` hairline border using the palette's border token |
| Pure `#000000` flat void dark mode with glowing cards/borders, or naive light-mode inversion | Layered near-black (e.g., `#08090a` / `oklch(0.11 0.015 250)`) for UI-heavy dark apps; reserve pure `#000000` strictly for studio-lit photography, full-bleed video, or stark editorial contrast |
| Semantic status colors used as decoration, or "no data" painted green | Status colors reserved strictly for facts; unmeasured/empty = hatched or outline |

### C. Typography & Hierarchy Anti-Patterns (6)
| AI Anti-Pattern | Replace With |
|---|---|
| Inter / Space Grotesk / Plus Jakarta Sans autopilot at flat scale & weight | Characterful display face + complementary body face with deliberate weight contrast |
| Gradient-clipped hero buzzword (`bg-clip-text text-transparent`) | Solid high-contrast ink and a more specific sentence |
| Small all-caps eyebrow label / pill stamped above every section heading | Keep micro-labels only where they carry real metadata (date, step, category) |
| Decorative `01 / 02 / 03` numbering on unordered items | Numbers only for genuine sequences; plain alignment or rules otherwise |
| Microscopic low-contrast text (`10–11px` muted gray failing `4.5:1`) | `11px` hard floor for metadata, `13px+` above the fold, passing WCAG AA |
| Unconstrained full-width prose lines (`120ch+`) | Constrain reading columns to `60–75ch` |

### D. Iconography, Media & Illustration Anti-Patterns (4)
| AI Anti-Pattern | Replace With |
|---|---|
| Emoji as UI icons or bullet points (`🚀 ⚡ 🔒 ✨`) | Plain bullets, numbers (for sequences), or one consistent SVG icon set |
| Icon-in-a-tinted-squircle (`40×40` `bg-indigo-500/10 rounded-xl`) on every card | Remove filler icons; let crisp typography and real content carry the row |
| Hardcoded decorative SVG sparklines, fake charts, or floating geometric blobs | Real data visualizations or clean negative space |
| Stock photos of people at laptops & fake overlapping avatar stacks ("Join 10,000+ teams") | Real product screenshots, real photography, or verified social proof only |

### E. Motion & Interaction Anti-Patterns (5)
| AI Anti-Pattern | Replace With |
|---|---|
| Fade-up (`opacity: 0; translateY(20px)`) on every single block on scroll | Varied, choreographed **GSAP (`ScrollTrigger`, `SplitText`, `Flip`)** or CSS scroll-driven scenes with real physical weight |
| Hover-lift (`hover:-translate-y-1 shadow-xl`) on static, non-clickable cards | Reserve hover affordances for genuinely interactive links and controls |
| Animating frequent (100+/day) or keyboard-initiated controls | Instant response — no animation (see `references/motion-and-interaction.md`) |
| Gratuitous floating sparkle FAB (`✨ Ask AI`) or faux-terminal typing effect | Real product entry points rooted in the actual workflow |
| Flat, lifeless zero-motion on **Persuade** / **Experience** sites | Purposeful multi-scene **GSAP 3.13+ + Lenis** timelines (pinned stories, `Flip` morphs, `quickTo` physics), always gated on `prefers-reduced-motion` |

### F. Copy & Content Anti-Patterns (4)
| AI Anti-Pattern | Replace With |
|---|---|
| Swap-any-company buzzword headlines ("Supercharge / Revolutionize / Elevate…") | A concrete fact with a number, a place, or a house rule |
| Rule-of-three hollow adjectives ("Fast, simple, powerful") | Replace each adjective with the verifiable fact behind it, or cut it |
| Invented testimonials, personas ("Sarah Chen at TechCorp"), stats, or logos | Verified proof only; leave a visible `TODO` and ask the owner |
| Vague CTAs ("Learn More", "Get Started", "Submit") & dead-end error/empty copy | Active, specific verbs ("Book a booth", "Save API key") and actionable next steps |

**Slop gate:** If a built page triggers **4+ items** across these categories, stop and redesign the structure before shipping.

---

## 7. Anatomy of Complex Human-Crafted Sites (What Replaces Slop)

Distilled from inspecting five complex human-built sites (`teenage.engineering`, `stripe.com`, `linear.app`, `pudding.cool`, `locomotive.ca`):

1. **Architectural `1px` rails & zero-shadow discipline** — Use continuous vertical guide rails, horizontal `1px` hairline dividers, or flat `0px`-radius colored mats instead of floating `rounded-2xl shadow-lg` boxes.
2. **Varied section cadence & ground-polarity shifts** — Change column splits between adjacent bands (`65/35` → full-bleed → `1px`-ruled list → dense workbench) and flip light ↔ dark grounds deliberately to pace long scrolls.
3. **Grid interrupt tiles & thumbnail-free indices** — In dense multi-column archives, open directly into a sticky filter bar and break monotony with editorial interrupt tiles (staff picks, newsletter, promos); or drop thumbnails altogether for monumental centered typographic rows separated by `1px` rules.
4. **Two-tone luminance headlines & `3.5x–5x+` multi-voice type** — Emphasize an `<h1>` with a bright/dark lead clause + muted continuation (never gradient text), paired with 2–3 distinct type voices (display + body + mono micro-metadata).
5. **Live embedded domain artifacts (not icon filler)** — Embed interactive product workspaces with real tabs, miniature DOM UI graphics, real data visualizations, or custom technical line-art/stickers instead of `40×40` icon-in-squircle cards.
6. **Domain-shaped chrome & asymmetric footers** — Omit marketing heroes on archives/catalogs, use asymmetric (`2:1:1`) or razor-compact technical footers, and keep idiosyncratic brand sections instead of identical 4-column SaaS templates.

### Expressive & Interactive Web Apps (Experience Mode)

Distilled from inspecting all **28/28 prize-winning apps** across all 7 editions (2020–2026) of the Hatsune Miku Magical Mirai Programming Contest (`magicalmirai.com`) and the official ProCon pages:

1. **Diegetic UI & in-universe chrome** — Embed controls, navigation, and even legal/system notices *inside* the subject's physical or cultural metaphor (car-navi bezel + punched luggage-tag cards, compass/elevation rulers + tanzaku strips, or an in-universe bot posting license notices inside a social timeline) instead of generic toolbars.
2. **Custom viewport framing & aspect-ratio staging** — Frame the stage intentionally instead of a plain centered box: octagonal beveled viewports, picture-card bezels over patterned wallpaper, desktop-centered 9:16 portrait stages, 3D gallery-room portals, or hardware bezels.
3. **Diegetic boot, loading & visual gesture onboarding** — Avoid bare generic spinners on white. Use paper-grain progress bars, thematic/comic spinners, vector orbit/swipe diagrams, or upfront audio/orientation/capability gates (plus a "hide UI" toggle on stage/creator tools).
4. **Right-engine-for-the-metaphor compositing** — Pure DOM/CSS + inline SVGs for app/scrapbook metaphors, layered 2D canvases for illustrated parallax, and WebGL/WebGPU paired with a crisp DOM HUD for 3D worlds. Never force heavy 3D where DOM is sharper, or draw blurry canvas text where DOM typography belongs.
5. **Persistent accumulation & keepsake end-states** — Let interactions leave lasting visual traces (assembling a mosaic, growing a scene, compiling a flippable scrapbook or route map) instead of disposable one-shot fades.
6. **Multi-input progressive fallback** — Pair ambitious sensors (webcam tracking, gyro, voice, keyboard-as-instrument) with seamless mouse/touch/viewport fallbacks.
7. **Reciprocal agency & semi-unpredictability** — Offer continuous control (2D emotion vectors, tactile scrubbing, detours) and subtle generative variation so revisits feel alive.
8. **Expressive editorial layering (beyond minimalism)** — Keep dense festive/event pages scannable with bilingual display/subtitle lockups, chamfered or dual-border offset-shadow frames, halftone/atmospheric overlays, and full-bleed key visuals.

---

## 8. Templates

### Brief Template
```text
Business: <name, trade, town, what makes it different in one sentence>
First action: <book | call | order | download | visit | sign up>
Surface mode: <Persuade | Experience | Operate | Read>
Type: <display face> / <text face> / <accent face, optional>
Color: <ground> <surface> <ink> <action> <accent used only for ...>
Motion choreography: <entrance timeline, scroll-linked scenes, Flip/pointer interactions>
Sections and counts: <ordered list with item counts>
Facts from the owner: <prices, hours, names, addresses, policies — list what is missing>
```

### `AGENTS.md` Editing Contract (for handoff)
```markdown
## Keep
- Every id, data-section, data-motion, data-part, and CSS custom property the script reads
- Tokens and fonts in :root; fixed counts and matching nth-child rules
- Full readable layout with prefers-reduced-motion: reduce

## Replace
- Placeholder rows (og-image, favicon, phone, email, form action, social links)
- Demo names (all letter cases), photos (with width/height/alt), <title>, meta description, OG tags

## Ask the owner for
- Every missing business fact — never invent

## Verify
- 390px and 1440px, reduced motion on, Tab reaches every control, console clean
```

### Anti-Regression Adaptation Prompt
```text
Open index.html, AGENTS.md, and DESIGN.md. Replace the demo text with the facts below.
Do not invent numbers, names, prices, or addresses — leave a visible TODO and ask when missing.
Keep the fonts, :root variables, layout, and animations. Change content only; no new gradients,
cards, or sections. When done, check at 390px and 1440px and report any overflow.
```

---

## 9. Pre-Launch Check (9 Points)

1. Search for demo names, prices, dates, and `href="#"` links — replace or remove.
2. Read every headline aloud; rewrite around a fact if a competitor could use it.
3. Delete any logo, quote, or number you cannot verify.
4. Ensure real images with explicit `width`/`height` and descriptive `alt` (or `alt=""` if decorative).
5. At `390px` width: zero horizontal overflow, comfortable tap targets, menus open and close.
6. Tab through the entire page: focus is always visible, every link and control reachable.
7. Enable `prefers-reduced-motion: reduce` and reload: all content renders in full.
8. Submit every form (valid and invalid) and verify real feedback.
9. Ten-second test on the first viewport: can a new visitor say what you do and what to do next?
