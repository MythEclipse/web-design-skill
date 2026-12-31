---
name: patterns
description: "What the 106 sites do: layout, type, colour, shape, motion."
---

# Patterns in the corpus (what 106 sites actually do)

Counts are from the 106 `DESIGN.md` studies in `references/examples/`. They are keyword/token
frequencies (`colors.surface`, `typography.headline-display.fontSize`, `components.*`, and bullets
under `## Motion`), not exact audits — treat them as approximate. Each pattern lists example slugs
that use it — open one with `references/examples/<slug>.md` (motion per section) or fetch the source
with `scripts/fetch_example.py <slug> <dir>`. Recipes for the motion ones are in
`references/motion-and-interaction.md`.

## Page layout patterns

| pattern | sites | use when | examples |
|---|---|---|---|
| Full-bleed sections, side gutter only | 66 | the page is a sequence of ground-colour bands; gutter 20-72px, section padding 88-180px | affina, dillys, evenkeel, chewsday, cut-short |
| Max-width container + fluid gutter | 46 | one content column, calmer reading; container 1040-1320px | arcline, keylight, farlight, bankermark, burrow |
| Two-column section head (title left, lead right) | 16 | every section opens the same way: heading + short paragraph | dillys, farlight, furrow, glim, haldane |
| Asymmetric content split (5:7, 7:5, 6:5) | 45 | photo/text pairs that are never 50/50 | affina, aubade, bankermark, grist, haldane |
| Alternating rows (menu board) | 23 | menus, price lists, specs: copy cell / photo cell swap sides row by row | dillys, affina, evenkeel, glaze, highkick |
| Sticky photo column beside list | 17 | a list of 3-6 stories where one frame swaps photos as rows pass | grist, ashlar, binario-tre, burrow, dillys |
| Sticky heading beside content | 4 | long FAQ or rules list with the title held on the left | dillys, kitfell, loud-kettle, melty |
| Breakpoints: ~900px first, ~760px second | 95 | grids collapse to one column at 900/899/860px; opening and quotes change again at 767/760px | affina, dillys, keylight, grist |
| Fluid spacing scale (clamp / vw) | 57 | gutter `clamp(20px, 4.6vw, 72px)`, section padding `clamp(96px, 12vw, 180px)` | affina, arcline, burrow, chewsday, elbowroom |
| Section count: 8-10 per page (median 9) | 74 | one screen per section; 5-12 is the range; counted from `## Motion` bullets | dillys, grist, keylight |

## Section patterns (the order that fits the trade)

The corpus reuses the same section *roles* under different names; pick the ones the customer asks for, in that order.

| role | what it does | common names in the studies |
|---|---|---|
| Opening | one screen: what you do, where, one action | Opening, First screen, Cover, Hero |
| Menu / price board | the offer with prices, alternating cells or a ruled table | Menu, Prices, Fees, Offer, Courses |
| Method / process | 3-5 steps or moves, often a pinned horizontal track | Method, Process, Rules, Week, Path |
| Proof | quotes, reviews, numbers, logos; staggered columns or a ticking number | Quotes, Reviews, Stories, Clients, Numbers |
| People | team, makers, coaches, hosts; portraits settle from a zoom | Team, Makers, Coaches, Hosts, Advisers |
| Gallery / work | 4-6 photos dealt from a pile or stacked | Work, Gallery, Rooms, Looks, Shots |
| FAQ | sticky heading left, `<details>` list right | FAQ, Questions |
| Visit / contact | address, hours, map, form; two columns | Visit, Contact, Booking, Find us |
| Footer | wordmark, links, credit; often an endless loop strip | Footer |

## Type patterns

- **How many faces**: 1 face 30 sites, 2 faces 60, 3 faces 16. Two is the default (display + text); a third is an accent (script, mono, serif for prices/quotes).
- **Faces in the corpus** (by sites): Host Grotesk 26, TikTok Sans 15, Gabarito 13, Geist 12, Google Sans 11, Instrument Sans 9, Bricolage Grotesque 8, Playpen Sans 8, Source Serif 4 7, Schibsted Grotesk 7, Onest 7, Pliant 7, Asta Sans 6, Rethink Sans 6, Playwrite US Trad 5, Reddit Sans 4, Kalnia 4, Radio Canada Big 4, Stack Sans Headline/Text 4, Funnel Display 4, Mozilla Headline 4, Roboto Serif 3. Serif is used by 19 sites (mostly as a second face for quotes, prices or headings). Inter: 0.
- **Scale roles** (most frequent token names): `headline-display` 94, `headline-lg` 80, `headline-md` 81, `body-md` 102, `body-lg` 55, `label-md` 72, `wordmark` 34, `price` 12, `quote` 7.
- **Display**: large (median ~100px among 81 plain-px `headline-display` tokens, p25 92 / p75 136, up to 340px for one word), tight line-height 0.9-1.0, negative tracking −0.01 to −0.05em. Headline weights split between 400/500/800/700 — pick one voice (light 300-400, or heavy 700-800), not both.
- **Body**: 17px median (15-20px), line-height 1.5-1.6, near-zero tracking. Labels: 13px, often uppercase with +0.1em tracking — only where they carry information.

## Colour patterns

- **Light or dark ground**: among the 100 studies with a hex `colors.surface` token, 84 light and 16 dark (RGB mean >127). Most pages are light; pick from the trade.
- **Tokens per page**: 8-10 (median 9): `primary`, `secondary`, `surface`, `on-surface`, `neutral`, `tertiary`, then `caption`, `hairline`, `night`, and named accents (`accent-yellow` 14, `accent-orange` 10, `accent-pink` 6, `accent-blue` 6, `accent-red` 5).
- **Accent discipline**: one saturated accent used in small territory (a sticker, a rule, a single button, a highlight mark) — 43 sites name an `accent-*` token; never a gradient field.
- **Hairlines** as a colour token (`hairline` 18 sites): 1px rules divide rows instead of cards.
- Contrast: body ≥ 4.5:1, large text ≥ 3:1; caption tokens (`caption`, `caption-on-dark`) exist because the muted grey still has to pass on its ground.

## Shape and depth patterns

- **Radius**: pill (`rounded.full` = 999px, defined in 89 studies) or square (`0px`) — not per-component radii. The two dominant choices are pill-and-square or one shared small scale (sm/md/lg).
- **Depth**: hard offset shadow or none (41 studies explicitly say "no shadow"); a soft drop shadow appears in ~25 studies, usually just one. Depth comes from ground-colour bands, overlap, and sticky layers instead.
- **Borders**: 1px hairline borders on inputs, cards and dividers in 48 sites.

## Component patterns

| component | what the corpus does | numbers |
|---|---|---|
| `button-primary` | pill (60) or square (20); solid ground with text on it, or transparent with 1px border filling on hover | height 48-52px (20+17 sites), padding `0 24px` / `0 26px` |
| `button-primary-hover` | fill rises from the bottom (0.5s) or background flips; only on hover-capable pointers | 54 sites |
| `button-secondary` / `button-outline` | outline or text link beside the primary | 47 / 15 |
| `input-field` | underline-only or filled, ~48px high (48-52px most common; 44px in a minority), label above | 98 sites |
| `nav-bar` / `nav-pill` | 64px bar most common (72px next; 76px in 3 studies), hides on scroll down, returns on scroll up (59 sites); pill nav 15 | 28 / 15 |
| `nav-link` | 15px, 1px underline draws on hover | 28 |
| `badge` / `badge-tag` | small caps chip, one accent fill | 12 / 4 |
| `card-surface` / `card-dark` | used only when cards are the business's own shape (menu cells, tickets) | 11 / 4 |
| `photo-frame` | photo with a fixed aspect, `object-position` per image, no shadow | 4 |

## Motion patterns (counts of sites whose Motion section uses them)

| pattern | sites | examples | recipe |
|---|---|---|---|
| Opening load animation (headline rise, photo settle, panel clip) | 100 | affina, dillys, undertone, overtone | motion-and-interaction.md |
| Highlight / mark / strike (ink fills a word, marker slides, selection pill) | 96 | overtone (reviews ink), undertone (marker), reflow | motion-and-interaction.md §3 |
| Draw a line (hairline fills, dashed SVG, progress line) | 68 | dillys (seam), arcline (progress), grist | motion-and-interaction.md §3 |
| Image zoom / scale settle (1.1-1.3 → 1) | 59 | affina, dillys, undertone | motion-and-interaction.md §3 |
| Fixed header hides on scroll down, returns on scroll up | 59 | dillys, affina, arcline, bankermark | seo-and-architecture.md |
| Pile → deal / fan out (cards start stacked or fanned, settle to grid) | 53 | overtone (programs), arcline (sports), undertone (shades), affina (club) | motion-and-interaction.md §3 |
| Split words / letters (per-letter stagger, word ink) | 51 | undertone ("Louder" letters spread), overtone, arcline | motion-and-interaction.md §3 |
| Sticky stage + sideways track (pinned horizontal scroll) | 50 | arcline (week), keylight (switch), grist, dillys | motion-and-interaction.md §3 |
| Cards stack and shrink (each covers the previous) | 49 | farlight (ridges), evenkeel, chewsday | motion-and-interaction.md §3 |
| Wipe / clip-path reveal (photo opens from a slit or edge) | 45 | grist, farlight (horizon slit), affina (cellar) | motion-and-interaction.md §3 |
| Giant word fills screen then shrinks to its place | 10 | undertone ("Late"), isoline, loud-kettle, misprint | motion-and-interaction.md §3 |
| Headline lines rise out of masks | 37 | grist, affina, arcline | motion-and-interaction.md §3 |
| Rotate / quarter turn / flip | 34 | affina (cellar frame turns 90° per step), quarter-turn (tiles) | motion-and-interaction.md §3 |
| Ticking number / live counter | ~2 | tallyhouse, midblock ("time ticks up") | motion-and-interaction.md §3 |
| Sticky photo frame with rows (photo swaps per row) | 17 | grist, ashlar, dillys, bankermark | motion-and-interaction.md §3 |
| Background colour shift (ground changes over the run) | 10 | binario-tre, farlight (night), kilnfield, furrow | motion-and-interaction.md §3 |
| Endless CSS loop (pauses off screen; no "marquee" in the corpus) | ~50 | affina, arcline (ring turns 26s), dillys | motion-and-interaction.md §3 |

How to use the counts: they show what is *idiomatic* for this kind of page and which example to open. Combine **multiple distinct, non-colliding mechanics** across chapters (see `references/motion-and-interaction.md` for multi-scene GSAP 3.13+ choreography), then use the table to find the closest study slug.

## Anti-patterns (seen when the pattern is dropped)

- Hero → features (3 icon cards) → testimonials → pricing → FAQ in that order for every trade (see `references/design-process.md` §6)
- Every block fading up on scroll; fade-up is not in the corpus's top ideas — only 37 sites use a line rise, and it is for the headline, not every block
- Identical radius + soft shadow on every box as the default container; the corpus uses cards purposefully when they fit the object or design system (menu cells, tickets, interactive artifacts)
- Unmotivated font soup or Inter autopilot (stick to 2–3 intentional voices)
- Accent used across large fields or as a generic gradient
- Motion with no gate: no `prefers-reduced-motion`, content hidden until JS runs

## Synthesizing an Original Design (Using Patterns Without Being Monotonous)

Corpus frequencies above are **empirical craft references, not a mandatory mold**. Never clone a single same-trade example verbatim, and never fall back to the same "safe" combo (`2 faces + 8–10 sections + pill buttons`) when the user's brief calls for something different.

1. Start from the user's actual subject, surface mode, and primary action — not from a favorite slug.
2. Pick **2–3 different examples for different jobs**: inspect one for layout/grid math, a second for typography proportion, and a third for a motion mechanism in `references/motion-and-interaction.md`.
3. Study how the code works (`references/examples/<slug>.md` or `scripts/fetch_example.py <slug> <dir>`), then **close the examples** and write original code tuned to this project.
4. Vary composition, section rhythm, shape language, and palette across projects so no two builds look stamped from the same mold.
5. Write the six decisions down (`references/design-process.md` brief), then build static first.

## Where each pattern is documented

- Method and rules: `references/design-process.md`
- Motion recipes (CSS): `references/motion-and-interaction.md`
- Single-file structure & libraries: `references/seo-and-architecture.md`
- Catalog of the 106 studies: `references/examples.md`; one file per slug: `references/examples/<slug>.md`
