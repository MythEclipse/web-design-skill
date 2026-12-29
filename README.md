# web-design-skill

An [Agent Skill](https://agentskills.io) for designing, building and auditing web pages and
UIs. It has two layers:

1. **A design method** distilled from 106 one-page sites at <https://8b.com/templates/>
   (MIT, source-readable): decide type, colour, layout, one motion idea, section order and
   facts *before* writing code. Full `DESIGN.md` studies of all 106 templates ship in
   `skills/web-design/references/examples/`.
2. **The web-dev skills merged in from Hermes**: design process and critique, design
   tokens, accessibility and browser QA, platform guidance, frameworks (React, Next.js,
   Vue, Nuxt, Angular, Vite, Leptos, Astro, Tailwind) and motion/creative code (GSAP,
   p5.js, Three.js, Pretext).

## What's inside

| path | contents |
|---|---|
| `skills/web-design/SKILL.md` | design method + routing table for all merged skills |
| `skills/web-design/references/design-principles.md` | the six decisions, type/colour/layout rules, 16 AI-slop tells, pre-launch check |
| `skills/web-design/references/patterns.md` | what the 106 sites actually do: layout, section, type, colour, shape, component and motion patterns with counts and example slugs |
| `skills/web-design/references/libraries.md` | curated web libraries by job: version, license, gzip size, stars (verified 2026-12-18) |
| `skills/web-design/references/third-party/` | vendored third-party skills (13 packs, 3,700+ files): Anthropic frontend-design, Vercel agent-skills, Emil Kowalski skills, taste-skill, ui-ux-pro-max, jakubkrehel better-*, addyosmani, Gemini demolab, ibelick UI Skills, iart motion, mengto 117 technique cards + no-ai-design-slop, sleek-design-mobile-apps, extract-design-system |
| `skills/web-design/references/motion-patterns.md` | CSS scroll-driven motion recipes (no library) |
| `skills/web-design/references/architecture.md` | single-file page structure, `data-*` contract, inline kit |
| `skills/web-design/references/copy-and-prompting.md` | copy rules, brief / DESIGN.md / AGENTS.md / prompt templates |
| `skills/web-design/references/examples.md` | catalog of the 106 studies (slug, trade, design idea, typefaces) |
| `skills/web-design/references/examples/<slug>.md` | full DESIGN.md study per template |
| `skills/web-design/references/<name>.md` | one merged skill each (impeccable, claude-design, modern-web-guidance, nextjs, gsap, a11y-audit, …) |
| `skills/web-design/scripts/fetch_example.py` | download one 8B template's source + docs |
| `skills/web-design/scripts/<name>/` | bundled scripts of merged skills (impeccable engine, a11y scanner, p5js helpers, …) |
| `skills/web-design/templates/<name>/` | bundled templates (popular-web-designs, design-md, nextjs, p5js, pretext) |
| `skills/web-design/metadata.json` | version pins / sources |
| `scripts/verify.sh` | repo checks (manifest, links, frontmatter, catalog, script syntax) |

## Install the skill

```bash
npx skills add MythEclipse/web-design-skill
```

Manual:

```bash
cp -r skills/web-design ~/.hermes/skills/web-design
```

Or track this checkout instead of copying it:

```bash
ln -s "$PWD/skills/web-design" ~/.hermes/skills/web-design
```

## Fetch a template for study

```bash
python3 skills/web-design/scripts/fetch_example.py dillys ./dillys
```

Downloads `index.html`, `index.gsap.html`, `AGENTS.md`, `DESIGN.md`, `CREDITS.md`, `LICENSE`.

## Verify

```bash
bash scripts/verify.sh
```

The same script runs in CI on every push and pull request
(`.github/workflows/verify.yml`), so a green local run is what the check will see.

## Sources

- 8B templates: <https://8b.com/templates/> · <https://8b.com/templates/animated/> ·
  <https://8b.com/templates/not-ai-generated/> · <https://8b.com/templates/design-md/>
- Merged skills: Hermes skill tree (see the routing table in `SKILL.md`)

## License

MIT — see [LICENSE](LICENSE).
