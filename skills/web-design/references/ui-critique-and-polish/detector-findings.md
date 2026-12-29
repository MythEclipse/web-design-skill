# Clearing detector findings

The detector is deterministic: the same finding names come back until the mechanism behind them changes. This is the finding → mechanism → fix table, plus the scan rules that decide whether a finding is even real.

## Which scan to run

- **Source scan** for code-level rules: `detect --json <component/route files> index.html`. Pass only files that render markup. **Never pass a pure-CSS file**: the token block and the size ramp read as violations when they are the contract itself, and the noise buries the real findings.
- **Rendered scan** for anything that depends on layout or computed colour: `detect --json --viewport <WxH> <url>`, one URL per route. A route returning `[]` is evidence; keep the per-route counts in the report so "clean" is a measurement, not a claim.
- **Run the rendered scan once per theme.** Findings are read off the live page, so `cream-palette` and placeholder `low-contrast` appear only while the light theme is active, and the dark-theme run reports a clean page that is not clean.
- **Re-run both scans after the fix pass.** The count is the acceptance criterion: state the before → after numbers.

## Finding → fix

| Finding | What it actually measures | Fix that clears it |
|---|---|---|
| `design-system-font-size` (advisory, ×N) | Every rendered size not on the documented ramp | Collapse ad-hoc sizes onto the ramp and update DESIGN.md + sidecar in the same pass. Widening the document to match the code is the failure mode. |
| `straggler` (advisory) | A last line holding one word | `text-wrap: pretty` on `p, li`. One rule clears every orphan at every width; hand-tuning prose per breakpoint does not survive the next copy edit. |
| `line-length` | Characters per rendered line, not the CSS `ch` value | `ch` lies for proportional fonts: 66ch rendered ≈ 88 characters in Inter. To land near 70 characters set the measure near 56ch, then verify by measuring a rendered line's pixel width against the font size. |
| `cream-palette` | Hue and saturation of the page background | A warm off-white is the reflex "tasteful" surface. Cool the paper toward the brand's own family (a green- or blue-cast neutral) instead of arguing with the rule; if the brief pins cream, keep it and log the exception. |
| `low-contrast` on a placeholder | The user-agent placeholder grey, which no token controls | Add `::placeholder { color: <quiet ink token>; opacity: 1 }`. Inheriting the UA colour fails in exactly one theme, so it survives a dark-only audit. |
| `dark-glow` | A coloured `box-shadow` on a dark ground | Either drop it (zero shadows, depth from tone plus hairline) or justify it as the single documented exception. A glow whose subject was removed is dead weight — delete the token too. |
| `italic-serif-display` | Any large italic serif headline | Read the advice, then check the composition: if the italic is one phrase inside a roman headline it is a style note, not a defect; if it is the primary face, either set it roman or move the serif off the headline. Keep it only as a recorded exception, never as an unmentioned leftover. |

## Exceptions are recorded, not silently kept

A finding you decide not to fix goes in the report with the reason and the owner's decision behind it. The next run's diff then shows a deliberate 2 findings instead of an unexplained 2, and a future agent does not "fix" a committed design choice.

## A finding can also be a false positive

Check the source before acting: a value injected by the browser harness (page title, scroll position, device pixel ratio) reports against the page but is not in the file. Compare `git show HEAD:<path>` with the rendered value before touching code.
