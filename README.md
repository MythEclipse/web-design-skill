# web-design-skill

An [Agent Skill](https://agentskills.io) for designing, building, auditing, and shipping web
UIs. All guidance is unpacked into **brand-free, purpose-named modules** with zero nested
`third-party/` silos:

1. **A design method** distilled from 106 real-world sites (<https://8b.com/templates/>,
   MIT, source-readable): decide type, colour, layout, one motion idea, section order, and
   facts *before* writing code. All 106 `DESIGN.md` studies ship in
   `skills/web-design/references/examples/` as **code & craft study examples to learn
   mechanisms from** — never monotonous templates to clone verbatim.
2. **35 purpose-named reference modules** covering visual direction, UI critique/polish,
   design systems & tokens, light/dark theming, accessibility, SEO metadata, performance,
   browser QA, Playwright testing, frameworks (React, Next.js, Vue/Nuxt, Vite, Angular,
   Leptos), headless UI, motion craft, motion graphics/video, generative art, canvas text
   layout, and procedural 3D.

## What's inside

| path | contents |
|---|---|
| `skills/web-design/SKILL.md` | design method + routing table for all 35 purpose-named modules & 5 core docs |
| `skills/web-design/references/<name>.md` | 35 purpose-named modules (visual-direction, ui-critique-and-polish, ui-rebuild, accessibility, browser-qa, playwright-testing, react, nextjs, vue-nuxt, motion-graphics-video, visual-techniques, …) |
| `skills/web-design/references/examples/` | 106 full 8B `DESIGN.md` studies |
| `skills/web-design/scripts/<name>/` | bundled scripts & polish engine (`ui-polish-engine`, `accessibility`, `browser-qa`, `ui-rebuild`, `motion-graphics-video`, `p5js-generative-art`, `image-to-3d-procedural`) |
| `skills/web-design/templates/<name>/` | bundled templates (`reference-design-systems`, `design-tokens-spec`, `nextjs`, `p5js-generative-art`, `canvas-text-layout`) |
| `skills/web-design/assets/<name>/` | bundled starter assets (`motion-graphics-video`, `image-to-3d-procedural`) |
| `skills/web-design/THIRD_PARTY_NOTICES.md` | upstream provenance and license texts |
| `skills/web-design/metadata.json` | version pins & counts |
| `scripts/verify.sh` | repo checks (manifest, links, frontmatter, catalog, script syntax, vision lockfile guards) |

## Install the skill

```bash
npx skills add MythEclipse/web-design-skill
```

Manual:

```bash
cp -r skills/web-design ~/.hermes/skills/web-design
```

## Verify

```bash
bash scripts/verify.sh
```

## License

MIT — see [LICENSE](LICENSE) and [THIRD_PARTY_NOTICES.md](skills/web-design/THIRD_PARTY_NOTICES.md).
