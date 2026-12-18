---
version: alpha
name: "Print studio template by 8B"
description: "Two flat inks, ultramarine and fluorescent pink, with CSS halftone dots and rolling drums for a risograph studio, print shop or small press. Free HTML template by 8B, MIT."
colors:
  primary: "#11138d"
  secondary: "#ed008e"
  tertiary: "#07061f"
  neutral: "#f3f3fa"
typography:
  headline-display:
    fontFamily: Gabarito
    fontSize: 210px
    fontWeight: 900
    lineHeight: 0.86
    letterSpacing: -0.035em
  headline-lg:
    fontFamily: Gabarito
    fontSize: 84px
    fontWeight: 800
    lineHeight: 0.95
    letterSpacing: -0.025em
  headline-md:
    fontFamily: Gabarito
    fontSize: 28px
    fontWeight: 700
    lineHeight: 1.05
    letterSpacing: -0.01em
  body-lg:
    fontFamily: Rethink Sans
    fontSize: 24px
    fontWeight: 500
    lineHeight: 1.35
    letterSpacing: -0.005em
  body-md:
    fontFamily: Rethink Sans
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.55
    letterSpacing: 0em
  label-caps:
    fontFamily: Rethink Sans
    fontSize: 13px
    fontWeight: 600
    lineHeight: 1.3
    letterSpacing: 0.06em
  button:
    fontFamily: Rethink Sans
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1
    letterSpacing: 0.01em
  price:
    fontFamily: Gabarito
    fontSize: 24px
    fontWeight: 800
    lineHeight: 1.55
  wordmark:
    fontFamily: Gabarito
    fontSize: 27px
    fontWeight: 900
    lineHeight: 1.55
    letterSpacing: -0.03em
rounded:
  none: 0px
  full: 999px
spacing:
  gutter: 40px
  section-padding: 160px
  content-max: 1200px
  column-gap: 24px
  nav-height: 76px
  control-height: 52px
  halftone-cell: 14px
components:
  button-primary:
    backgroundColor: "{colors.secondary}"
    textColor: "{colors.tertiary}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    padding: "0 28px"
    height: "{spacing.control-height}"
  button-primary-hover:
    backgroundColor: "{colors.neutral}"
    textColor: "{colors.primary}"
  button-secondary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.neutral}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    padding: "0 28px"
    height: "{spacing.control-height}"
  nav-bar:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.neutral}"
    rounded: "{rounded.none}"
    height: "{spacing.nav-height}"
  ticket:
    backgroundColor: "{colors.neutral}"
    textColor: "{colors.primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.none}"
    padding: 40px
  input-field:
    backgroundColor: transparent
    textColor: "{colors.neutral}"
    rounded: "{rounded.none}"
    padding: "12px 16px"
    height: "{spacing.control-height}"
  choice-chip-checked:
    backgroundColor: "{colors.secondary}"
    textColor: "{colors.tertiary}"
    rounded: "{rounded.full}"
    padding: "0 20px 0 16px"
    height: 48px
  date-badge:
    backgroundColor: "{colors.secondary}"
    textColor: "{colors.tertiary}"
    rounded: "{rounded.full}"
    padding: "9px 14px"
---

## Overview

Dotdrum is a one-page site for a risograph studio, print shop or small press that sells runs by a calculator, its own editions and places on workshops. The one idea is two-colour overprint: the whole page is made from ultramarine, fluorescent pink and paper white, with halftone dots, registration marks, round drums and dotted trails drawn in CSS. Headings are heavy and enormous, labels are small caps, and everything looks printed rather than rendered. It is for artists, bands, galleries and anyone with a PDF and a deadline. Names, prices and dates in the demo are invented.

## Colors

Two inks and two neutrals. Section bands alternate between them down the page.

- **Primary (#11138d):** ultramarine. It is the page background of the opening, process, editions, quote and contact bands, the text on paper-white bands, and the second button colour.
- **Secondary (#ed008e):** fluorescent pink for the drums, halftone trails, the main button, the studio and questions bands, the process station numbers and the date badges.
- **Tertiary (#07061f):** near-black for text and button labels on pink, and for secondary text on paper white.
- **Neutral (#f3f3fa):** paper white for the inks, workshops and runs bands, the price ticket, the footer, and the text on blue.

Text on blue is paper white, text on paper is blue, text on pink is near-black. Pink also colours the first hero line on the blue opening. Where two plates overlap they multiply, so blue over pink goes dark, as it does in a real overprint.

## Typography

Two families with different jobs.

- **Gabarito** (weights 700 to 900) is the loud voice: the hero lines at weight 900, section headings at 800 with a line height under 1, client names and card titles at 700, prices at 800. Letter spacing is slightly negative.
- **Rethink Sans** (weights 400 to 700) is the quiet voice: body text at 16px to 18px, lead paragraphs at 19px to 24px weight 500, buttons at weight 700, and the small labels.
- **Labels** are 13px, weight 600, uppercase and tracked at 0.06em. This is the only uppercase on the page.
- The two hero lines and the footer wordmark are sized from their character count (`--len`), up to 210px and 380px, so each line fills the content width.

## Layout

A 1200px wrapper with a gutter of up to 40px and a 12-column grid with a 24px gap. Copy usually takes columns 1 to 5 and art or forms take 7 to 12. Sections are full-width bands with vertical padding of 88px to 160px, coloured blue, paper white or pink in turn. The editions are four lanes in a rack; the process is a sticky stage with a sheet beside a row of station cards; the runs are a ruled log with client names set large.

At 899px and below the grid becomes four columns with a 16px gap, every two-column block stacks, the nav collapses into a round icon button with a full-screen pink menu, and the editions show two lanes across.

## Elevation & Depth

There are no box shadows. Depth is made of print effects. The ink plates use multiply blending, so overlapping inks darken. Photos are duotones: grayscale at higher contrast, lightened onto blue and darkened by a pink layer. The only shadow-like device is a hard offset ghost, a text-shadow with no blur, in pink (or blue on pink bands) that sits 0.11em right and 0.06em down of a heading and slides into register. The price ticket has a scalloped, perforated top edge made by a mask.

## Shapes

Pills and discs are the main shapes: buttons, chips, date badges, station numbers and the round drums are 999px. Everything else is square, including fields, sheets, bands and photos. Fields have a 2px border and no fill. Halftone dots are radial-gradient grids with a cell of 9px to 14px, and dotted trails are a tapering circle mask repeated along a lane. Crosshair registration marks and the dots in links are drawn in CSS, not images.

## Motion

The page loads no animation library. Scroll scenes are CSS scroll-driven animations (`animation-timeline: view()` and named view timelines), written per section in `<style data-8b-part="scene:...">` blocks. A small inline motion kit at the end of the body measures distances into CSS variables, adds `is-in` to `data-8b-motion` elements as they arrive, pauses endless loops off screen, and smooths the mouse wheel (fine pointers only; touch scrolls natively). The scroll styles sit in the `<style data-8b-part="motion">` block and the per-section `scene:...` blocks, which apply only with no reduced-motion preference, scripting on and `@supports (animation-timeline: view()) and (order: sibling-index())` (Chrome and Edge 138, Safari 26.2, Firefox 159 or later); the `data-8b-part="8b"` script at the end of the body checks the same conditions before it runs. The one idea is the print run: drums roll and leave dotted trails, ghosts slide into register, and photos appear through growing halftone dots.

- **Opening:** on load (CSS keyframes) the headline lines wipe up, trails print, and the four drums drop in with a small overshoot, then bob up and down while the screen is visible. On scroll the drums roll onto the pink panel below, printing it band by band.
- **Inks:** the tilted blue and pink plates slide together into a 4 by 4 chart.
- **Process:** the stage sticks to the top (CSS `position: sticky`) and the five station cards slide sideways while the sheet takes a blue pass, then a pink pass that nudges into register.
- **Editions:** alternate lanes slide up and down like pistons into staggered places, printing dotted trails.
- **Workshops:** a pink drum rolls down beside the list and each date fills solid pink as it passes.
- **Runs:** client names drift left or right away from mid-screen, with a pink ghost that closes up as each reaches the centre.
- **Contact:** four drums drop down their lanes at staggered times.

Two effects are reused everywhere. **Register:** a heading's ghost starts offset and slides to zero as you scroll. **Screen:** photos and the ticket appear through a halftone mask whose dots grow over about 1.2 seconds. On hover, button circles expand in 0.55 seconds. With reduced motion, and in browsers without CSS scroll-driven animations (older browsers), the motion styles and script stay off: the smooth wheel, the ghosts, the halftone reveals and all scroll scenes are off, scrolling is the browser's own, the process steps read as a plain list and every section shows its finished layout. The opening's load-in and the drums' bob are CSS keyframes under `prefers-reduced-motion: no-preference`, so they still play in older browsers and stop with reduced motion. Hover effects remain in both cases. If a scene's script throws (for example when drum lanes and pink bands differ in number), the kit logs an error and switches off that scene's styles, so only its section stays static.

## Components

- **button-primary:** pink pill, near-black bold label, 52px high. On hover a paper-white circle grows from the bottom centre and the label turns blue.
- **button-secondary:** the blue pill used on the paper ticket; its hover circle is near-black.
- **nav-bar:** transparent over the opening, solid blue once you scroll 24px, 76px high (64px on phones), with a two-disc mark beside the wordmark; the links are weight 600 body text. It slides away on a downward scroll past 160px.
- **Text links:** weight 600 with a dotted underline made of dots that swell on hover.
- **ticket:** the paper-white price ticket with perforated top, listing format, copies, inks, paper, a total, a price per copy and working days.
- **input-field:** bare 52px box with a 2px outline and 18px weight 500 text; options appear as 48px pill chips with weight 600 labels that fill pink when checked.
- **date-badge:** a pink pill with a 14px bold label; until the drum passes it is an outline only.
- **station-number:** a 44px pink disc with a bold digit.

## Do's and Don'ts

- Do use only the two inks and paper white; near-black is for text on pink.
- Do keep the opening's drum lanes and pink bands equal in number (four each); the opening's scroll scene needs them to match.
- Do build new motion as CSS scroll-driven animations inside the `data-8b-part="motion"` or the section's `scene:...` style block, with the inline kit for measurements; keep the `data-8b-part="8b"` script, `data-8b-section` and `data-8b-motion`.
- Don't add GSAP, Lenis or any other animation library.
- Do keep Gabarito for headlines and Rethink Sans for text.
- Do draw dots, marks and trails in CSS.
- Do tint every new photo with the blue and pink duotone.
- Don't add a third accent colour, gradients between the inks, or soft drop shadows.
- Don't round fields, sheets or photos.
- Don't use uppercase beyond the small labels.
- Don't use stock icons or colour photos on the page.
- Do keep the Design: 8B footer link unless the site owner asks to remove it.
