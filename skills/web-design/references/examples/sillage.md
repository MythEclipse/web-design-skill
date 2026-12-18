---
version: alpha
name: "Creative agency template by 8B"
description: "Creative agency and production house website in black on white: hairline grid, extra-wide light capitals and offset black echoes. Free HTML template by 8B, MIT."
colors:
  primary: "#0b0b0b"
  secondary: "#676767"
  neutral: "#cfcfcf"
  surface: "#ffffff"
  on-surface: "#0b0b0b"
  rule-dark: "#2f2f2f"
  spare: "#9b9b9b"
typography:
  headline-display:
    fontFamily: Mozilla Headline
    fontSize: 96px
    fontWeight: 300
    lineHeight: 0.88
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Instrument Sans
    fontSize: 58px
    fontWeight: 700
    lineHeight: 0.96
    letterSpacing: -0.02em
  headline-md:
    fontFamily: Instrument Sans
    fontSize: 30px
    fontWeight: 500
    lineHeight: 1.14
    letterSpacing: -0.01em
  headline-sm:
    fontFamily: Instrument Sans
    fontSize: 23px
    fontWeight: 600
    lineHeight: 1.08
    letterSpacing: -0.005em
  body-md:
    fontFamily: Instrument Sans
    fontSize: 17px
    fontWeight: 400
    lineHeight: 1.5
  body-sm:
    fontFamily: Instrument Sans
    fontSize: 15px
    fontWeight: 400
    lineHeight: 1.45
  label-md:
    fontFamily: Instrument Sans
    fontSize: 12px
    fontWeight: 600
    lineHeight: 1.35
    letterSpacing: 0.035em
  button:
    fontFamily: Instrument Sans
    fontSize: 12px
    fontWeight: 600
    lineHeight: 1
    letterSpacing: 0.05em
  nav-link:
    fontFamily: Instrument Sans
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1
rounded:
  none: 0px
spacing:
  gutter: 32px
  section: 176px
  gap: 24px
  work-row-gap: 88px
  nav-height: 52px
  grid-columns: 12
components:
  button-primary:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
    padding: 16px 26px
    height: 52px
  button-secondary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.surface}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
    padding: 16px 26px
    height: 52px
  filter-chip:
    backgroundColor: transparent
    textColor: "{colors.on-surface}"
    rounded: "{rounded.none}"
    padding: 10px 32px
    height: 46px
  filter-chip-pressed:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.surface}"
  nav-bar:
    backgroundColor: transparent
    textColor: "{colors.on-surface}"
    typography: "{typography.nav-link}"
    height: 52px
  nav-bar-solid:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.surface}"
  work-card:
    backgroundColor: "{colors.neutral}"
    textColor: "{colors.on-surface}"
    typography: "{typography.headline-sm}"
    rounded: "{rounded.none}"
  spec-row:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.secondary}"
    typography: "{typography.body-sm}"
    padding: 13px 0
---

## Overview

Sillage is a creative agency and production house template. The demo studio sells campaigns, film and content for fashion, beauty and watchmaking houses. The design has one idea: type and image are cut and echoed. A giant extra-wide wordmark is sliced by a thin white line, with a black copy offset behind it, and the same offset shows up in buttons, links and photo plates. The page is a strict black-on-white grid with hairline rules, built for a studio that wants to look editorial and confident, with almost no colour of its own.

## Colors

Black, white and greys; all colour comes from the photographs.

- **Primary (#0b0b0b):** ink. Text, rules, button faces, the solid navigation bar, the dark services section and the offset blocks behind buttons.
- **Surface (#ffffff):** the page, button faces and the thin white line that cuts through each wordmark letter.
- **On-surface (#0b0b0b):** text on white; on the dark services section and the feature photo the text flips to white.
- **Secondary (#676767):** secondary text, such as captions, intros and spec values.
- **Neutral (#cfcfcf):** light hairlines, the grey plate behind each work photo and the soft echo behind client names.
- **Rule-dark (#2f2f2f):** hairlines and the portrait background in the dark services section.
- **Spare (#9b9b9b):** a light grey for small text on dark, defined in the variables but not used by the demo.

Keep the page monochrome. Photographs bring the colour.

## Typography

**Mozilla Headline** at weight 300 and extra-wide stretch (125%) is the voice of the brand: the wordmark, the four manifesto lines, the feature title, the client names, the step numbers and the large contact email. It is always uppercase and is sized to fill its box, with a font size calculated from the container width divided by the number of letters. The default size is 96px and the wordmark has a line height of 0.8 and no tracking. **Instrument Sans** (400 to 700) carries everything else: section headings at 700 up to 58px, uppercase and tight; lead lines at 500 up to 30px; row titles at 600 from 19px to 23px; 17px body at 400; 15px secondary text in grey; labels and buttons at 12px, weight 600, uppercase with 0.035em to 0.05em tracking. Sizes use `clamp()`, so tokens give the desktop maximum.

## Layout

A 12-column grid with a 24px gap and a page gutter of 16px to 32px. Sections breathe with 88px to 176px of vertical padding. The first screen is a three-row grid: the wordmark, an info line under a hairline, and a photo that fills the rest of the screen height. Work cards span four columns; every eighth card spans eight columns and some are pushed down, so the grid is uneven. The filter bar is a row of ruled cells that sticks under the 52px navigation on screens 900px and wider. Text columns sit in grid columns 1 to 7 and 9 to 12.

Below 900px the filter bar becomes two columns, work cards take the full width and the feature title wraps. At 860px and below the navigation collapses into a full-screen black menu, and grids drop to two columns or one.

## Elevation & Depth

There are no soft or blurred shadows. Depth is made from hard offsets and layers: a solid black block slides out behind a button, the wordmark carries a black copy offset to the lower left, client names and links gain a flat offset echo, and each work photo has a black and a grey plate behind it. The services section turns the page black. The only gradient is the dark scrim over the lower part of the feature photo, which keeps the white title readable.

## Shapes

Every corner is square: buttons, filter cells, photos and frames. Structure is drawn with 1px hairlines in black or light grey, and portraits and project photos are plain rectangles in 4:5 or 16:10 crops. There are no icons, circles or pills; the only drawn shape is the thin white cut through each wordmark letter.

## Motion

The page uses no animation library and no script from a CDN: the scroll scenes are CSS scroll-driven animations, and a small inline motion kit measures the page, starts the entrances and smooths mouse and trackpad scrolling. A gate script in the head turns the motion on only where the browser supports scroll-driven animations and the visitor has not asked for reduced motion. Elements opt in with `data-8b-motion` (rise, trail, rule, cut). The one idea is the echo: things arrive trailing a faint copy of themselves, then settle.

- **Hero:** on load the wordmark letters rise one after another, the photo settles from a slight zoom and then drifts slowly, and the black copies sway behind the letters. Scrolling away, the wordmark splits, its letters sliding off both sides with long streaks while the photo pushes in.
- **Headings:** seven section headings slide in from the left and a faint trailing echo fades as they settle. Paragraphs rise from a slit.
- **Manifesto:** four wide lines close in from alternating sides as the wordmark above opens.
- **Works:** a black and a grey plate fan out behind each photo and fold flat under it as it reaches mid-screen.
- **Feature:** the stage grows from a centre column to full screen, holds, and the title slides in from the right.
- **Clients:** names run sideways in a loop and pause on hover or focus.
- **Services:** the row crossing the middle of the screen comes up to full white, and the portrait pushes in.
- **Method:** the section holds while the four steps travel sideways as a storyboard.
- **Studio:** the photo opens from a thin slit; spec rows wipe in from the left.
- **Crew:** six portraits deal out from a tilted pile.
- **Footer:** the wordmark letters close in from both sides until the mark is whole.

With reduced motion, or in a browser without scroll-driven animations, the page shows its finished static layout with ordinary scrolling: client names wrap as a still wall and the method steps form a grid. Without that support but with motion allowed, the hero's load-in, drift and sway still play. Hover effects work in every case.

## Components

- **Button primary:** white face, 1px black border, black label, 52px high. On hover the black block behind it slides 6px left and down.
- **Button secondary:** the inverse, a black face with white border and label, used over dark photography.
- **Filter chip:** a ruled cell with an uppercase label; the pressed one fills black with a white label. Non-matching projects fade to grey.
- **Nav bar:** transparent over the first screen, solid black with white text after a short scroll. Links are uppercase Instrument Sans.
- **Work card:** a 4:5 photo on a grey plate, a small uppercase category label and a short uppercase title.
- **Spec row:** a hairline above, a label on the left and a grey value on the right.

## Do's and Don'ts

- Do keep it black, white and grey; let photographs carry the colour.
- Do keep every heading and label uppercase.
- Do use 1px hairlines for structure, not boxes or fills.
- Do echo with hard offsets: the black block behind a button, the trailing shadow on a heading.
- Don't round any corner or add pills, circles or icon sets.
- Don't use blurred drop shadows, glass or coloured gradients.
- Don't add a third typeface; the extra-wide face is for the wordmark and display lines only.
- Don't centre-align body text; keep it on the grid columns.
