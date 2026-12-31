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
| **One motion idea** | "Each menu cell slides in from alternating sides as it climbs to mid-screen." | Fade-up on every block |
| **Section order + counts** | "Opening, menu (6 burgers, 6 sides), griddle, pickles, room, nights, FAQ, visit" | Hero, features, testimonials, pricing, FAQ |
| **Facts to ask for** | "Six prices, hours, address, sourcing, staff, booking policy, allergen notes" | Invented numbers and reviews |

---

## 2. Choose the Surface Mode

Match ambition and layout to what the user is actually doing on the page:

| Mode | Examples | First viewport & craft posture |
|---|---|---|
| **Persuade** | Landing pages, marketing, launches | Expressive, opinionated, bold POV. One unmistakable thesis and primary action. |
| **Experience** | Portfolios, showcases, interactive stories | High craft ambition, memorable signature interaction, editorial pacing. |
| **Operate** | Dashboards, admin consoles, tools | Open **straight into usable content** — no 100vh marketing hero. Dense, quiet, scannable, precision over decoration. |
| **Read** | Docs, articles, specs | Restraint, strong reading rhythm, 60–75ch measure, clear typographic hierarchy. |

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
- **Flat grounds by default.** Avoid purple-to-blue headline gradients and glowing background blobs.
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

## 6. The 16 Tells of an AI-Generated Page

1. Purple-to-blue gradient behind the headline → flat ground from the trade.
2. Glowing blobs behind content → remove; use a real photo or plain ground.
3. One sans (often Inter) for everything at one weight → characterful heading face, clear scale.
4. One headline word in gradient/accent color → make the sentence specific instead.
5. Small all-caps label above every heading → keep only where it carries information.
6. Centered hero with pill badge and two buttons → open with what is most yours + one action.
7. Three cards with an icon each → menu, table, timeline, or list shaped like the business.
8. Same radius and soft shadow on every box → intentional shape language varied by role.
9. Frosted glass panels everywhere → solid surfaces.
10. Emoji as bullets → plain bullets, numbers (for sequences), or SVG icons.
11. Every block fading up on scroll → one purposeful motion idea.
12. Hero → features → testimonials → pricing → FAQ for any trade → order by the customer's questions.
13. Generic headlines ("Revolutionize your workflow") → number, place, or house rule.
14. Words in threes → concrete facts.
15. Proof nobody can check → verifiable quotes, numbers, or logos only.
16. Stock photos of people at laptops → real photos or product screenshots.

Five or more hits means visitors read the page as generic before reading a word.

---

## 7. Templates

### Brief Template
```text
Business: <name, trade, town, what makes it different in one sentence>
First action: <book | call | order | download | visit | sign up>
Surface mode: <Persuade | Experience | Operate | Read>
Type: <display face> / <text face> / <accent face, optional>
Color: <ground> <surface> <ink> <action> <accent used only for ...>
One motion idea: <one sentence>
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

## 8. Pre-Launch Check (9 Points)

1. Search for demo names, prices, dates, and `href="#"` links — replace or remove.
2. Read every headline aloud; rewrite around a fact if a competitor could use it.
3. Delete any logo, quote, or number you cannot verify.
4. Ensure real images with explicit `width`/`height` and descriptive `alt` (or `alt=""` if decorative).
5. At `390px` width: zero horizontal overflow, comfortable tap targets, menus open and close.
6. Tab through the entire page: focus is always visible, every link and control reachable.
7. Enable `prefers-reduced-motion: reduce` and reload: all content renders in full.
8. Submit every form (valid and invalid) and verify real feedback.
9. Ten-second test on the first viewport: can a new visitor say what you do and what to do next?
