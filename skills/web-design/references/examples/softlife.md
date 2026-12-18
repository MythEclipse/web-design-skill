---
version: alpha
name: "Community club template by 8B"
description: "Members' club and community website in cream, crimson and pink with arch photo frames, a light-and-bold serif and a handwriting signature. Free HTML template by 8B, MIT."
colors:
  primary: "#a10728"
  secondary: "#720808"
  tertiary: "#fec6d3"
  blush: "#f6e6e5"
  powder-blue: "#bad4ed"
  pale-blue: "#dae9f7"
  linen: "#efe4d8"
  surface: "#fcf8f3"
  on-surface: "#720808"
typography:
  headline-display:
    fontFamily: Kalnia
    fontSize: 5.6rem
    fontWeight: 300
    lineHeight: 0.98
    letterSpacing: -0.02em
  headline-md:
    fontFamily: Kalnia
    fontSize: 1.875rem
    fontWeight: 400
    lineHeight: 1.06
    letterSpacing: -0.01em
  body-lg:
    fontFamily: Onest
    fontSize: 1.3125rem
    fontWeight: 300
    lineHeight: 1.5
  body-md:
    fontFamily: Onest
    fontSize: 1.0625rem
    fontWeight: 300
    lineHeight: 1.65
  label-md:
    fontFamily: Onest
    fontSize: 0.75rem
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0.2em
  label-sm:
    fontFamily: Onest
    fontSize: 0.6875rem
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: 0.14em
  script-lg:
    fontFamily: Playwrite US Trad
    fontSize: 3.25rem
    fontWeight: 300
    lineHeight: 1.5
  button:
    fontFamily: Onest
    fontSize: 0.8125rem
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: 0.16em
rounded:
  tile: 26px
  card: 64px
  arch: 999px
  full: 999px
spacing:
  gutter: 56px
  section: 176px
  grid-gap: 24px
  board-gap: 14px
  statement-width: 70rem
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.surface}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    padding: 0.95em 1.9em
    height: 48px
  button-secondary:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.secondary}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    padding: 0.95em 1.9em
    height: 48px
  nav-bar:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.secondary}"
  card-pink:
    backgroundColor: "{colors.tertiary}"
    textColor: "{colors.secondary}"
    rounded: "{rounded.card}"
  card-oxblood:
    backgroundColor: "{colors.secondary}"
    textColor: "{colors.surface}"
    rounded: "{rounded.card}"
  arch-photo:
    backgroundColor: "{colors.linen}"
    rounded: "{rounded.arch}"
  badge:
    backgroundColor: transparent
    textColor: "{colors.primary}"
    typography: "{typography.label-sm}"
    rounded: "{rounded.full}"
    padding: 0.45em 1em
  input-field:
    backgroundColor: transparent
    textColor: "{colors.secondary}"
    rounded: 0px
    height: 48px
---

## Overview

Softlife is a community website template; the demo is a members' house with clubs, a weekly rhythm, a small shop and three membership tiers. Its idea is warmth over polish: a cream page, deep oxblood ground, crimson headings and pink and powder-blue panels, with photos cut into arches. Every heading pairs a hairline phrase with a bold one, so the type itself looks like soft and firm at once. A handwritten signature signs the founder's letter. It is for a place that wants to feel like a living room, not a brand.

## Colors

- **Primary (#a10728):** crimson. Section headings, the wordmark, the Join button and badges.
- **Secondary (#720808):** oxblood. Body text on the page, the dome behind the first screen, the manifesto ground, dark cards, the door leaves and the hover fill of the main button.
- **Tertiary (#fec6d3):** pink. Cards, the footer ground, the highlight words in the manifesto, selection colour and the hover fill of the light button.
- **Blush (#f6e6e5):** a pale pink for the quietest cards and for secondary text on dark ground.
- **Powder blue (#bad4ed):** cards, the moodboard gingham and one hero chip.
- **Pale blue (#dae9f7):** stripes on the moodboard and one hero chip.
- **Linen (#efe4d8):** the warm fill behind photos inside arches.
- **Surface (#fcf8f3):** the cream page and light button faces.
- **On-surface (#720808):** the text colour on cream.

Cream and oxblood do the work; crimson is for headings and actions. Pink and blue are fields, never text.

## Typography

**Kalnia**, a serif that mixes hairline and heavy strokes, is the heading face. Section headings are weight 300 at up to 5.6rem with a bold `<b>` phrase at 700, for example "A week, softly". The wordmark sets "soft" at weight 200 and "life" at 700, sized to the page width. Card titles are 400 with a bold word. **Onest** is the body face at weight 300 (17px, line height 1.65), with 600-weight uppercase labels in wide tracking (0.14em to 0.24em) and buttons at 13px. **Playwrite US Trad** is a handwriting face used only for the founder's signature and one script line on the moodboard. Sizes use `clamp()`; tokens give the desktop maximum and rem values assume 16px.

## Layout

There is no global max width. Sections run edge to edge with a gutter of 16px to 56px and vertical padding of 96px to 176px. Two-column sections use a 5fr and 7fr split, with a sticky side in the FAQ and the journal; the shop uses two equal halves with a sticky photo frame on wide screens. The club tiles sit in four columns with every second tile pushed down. The week is seven arches in a row, the moodboard a six-column collage with named areas, and the footer four columns. The statement text is held to 70rem.

At 1023px the navigation collapses into a full-screen oxblood menu with large serif links and the grids fall to two columns. At 899px the week becomes a list of small arches with captions and most two-column sections stack. At 767px the moodboard turns into three columns. At 719px the first screen becomes one centred column.

## Elevation & Depth

No shadows at all. Depth is made from colour fields and shapes: an oxblood dome rising behind the first screen, rounded cards laid on cream, arch chips standing at the foot of the dome, and a thin crimson-tinted border under the navigation. The membership cards turn over in 3D with a 1600px perspective, showing a monogram on the back.

## Shapes

Soft and round. Buttons and badges are pills (999px). Cards and photo frames use a large radius, up to 64px and 26px on phones; moodboard tiles and thumbnails use up to 26px. The signature shape is the arch: a 999px radius on the top corners only and a square base, used for hero chips, week frames, the shop photos, the founder's portrait and the door. Menu and FAQ toggles are small squares with a 30% radius. Form fields are open: only a 1px bottom line.

## Motion

The page loads no animation library. Scroll scenes are CSS scroll-driven animations (`animation-timeline: view()` and named view timelines), written per section in `<style data-8b-part="scene:...">` blocks. A small inline motion kit at the end of the body numbers items for staggers, measures distances into CSS variables (the moodboard's pile, the journal poster's room), splits headings into words, adds `is-in` to `data-8b-motion` elements as they arrive, pauses endless loops off screen, and smooths the mouse wheel (fine pointers only; touch scrolls natively). The scroll rules sit in the `<style data-8b-part="motion">` block and the per-section `scene:...` blocks under a media query for no reduced motion and scripting, wrapped in `@supports (animation-timeline: view()) and (order: sibling-index())`, and the inline `data-8b-part="8b"` script at the end of the body checks the same conditions before it runs. The one idea is weight: type thickens, arches rise, shapes swell and cards turn.

- **First screen:** on load (CSS keyframes) the two halves of the wordmark slide in, a small star pops onto the i and twinkles, chips rise and bob under it, and the photo opens and drifts. Scrolling away, the oxblood arch swells into a full-width dome as the two words part.
- **Manifesto:** the ground widens from the width of the hero's arch, then the statement thickens word by word from hairline (a short scene script sets each word's weight from the scroll position), and key phrases turn pink.
- **Week:** from 900px the section is held in place for a stretch of scroll and the seven arches rise one by one, their colour panels drop away and each photo settles from a zoom.
- **Headings:** bold phrases grow from hairline to bold as they appear. Club tiles fade in tilted and settle straight.
- **Moodboard:** held in place, twelve small tilted tiles deal out one by one from a pile in the centre into the collage.
- **Shop:** from 1024px the four tiles stack into one sticky frame beside the list; from the second product on, its colour panel and arch photo wipe up into it.
- **Journal:** the two words on the pink poster slide to the middle, then apart.
- **Letter:** the signature inks in left to right and the big motto slides right.
- **Membership:** the heading slides in from the left and the three cards turn over in turn (from 900px; on narrower screens each card turns as it arrives).
- **Contact:** two oxblood door leaves slide open over the photo.

With reduced motion, and in browsers without CSS scroll-driven animations (older browsers), the motion style block does not apply and the motion script does not run: the smooth wheel, the heading effects and all scroll scenes are off, scrolling is the browser's own and every section shows its finished layout (the manifesto with its pink phrases, the moodboard as a collage, the shop as a two-by-two grid of tiles, the cards face up, the doors open). The first screen's load-in, the twinkling star, the bobbing chips and the drifting photo are CSS keyframes under `prefers-reduced-motion: no-preference`, so they still play in older browsers and stop with reduced motion. Hover fills and underlines remain in both cases. If a scene's script throws, the kit logs an error and switches off that scene's styles, so only its section stays static.

## Components

- **Button primary:** crimson pill, cream uppercase label, 48px high. On hover an oxblood arch rises inside it.
- **Button secondary:** cream pill with oxblood label, used on the dark card; a pink arch rises on hover.
- **Nav bar:** cream, fixed, crimson logo in Kalnia (light "soft", bold "life"); it slides away on scroll down and returns on scroll up.
- **Card:** pink, oxblood, powder blue or blush with a big radius and generous padding.
- **Arch photo:** a photo cropped to an arch on a linen ground.
- **Badge:** an outlined pill with a small uppercase label.
- **Input field:** transparent with a bottom rule, 48px high, uppercase label above.

## Do's and Don'ts

- Do pair a hairline phrase with a bold phrase in headings.
- Do crop key photos to arches and keep the base square.
- Do keep corners generous: pills for actions, big radii for cards.
- Do use crimson for headings and actions, oxblood for text, pink and blue for fields.
- Don't add drop shadows, sharp corners or pure black and white.
- Don't use the handwriting face for anything but signatures and one script accent.
- Do set text on pink, blue and blush fields in oxblood; don't use pink or blue as a text colour.
- Don't add a fourth typeface or stock icons; the toggles and the star are drawn shapes.
- Do build new motion as CSS scroll-driven animations inside the `data-8b-part="motion"` or the section's `scene:...` style block, with the inline kit for measurements; keep that block, the `data-8b-part="8b"` script, `data-8b-section`, `data-8b-motion` and `data-8b-items`.
- Don't add GSAP, Lenis or any other animation library.
