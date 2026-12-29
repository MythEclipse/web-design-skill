---
name: design-principles
description: "Six design decisions, AI-slop tells, pre-launch checklist."
---

# Design principles: making decisions instead of averaging

Distilled from 8b.com/templates/not-ai-generated/ (16 tells) and the 106-site corpus. A page reads generic when nobody made its decisions; the model fills each gap with the most-seen option. Fix the decisions and the page becomes specific.

What the corpus actually does for each decision — layout, type, colour, shape, component and motion frequencies with example slugs — is in `references/patterns.md`. **Treat every corpus study as a code & craft example to learn mechanisms from**, never as a monotonous template to clone verbatim across projects.

## The six decisions

| Decision | What "decided" looks like | What "left open" looks like |
|---|---|---|
| Business + first action | "Visitors book a table; the first screen has the booking link and tonight's menu." | "A modern landing page for a restaurant" |
| Type | "Bricolage Grotesque (display, condensed 75%), Besley (prices, quotes), Asta Sans (body)" | Inter, one weight, everything 16px |
| Colour | "Lime #d7f36b ground, ink #131510 text, green #12801f action, red #e2382a only on sticker diamonds" | "A nice palette", purple-blue gradient |
| One motion idea | "Each menu cell slides in from alternating sides as it climbs to mid-screen." | Fade-up on every block |
| Section order + counts | "Opening, menu (6 burgers, 6 sides), griddle, pickles, room, nights, rules, FAQ, quotes, visit" | Hero, features, testimonials, pricing, FAQ |
| Facts to ask for | "Six prices, hours, address, sourcing, staff, booking policy, allergen notes" | Invented numbers and reviews |

Write them down before coding — in the brief, `DESIGN.md`, or the top of the file. An agent that reads them keeps the decisions; one that doesn't averages them away.

## Type

- Name typefaces by role. One family in several weights is enough for 30 of 106 sites; two or three is common (display + text + accent).
- 37 typefaces appear across the corpus; Inter appears in none. Common picks: Host Grotesk, Asta Sans, TikTok Sans, Bricolage Grotesque, Kalnia, Besley, Hedvig Letters Serif, Stack Sans Headline/Text, Funnel Display, Onest, Geist, Pliant, Playpen Sans (handwriting accent), Playwrite US Modern (script accent).
- Set the heading face large (clamp() 44-128px display) with tight line-height (0.9-1.0) and slight negative tracking; body 16-20px, line-height 1.5-1.6.
- Keep a small all-caps label only where it carries information (a step, a date, a course code). Label above every heading is tell #05.
- A handwriting/script face is an accent for notes, not body text.

## Colour

- 3-5 colours with a job each. Typical job map: ground, text, primary action, accent-used-once, surface/panel.
- Take the palette from the trade, not from trends: tile store = near-black + blue/yellow/red cells; perfumery = dark + cream; roastery = cream, indigo, rust.
- Contrast: body text ≥ 4.5:1, large text ≥ 3:1. Check every text/ground pair, including text on buttons and on photos.
- Dark grounds with one accent and cream grounds with one accent are both valid — pick because it fits the trade, not because it isn't purple.
- Gradients: flat grounds are the default. No purple-to-blue behind the headline, no glowing blobs.

## Layout

Replace hero + three icon cards with a shape that belongs to the business:

- menu board (two-column grid of cells, alternate rows reversed)
- price table / timetable / stepped list / timeline
- hairline grid over the whole page (four columns, five rules) — pottery studio
- ruled grid of coloured cells with 2px gaps — tile store
- stacked paper sheets in one column ≤ 820px with index tabs — genealogy
- one long sentence with two photo pills — tailor
- photo cards that stack and shrink as the next covers them — arcade bar
- arched windows / rounded tiles on a near-black frame — perfumery, birth center
- a single long scroll with pinned stages: most sections are static, one or two are held while a sequence plays

Shape language: pick corners and shadows on purpose and vary by role (pill buttons + hard offset shadows; or square corners and no shadows; or one radius shared everywhere). Identical radius + soft shadow on every box is tell #08. Avoid frosted glass panels and emoji bullets.

## Motion

- One idea, one sentence. It is the thing a visitor remembers; nothing else competes with it.
- Typical ideas: a horizontal track that slides while pinned; photo cards stacking; a wordmark splitting as you leave the first screen; a list flipping from one state to another; a round frame turning beside a list; a dashed line drawing; cards dealt out of a pile; a grid flipping in a diagonal wave.
- Motion must be optional and must degrade to the finished static layout (see `motion-patterns.md`).
- Prefer transform/opacity/filter; keep scroll-linked motion cheap (no layout reads inside scroll handlers; measure once, write CSS variables).

## Copy

- A headline with a number, a place or a house rule ("nothing goes on the chart until two independent records agree"). If a competitor could use the headline unchanged, rewrite it.
- No words in threes ("fast, simple, powerful") — replace each adjective with the fact behind it or cut it.
- Show only proof you can back up: real quotes, real logos, real numbers. No stock people at laptops.
- Demo text in examples is invented; never ship it as real claims.

## 16 tells of an AI-generated page (check the built page)

1. Purple-to-blue gradient behind the headline → flat ground from the trade
2. Glowing blobs behind content → remove; a real photo or plain ground
3. One sans (often Inter) for everything, one weight → heading face with character, set large
4. One headline word in gradient/another colour → make the sentence specific instead
5. Small all-caps label above every heading → keep only where it says something
6. Centred hero with pill badge and two buttons → open with what is most yours + one action
7. Three cards with an icon each → menu, price table, timeline, list shaped like the business
8. Same radius and soft shadow on every box → one shape language, varied by role
9. Frosted glass panels → solid panels
10. Emoji as bullets → plain bullets, or numbers only where order matters
11. Every block fading up on scroll → one moment that moves
12. Hero, features, testimonials, pricing, FAQ in that order for any business → order by what the customer asks first
13. Headlines that fit any company ("Revolutionize your workflow") → a number, a place, a house rule
14. Words in threes → the fact behind each adjective
15. Proof nobody can check → only what you can back up
16. Stock pictures of people at laptops → your own photos or real product screenshots

Five or more hits → visitors read it as generic before they read a word.

## Pre-launch check

1. Search for demo names, prices, addresses, dates and `href="#"` links. Replace or remove the block.
2. Read every headline aloud; rewrite around a fact if a competitor could use it.
3. Delete any logo, quote or number you cannot back up.
4. Swap stock photos for the owner's, each with short alt text.
5. At phone width: nothing scrolls sideways, tap targets are comfortable, the menu opens and closes.
6. Tab through: focus is always visible, every link and field reachable.
7. Reduced motion on + reload: all text is there and readable.
8. Send a test through each form and confirm it arrives.
9. Show the first screen to someone for ten seconds; ask what you do and where. If they can't say, fix the screen.

## Review pass with numbers

When the page is built, run this before shipping. Sources: `references/ui-critique-and-polish/exact-value-review/`, `references/ui-baseline-and-review/`, `references/ui-animation-craft/`, `references/visual-direction/design-philosophy.md`.

**Exact values (not preferences)**
- Outer radius = inner radius + padding + border; past 24px padding treat layers as separate surfaces.
- Content image outline: `1px` inset `1px` in `oklch(0 0 0 / 0.1)` (light) / `oklch(1 0 0 / 0.1)` (dark) — never a tinted neutral.
- Icon stroke follows text weight: 1.5px at 400 → 2.5px at 700; one icon library per surface; icons use `currentColor`; outline default, fill = active.
- Hit area: WCAG 2.5.8 AA 24×24; aim 44×44 touch, 40×40 desktop. Extend with a pseudo-element, never overlapping.
- Focus ring: `:focus-visible`, 2px, ≥3:1 against adjacent colours; never fully hidden behind sticky headers.
- Body text ≥400 weight below 18px; weights 100-300 only at 28px+; line-height display 1.1, headings 1.2-1.3, body 1.5-1.6; unitless; measure 60-75ch.
- Hover-only styles inside `@media (hover: hover)`; scrollable overlays get `overscroll-behavior: contain`.
- `font-variant-numeric: tabular-nums` on changing numbers; `text-wrap: balance` headings, `text-pretty` body; `…` not `...`; curly quotes.
- iOS inputs ≥16px to avoid zoom; form labels always visible (placeholder is never a label); inline errors next to fields; focus the first error on submit.
- Buttons: `:active` scale 0.96-0.97; never `scale(0)` — start at 0.95 + opacity 0; `transform-origin` from the trigger for popovers, centred for modals.
- Easing: ease-out on enter (ease-in only on exit); transitions not keyframes for reversible state; duration by size: tooltip 150ms, dropdown/menu 250ms, modal/drawer 350-450ms.
- Never animate keyboard-initiated actions; an animation that is the only feedback fails (pair with colour/icon/label).
- Three-size body discipline (`references/visual-direction/design-philosophy.md`): at most 3 body sizes, ≤2 font families, no text <13px above the fold, sentence case labels.
- Hero-or-not: news, blogs, dashboards, docs, search and tools open straight into content, not behind a 100vh banner.
- Accessibility review cites WCAG 2.2 A/AA criteria by number; a finding needs a concrete location (component, line, copy), not a tendency.
- Slop gate: a choice is suspect when it could be pasted into an unrelated product unchanged, repeats a known generated pattern, conflicts with the local system, or carries no information. Judge the visible result; do not guess who made it.
