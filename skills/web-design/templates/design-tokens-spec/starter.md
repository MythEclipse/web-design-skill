---
version: alpha
name: Fieldwork
description: Warm paper ground, crisp ink hierarchy, one terracotta action, and tabular mono labels.
colors:
  ground: "#F7F5F0"
  surface: "#FFFFFF"
  primary: "#181815"
  secondary: "#57534E"
  accent: "#B43E22"
  accent-hover: "#8F2F18"
  border: "#DDD8CE"
  on-accent: "#FFFFFF"
  on-primary: "#F7F5F0"
typography:
  h1:
    fontFamily: Instrument Sans
    fontSize: 3rem
    fontWeight: 700
    lineHeight: 1.05
    letterSpacing: "-0.03em"
  h2:
    fontFamily: Instrument Sans
    fontSize: 2rem
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: "-0.02em"
  quote:
    fontFamily: Source Serif 4
    fontSize: 1.375rem
    fontWeight: 400
    lineHeight: 1.4
  body-md:
    fontFamily: Instrument Sans
    fontSize: 1rem
    fontWeight: 400
    lineHeight: 1.55
  label-caps:
    fontFamily: JetBrains Mono
    fontSize: 0.75rem
    fontWeight: 500
    letterSpacing: "0.08em"
rounded:
  sm: 4px
  md: 8px
  lg: 14px
  full: 9999px
spacing:
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 48px
components:
  button-primary:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.on-accent}"
    rounded: "{rounded.sm}"
    padding: 12px
  button-primary-hover:
    backgroundColor: "{colors.accent-hover}"
    textColor: "{colors.on-accent}"
  card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.primary}"
    rounded: "{rounded.md}"
    padding: 24px
---

## Overview

Warm, quiet, and readable: an editorial starter palette built to avoid default
Inter + generic blue SaaS styling while passing WCAG AA/AAA contrast out of the
box. Replace every font, color, and rationale to fit the actual project brief.

## Colors

- **Ground (`{colors.ground}`):** Warm paper page background.
- **Surface (`{colors.surface}`):** Elevated cards, forms, and dialogs.
- **Primary (`{colors.primary}`):** Core text and headlines (16.33:1 on ground).
- **Secondary (`{colors.secondary}`):** Supporting metadata and borders (7.0:1 on ground).
- **Accent (`{colors.accent}`):** Sole action driver — primary buttons, focus rings, active markers (5.75:1 with white text).

## Typography

**Instrument Sans** for headings and body, **Source Serif 4** for pull quotes
and editorial callouts, and **JetBrains Mono** for uppercase metadata labels
and tabular numbers. Tight negative tracking on display sizes; neutral tracking
on body prose.

## Layout

4px spacing baseline. Use `md` (16px) for intra-component gaps, `lg` (24px) for
inter-component gaps, and `xl` (48px) for section breaks. Prefer hairline rules
and surface shifts over heavy drop shadows.

## Shapes

Restrained radii: `sm` (4px) on buttons and inputs, `md` (8px) on cards, `full`
only for pills and avatars.

## Components

- `button-primary` is the single high-emphasis action per viewport.
- `card` uses a 1px `{colors.border}` rule on `{colors.surface}` instead of soft shadows.

## Do's and Don'ts

- **Do** use token references (`{colors.primary}`) instead of literal hex in component definitions.
- **Do** replace this starter palette with colors derived from the real brief.
- **Don't** nest component variants — `button-primary-hover` is a sibling key, not a child.
