---
name: copy-and-prompting
description: "UI/docs writing rules, brief, DESIGN.md, prompt templates."
---

# Copy and prompting

## Copy rules

- Headline = a fact with a number, a place or a house rule. "Forty seats, twelve counter stools, booths for six." "Nothing goes on the chart until two independent records agree." Not "Revolutionize your workflow".
- Replace every adjective with the fact behind it, or cut it. No words in threes ("fast, simple, powerful").
- Proof you can check only: real reviews with names/areas, real numbers, real logos. Never invent prices, hours, staff, reviews, awards.
- The first screen must answer, in ten seconds: what you do and where. Open with what is most yours (the room, the dish, the product) + one clear action.
- Section order = order of the customer's questions: hours first for a bar, prices for a class, menu for a restaurant, timetable for a school.
- Microcopy: buttons name the action ("Book a booth", "See the menu", "Send a doodle"), not "Learn more".
- If a fact is missing, leave a visible TODO and ask the owner — do not fill the gap.

## The brief (what to decide before building)

Write these six, concretely:

```
Business: <name, trade, town, what makes it different in one sentence>
First action: <book | call | order | download | visit>
Type: <display face> / <text face> / <accent face, optional>
Colour: <ground hex> <text hex> <action hex> <accent hex used only for …> <surface hex>
One motion idea: <one sentence>
Sections and counts: <ordered list with item counts>
Facts from the owner: <prices, hours, names, addresses, policies — list what you need>
```

## DESIGN.md (token spec for an agent)

Format from Google's design.md (alpha): YAML front matter with tokens, then prose sections. The 8B corpus adds a `## Motion` section.

```markdown
---
version: alpha
name: "<Site name> template"
description: "<one sentence: trade, palette, type, motion idea>"
colors:
  ground: "#..."
  ink: "#..."
  action: "#..."
  accent: "#..."
  surface: "#..."
typography:
  headline-display: { fontFamily: Bricolage Grotesque, fontSize: 124px, fontWeight: 800, lineHeight: 0.9, letterSpacing: -0.012em }
  body-md:           { fontFamily: Asta Sans, fontSize: 17px, fontWeight: 400, lineHeight: 1.55 }
rounded: { full: 999px, card: 22px }
spacing: { section: 96px, gutter: 24px }
components:
  button-primary: { backgroundColor: "{colors.action}", textColor: "{colors.surface}", typography: "{typography.button}", rounded: "{rounded.full}", height: 54px }
---
## Overview
## Colors      (each token: job)
## Typography  (scale + where each is used)
## Layout      (grid, max width, breakpoints)
## Elevation & Depth
## Shapes
## Motion      (the one idea, timelines, gate, timings, what reduced motion switches off)
## Components
## Do's and Don'ts
```

Validate with `npx @google/design.md lint DESIGN.md` — checks structure, dangling token references and WCAG AA 4.5:1 text/background pairs.

## AGENTS.md (editing contract for an agent)

```markdown
## Keep
- Every id, data-section, data-motion, data-part and data-* attribute the CSS/script read
- Tokens and fonts in :root; fixed counts (data-fixed) and matching nth-child rules
- With reduced motion the page reads in full
## Replace
- data-placeholder rows (og-image, favicon, phone, email, form, social)
- Links to demo targets → owner's targets
- Name (any letter case), favicon letter/colours, photos (src, width/height, alt, CREDITS.md)
- <title>, meta description, og tags
## Ask the owner for
- Every demo fact, never invented (list them)
## Known limits
- What is hardcoded (counts, --len values, nth-of-type rules), what breaks below which width
## Check
375 and 1440 px, reduced motion on, older browser (static layout), console clean
```

## Prompts

**Adapting an existing page in a folder (Claude Code / Codex / Cursor):**

```
Read AGENTS.md in this folder, then edit index.html only.
Job: turn this page into the site for <business: town, address, hours, items with prices, …>.
Keep: the palette (<hexes with jobs>), the typefaces, <the motion idea>, the <N> <items>, every section id and every class AGENTS.md lists.
Change first: the name in every letter case, then <items>, prices, address, photos.
If a fact is missing, stop and ask me. Leave a visible TODO instead of inventing a price, an hour or a review.
At the end, check the page at 1280 px and 375 px wide and list anything that overflows.
```

Three things carry it: what to keep, the order of changes, a stop rule for missing facts. Add "no new libraries and no new animations" when the page already has held/pinned stages.

**Building from scratch for a JS app builder (Lovable / v0 / Bolt):**

```
Build a landing page for <app: what it does, who it is for, two plans with prices>. The attached screenshot is the visual reference: copy its decisions, not its words.
Decisions to follow:
- One long page: <section order>.
- <Ground hex> frame, <surface hex> panels, <accent hexes> as panel colours, <one loud accent>.
- <Typeface A> and <Typeface B> from Google Fonts.
- <One motion idea>.
- Sections and counts: <...>.
```

**Preventing the second-prompt regression ("make it more modern"):**

```
Open index.html, AGENTS.md and DESIGN.md. Replace the demo text with the facts below. Do not invent numbers, names, prices or addresses: ask when a fact is missing. Keep the fonts, the variables in :root, the layout and the animations. Change content only; no new gradients, cards or sections. When done, open at 1280 and 390 px and list anything that differs from before.
```

## Demo text: what to strip

Everything in an example that is a *fact about a fictional business*: name, address, phone, email, hours, prices, staff, reviews, stats ("94 lenders"), years, policies, social handles, legal line. Keep the structure and the tone; replace the content.


## Bundled Writing & Microcopy Guides

| Topic | Load |
|---|---|
| Technical & docs writing rules (active voice, plain verbs, sentence length) | `references/copy-and-prompting/technical-writing-rules/SKILL.md` |
| UI microcopy review rules (buttons, labels, errors, empty states) | `references/copy-and-prompting/ui-microcopy-rules/SKILL.md` |
