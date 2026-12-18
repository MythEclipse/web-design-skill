---
name: create-design-md
description: "Use when writing a DESIGN.md spec for UI — creating or reconstructing a design-system spec in repository or URL mode, tracing evidence, writing schema-shaped frontmatter and Markdown, and linting/exporting with @google/design.md."
---
# Create DESIGN.md

Create a `DESIGN.md` for one product or coherent website. Record the design language that governs it, not every value that happens to exist.

## Routing table

| when / ask | load |
| --- | --- |
| Boundaries, choose repository vs URL mode, shared evidence pipeline | `references/create-design-md/mode-and-pipeline.md` |
| Step 2: trace the evidence (repository order, URL sampling, three-proof gate) | `references/create-design-md/trace-evidence.md` |
| Step 3: decide what belongs (schema shape, theme modes, URL YAML rules) | `references/create-design-md/decide-what-belongs.md` |
| Step 4: write the document (frontmatter, section order, delete list) | `references/create-design-md/write-document.md` |
| Step 5 validate (lint, export, diff), Step 6 report | `references/create-design-md/validate-and-report.md` |

## Always-on rules

- Modify only `DESIGN.md`. Do not change product source, dependencies, configuration, or generated files.
- Use the DESIGN.md format contract; do not invent a competing schema.
- Never return, display, or summarize a DESIGN.md draft before lint and export succeed.
- Use mappings, never sequences, for token groups; never emit scalar typography entries.
