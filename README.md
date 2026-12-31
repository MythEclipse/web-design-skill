# web-design-skill

A lean, universal [Agent Skill](https://agentskills.io) (**v6.1.0**, ~2.6 MB) for designing, building, reviewing, and rebuilding original, high-craft web UIs.

Works out of the box in **Claude Code, Codex, Antigravity, Cursor, Hermes**, and any tool supporting the `agentskills.io` format — zero platform-specific wrappers, zero compiled binaries, zero bloated media dumps.

## What's Inside

| Path | Contents |
|---|---|
| `skills/web-design/SKILL.md` | Core 6-step design method, craft floor, and routing table |
| `skills/web-design/references/*.md` | **12 cohesive, contradiction-free modules** (design process, anti-template layouts, `DESIGN.md` tokens & theming, motion & interaction, UI review & polish, UI rebuild, WCAG 2.2 accessibility, browser QA & CLS, SEO & architecture, patterns, examples catalog, reference design systems) |
| `skills/web-design/references/examples/` | **106** real-world 8B `DESIGN.md` studies (learn mechanisms, never clone verbatim) |
| `skills/web-design/templates/reference-design-systems/` | **54** real-world site CSS token studies |
| `skills/web-design/templates/design-tokens-spec/starter.md` | Starter `DESIGN.md` template |
| `skills/web-design/scripts/` | **6 portable CLI scripts**: `a11y_scanner.py`, `contrast_checker.py`, `audit-a11y.sh`, `deadcode-audit.py`, `with_server.py`, `fetch_example.py` |
| `skills/web-design/metadata.json` | Manifest with version & counts |
| `skills/web-design/THIRD_PARTY_NOTICES.md` | Upstream attributions and licenses |
| `scripts/verify.sh` | Strict repo verification (manifest, frontmatter, all internal links, catalogs, scripts, anti-bloat & binary guards) |

## Install

```bash
npx skills add MythEclipse/web-design-skill
```

Manual copy (pick your agent's skill directory):

```bash
cp -r skills/web-design ~/.agents/skills/web-design   # Universal / Codex / Antigravity
cp -r skills/web-design ~/.claude/skills/web-design   # Claude Code
cp -r skills/web-design ~/.hermes/skills/web-design   # Hermes
```

## Verify

```bash
bash scripts/verify.sh
```

## License

MIT — see [LICENSE](LICENSE) and [THIRD_PARTY_NOTICES.md](skills/web-design/THIRD_PARTY_NOTICES.md).
