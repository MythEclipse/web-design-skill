---
version: alpha
name: "Trampoline park template by 8B"
description: "Trampoline park website with huge red outlined type, wavy colour bands and squash-and-spring motion. Free HTML template by 8B, MIT."
colors:
  primary: "#E2130F"
  secondary: "#FFD750"
  tertiary: "#F4A804"
  surface: "#F5E3CD"
  on-surface: "#1B1B1B"
  outline-white: "#FFFFFF"
typography:
  headline-display:
    fontFamily: Bricolage Grotesque
    fontSize: 200px
    fontWeight: 800
    lineHeight: 0.84
    fontVariation: "'opsz' 96"
  headline-lg:
    fontFamily: Bricolage Grotesque
    fontSize: 118px
    fontWeight: 800
    lineHeight: 0.88
    fontVariation: "'opsz' 96"
  headline-md:
    fontFamily: Bricolage Grotesque
    fontSize: 54px
    fontWeight: 800
    lineHeight: 0.9
    fontVariation: "'opsz' 96"
  headline-script:
    fontFamily: Playpen Sans
    fontSize: 44px
    fontWeight: 800
    lineHeight: 1
    letterSpacing: 0.01em
  body-lg:
    fontFamily: Rethink Sans
    fontSize: 22px
    fontWeight: 500
    lineHeight: 1.4
  body-md:
    fontFamily: Rethink Sans
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.5
  label-md:
    fontFamily: Rethink Sans
    fontSize: 15px
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: 0.02em
  badge:
    fontFamily: Playpen Sans
    fontSize: 20px
    fontWeight: 800
    lineHeight: 1
  button:
    fontFamily: Bricolage Grotesque
    fontSize: 23px
    fontWeight: 800
    lineHeight: 1
    letterSpacing: 0.01em
    fontVariation: "'opsz' 96"
rounded:
  sm: 12px
  md: 22px
  lg: 30px
  full: 999px
spacing:
  band: 170px
  gutter: 56px
  max-width: 1440px
  wave-height: 96px
  ticket-gap: 22px
  disc: 300px
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.outline-white}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    padding: 0 30px
    height: 56px
  button-primary-hover:
    backgroundColor: "{colors.on-surface}"
  button-light:
    backgroundColor: "{colors.outline-white}"
    textColor: "{colors.primary}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    padding: 0 30px
    height: 56px
  button-outline:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface}"
    rounded: "{rounded.full}"
    padding: 0 22px
    height: 48px
  badge-yellow:
    backgroundColor: "{colors.secondary}"
    textColor: "{colors.on-surface}"
    typography: "{typography.badge}"
    rounded: "{rounded.full}"
  badge-red:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.outline-white}"
    typography: "{typography.badge}"
    rounded: "{rounded.full}"
  card-ticket:
    backgroundColor: "{colors.outline-white}"
    textColor: "{colors.on-surface}"
    rounded: "{rounded.md}"
  input-field:
    backgroundColor: "{colors.outline-white}"
    textColor: "{colors.on-surface}"
    rounded: "{rounded.sm}"
    padding: 12px 16px
    height: 52px
---

## Overview

Hopla is the website of an indoor trampoline park. The idea is a slack trampoline bed: every band of the page starts with a wavy edge, changes colour, and things in it land, squash and spring back. Cream, red, yellow and black bands follow each other like zones of a park. Headlines are enormous, condensed, uppercase and red with a white outline, photos sit in round discs or tilted white frames, and pill stickers slap on at angles. It is loud, friendly and made for parents booking a birthday and teenagers booking a session. The feeling is a bounce: playful, physical and a little cheeky.

## Colors

Six colours, all flat; the bands do the talking.

- **Primary (#E2130F):** large red type on cream and yellow bands, buttons, the red bands (the bed under the first screen, rules, contact), the red ball and the question mark.
- **Secondary (#FFD750):** yellow stickers, the yellow bands and the Glow Night highlight.
- **Tertiary (#F4A804):** amber for the dashed party route and as a step in the timetable's colour run.
- **Surface (#F5E3CD):** the cream page background and the footer.
- **On-surface (#1B1B1B):** body text, thick rules, the black league band and the dark photo shade.
- **Outline white (#FFFFFF):** outlines on big headings, photo frames, ticket cards, rule cards and button borders.

Text on red and black bands is white or cream; text on cream and yellow is the near-black. Red type is used only large.

## Typography

Three families, each with one job.

- **Bricolage Grotesque** at weight 800, condensed (font-stretch 75%) and optical size 96. Uppercase, line height under 0.9, no tracking on headings. It sets every heading, the buttons and the pass prices. The opening word, zone names, and the landing and prices titles are red with a 0.05em white stroke painted behind the fill, so the letters look cut out; titles on dark or red bands are cream, white or yellow without a stroke.
- **Playpen Sans** at 800: rounded and hand-drawn. Used for the wordmark and the sticker pills, which are sentence case.
- **Rethink Sans** (400 to 700) for body text, times and labels. Labels are 15px bold with 0.02em tracking.

Section titles scale from about 52px on a phone to between 118px and 168px on wide screens; the opening word scales to fill the width.

## Layout

Content sits in a centred 1440px wrapper with a gutter of 16px to 56px. The page is a stack of full-width bands, each with 96px to 170px of vertical padding and a wavy SVG edge on top, coloured to match its band. Inside, layouts are two-column splits (5 to 7 or 4 to 8), a zigzag of discs and text for the zones, a winding dashed route for parties, and a five-pass row. At about 900px and below the splits become one column; the party route turns into a vertical dashed line; prices go to three columns at 1100px and one at 700px; the nav hides on scroll down.

## Elevation & Depth

Depth is a hard, offset shadow rather than a blur: 0 6px 0 in the near-black at 22% opacity, under pills, tickets, frames and discs. Layers overlap on purpose: the red bed rises over the held first screen and three footer discs overlap the wordmark. The Glow Night ticket adds a 5px inset yellow ring and a soft yellow glow. Photo bands use a dark gradient shade for legibility.

## Shapes

Round and soft. Buttons, badges and the nav controls are full pills (999px); photos in the zones and footer are circles with a 6px white border; frames and tickets have 22px corners; rule cards 30px; form fields 12px. Elements are tilted: frames, rule cards and stickers rotate between 2 and 12 degrees. Tickets have a dashed tear line (3px) between photo and text; the prices have a dashed line under the name. Wavy SVG edges replace straight section borders.

## Motion

The page loads no animation library. Scroll scenes are CSS scroll-driven animations (`animation-timeline: view()` and named view timelines), written per section in `<style data-8b-part="scene:...">` blocks. A small inline motion kit at the end of the body measures distances into CSS variables, adds `is-in` to `data-8b-motion` elements as they arrive, splits the footer wordmark into letters, drives the scenes that follow a path (the zone discs, the party ball, the question mark) from scroll progress, pauses endless loops off screen, and smooths the mouse wheel (fine pointers only; touch scrolls natively). The scroll motion styles sit in the `<style data-8b-part="motion">` block and the per-section `scene:...` blocks, with a media query and an `@supports` check, so they apply only when the visitor has no reduced-motion preference, scripting is on and the browser supports `animation-timeline`; the inline script (`data-8b-part="8b"`) checks the same conditions before it runs. The one motion idea is squash and spring: things fall, flatten, and bounce back with overshoot.

- **Opening:** on load (CSS keyframes) the title lands with a squash, the photo pops in, then bobs in a loop; stickers slap on and wobble. The stage is CSS sticky, and the red bed scrolls up over it: the jumper drops on the bed's edge, which sags like a trampoline, then flings them off in a full spin while the word squashes and rebounds and the stickers fly away; three photo cards deal out of the middle.
- **Wavy edges:** each edge twangs once as it comes into view.
- **Zones:** each round photo hops along an arc from the one above and squashes on landing.
- **Airtime:** the photo frame is CSS sticky and zooms out from 1.3 while the two heading lines rise at different speeds.
- **Sessions:** the band's ground colour runs yellow, amber, red, black as you scroll, the title turns cream, and the Glow Night ticket lights up.
- **Parties:** a red ball hops along the dashed route, drawing a red trail, and each photo bumps on landing; below 900px the ball runs down a dashed line on the left.
- **League:** rows slide from last week's order into this week's. The offsets are CSS keyframes per row position; the motion does not read `data-week`, so rewrite the offsets when the order changes.
- **Prices:** above 700px the passes start fanned from the middle like cards and deal out; on phones each pass slides down off the one above.
- **FAQ:** a red question mark hops from question to question.
- **Footer:** the wordmark falls in letter by letter; three discs bounce into place.
- Headings and stickers hop or slap in once, from 88% down the screen.

With reduced motion, and in browsers without CSS scroll-driven animations (older browsers), the motion style block does not apply and the script does not run: the smooth wheel, the edge twangs, the hops and stickers and all scroll scenes are off, scrolling is the browser's own, and every section shows its finished layout. The first screen still holds while the red bed covers it, the airtime photo still holds without zooming, and the party route shows its dashed line without the ball. The opening's load-in, the photo's bob and the hover bounces are CSS under `prefers-reduced-motion: no-preference`, so they still play in older browsers and stop with reduced motion. If a scene's script throws, the kit logs an error and switches off that scene's styles, so only its section stays static.

## Components

- **button-primary:** red pill with a 3px white border and the hard shadow, 56px tall. On hover it turns near-black and does a squash-and-rebound.
- **button-light:** the same pill in white with red text, turning yellow on hover; used on red bands.
- **button-outline:** the 48px Menu button, cream with a 2px dark border and a 21px label, turning yellow on hover.
- **badge-yellow, badge-red:** rotated sticker pills with a 3px white border.
- **card-ticket:** white, 22px corners, hard shadow; used for sessions, passes, league rows and the contact form.
- **input-field:** white, 2px dark border, 12px corners, 17px text, red focus outline.
- Text links have a 2px underline that becomes a wavy underline on hover.

## Do's and Don'ts

- Do keep the red and white outline on the biggest headings.
- Do start every band with a wavy edge in that band's colour.
- Do keep headings uppercase, condensed and tightly leaded.
- Do tilt stickers, frames and cards a few degrees.
- Do keep the hard offset shadow and the white borders.
- Do build new motion as CSS scroll-driven animations inside the `data-8b-part="motion"` or the section's `scene:...` style block, with the inline kit for measurements; keep that block, the `data-8b-part="8b"` script, `data-8b-section` and `data-8b-motion`.
- Don't add decorative gradients, blurred shadows or thin hairlines; the only exceptions are the dark photo shade and the Glow Night glow.
- Don't straighten corners or add sharp rectangles.
- Don't add a fourth typeface or lowercase display type.
- Don't use red for body text; keep it for large type and buttons.
- Don't add GSAP, Lenis or any other animation library.
