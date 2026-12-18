# Create DESIGN.md — Validate and Report

## 5. Validate

Run structural linting:

```bash
npx @google/design.md lint DESIGN.md
```

Then run one compatibility export using the target selected above:

```bash
npx @google/design.md export --format <format> DESIGN.md
```

Inspect the output. Every populated frontmatter category supported by the target must emit its corresponding token category; an empty or missing category is a schema failure even when the command exits successfully. Rewrite the frontmatter and rerun validation until the category is emitted, unless the target genuinely cannot represent it. Do not report success while any populated category is missing from the export. Do not return the document while lint or export fails. Do not remove supported design information solely to satisfy an exporter limitation; report that limitation instead. Do not create or retain exported files.

For `css-tailwind`, verify these output families: `colors` → `--color-*`, `typography.<name>.fontFamily` → `--font-*`, `typography.<name>.fontSize` → `--text-*`, `rounded` → `--radius-*`, and `spacing` → `--spacing-*`. Typography entries are named scales; put `fontFamily`, `fontSize`, and `lineHeight` inside each scale, never under arbitrary source nesting such as `font-family`. If `typography` is populated but the export contains neither `--font-*` nor `--text-*`, the document is invalid and must be rewritten before reporting.

When updating an existing document, preserve its original contents temporarily and run:

```bash
npx @google/design.md diff <previous-file> DESIGN.md
```

Restore any removed accepted decision unless current governing evidence or the user explicitly replaces it.

## 6. Report

Return:

- mode and audited product or URL
- created or updated `DESIGN.md`
- governing sources used
- conflicts or unsupported areas omitted from the document
- final lint and export results

In URL mode, label the output as a reconstructed draft.
