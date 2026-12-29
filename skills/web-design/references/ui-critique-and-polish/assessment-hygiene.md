# Running A/B assessments without losing the result

Critique and audit split into a design review (A) and a detector-plus-browser pass (B), each delegated so neither contaminates the other. These are the failure modes that eat a run, and the fixes.

## Give the target an address the children cannot confuse

- **Stand up a local target before dispatching.** A dev server plus a small mock API renders real data, the signed-in state, and error states with no database and no production access. Node `http` server on a spare port returning the shapes the UI expects, with `access-control-allow-origin` echoing the request origin and `access-control-allow-credentials: true`, then run the bundler with `VITE_API_URL=http://127.0.0.1:<port>` so the app calls it cross-origin.
- **Name the exact URL in every child's context and forbid the alternatives**: work only against `http://127.0.0.1:<port>`, never the deployed domain, never the internet. Children read repo docs, deploy notes, and git remotes, and will otherwise assess production while you are reviewing an uncommitted worktree — the report then describes code that is not the code under review.
- **Forbid process control**: "do not start, stop, kill, or restart any server". A child that clears a busy port with `pkill -f vite` takes down the parent's dev server mid-run, and the parent's next measurement fails for reasons that look like a page bug.
- **Prove the fixture that answered is the one you just wrote.** A background start reports success even when the bind failed, so a mock from an earlier run can keep serving the port while the new one exits silently — the page then renders old data and you debug the component instead of the fixture. Fetch one field only the new fixture returns, or check the port was free before launching, and never treat `200 OK` as proof of freshness.

## Their final summary can describe a different task

- **Read the live transcript when a child's summary does not match its goal.** The completion summary field can come back carrying unrelated repo context while the real review sits in the transcript's assistant lines. The transcript path is returned with the dispatch; read it before concluding the child failed, and re-dispatch only if the transcript has no usable work either.
- **Transcripts truncate long messages** (`…(+3382 chars)`). When B's detector output is cut, re-run `detect --json --viewport <WxH> <url>` in the parent for the affected routes — permitted precisely because B's report was truncated or omitted rule names. Do not re-run it when B returned complete findings; that defeats the point of delegating.

## Verify A's checkable claims before publishing

- **Re-measure anything measurable in the parent.** Counts of `aria-current`, focus-ring styles, font loading, characters per rendered line, element sizes: measure them yourself before they reach the report. A design review reads source and render and can mistake harness artifacts for page defects.
- **The browser harness injects its own tab label into `document.title`.** A title emoji or prefix is not in the page unless the raw HTML has it — compare the file (or `git show HEAD:<path>`) against `document.title` before reporting it as a defect.
- **Publish false positives explicitly.** A short "false positives" section with the reason beats silently dropping them; the user otherwise cannot tell whether the finding was checked.

## Persist the snapshot from the workspace

- **Run `critique-storage slug|write|trend` from the app workspace** (the directory holding `.impeccable/`), and pass the slug it printed. Run from the repo root and `trend` returns `[]` even though snapshots exist.
- **Persist under the source slug you resolved.** A child that resolves its own URL slug leaves a second archive beside yours; state which one is canonical rather than letting two records imply two runs.
- **Persist after synthesis, not before.** The chat response is the deliverable; the snapshot is an archive of it.

## Killing servers without killing the call

- `pkill -f "<pattern>"` matches the shell that is running it, so the call dies with exit `-15` (SIGTERM) and the target survives. Kill by PID from `ss -ltnp | grep ':PORT'`, or bracket one character (`pkill -f "mock-api[.]mjs"`) so the pattern cannot match its own command line.

## Editing files that were only read in a terminal

- A re-read of an unchanged file returns a dedup stub with no `content` key, so a helper that does `read_file(path)["content"]` raises on the second pass. Inside scripted edit loops read with plain `open()` and write with `write_file`.
- A full overwrite is refused unless the file was read with `read_file` in this task; `cat`/`sed` in terminal does not satisfy that guard. A minified single-line file defeats the read too, because the read truncates. Back up with `cp`, remove the file, then write the replacement — the refusal is a guard against clobbering, not a dead end.

## Measure, do not look

- Extract computed styles and geometry with JS (`getComputedStyle`, `getBoundingClientRect`, `document.fonts.check`, `performance.getEntriesByType('resource')`) instead of relying on screenshots, and compute contrast ratios in a script. Report the numbers, and say plainly which checks were measured rather than seen.
- **Convert before you compare colours.** `getComputedStyle` returns whatever the author wrote, so a `color-mix()` or `oklch()` value comes back as `oklab(0.51 -0.05 0.07)` — a helper that scrapes digits out of the string then reads 0.51/0.05/0.07 as RGB and reports 20:1 on text that measures 5:1. If a ratio looks too good, the parser is wrong, not the design: convert to linear sRGB first, or compute the mix outside the browser.
- Sweep widths, not just the two you ship at: 320, 360, 390, 768, 1024, 1440, plus 200% text zoom. Absolute-positioned ornament and a nav pill that refuses to wrap are the usual overflow culprits, and they only appear at the widths nobody opens.
