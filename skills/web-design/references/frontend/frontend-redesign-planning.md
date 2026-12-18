
# Frontend redesign planning

Produce a redesign plan for an existing frontend — not a redesign. The deliverable
is a document the user approves before any code changes.

## When to Use

- "rembmodak design fe nya", "make the UI better", "redesign the dashboard",
  "the frontend looks generic/boring", "plan a UI refresh"
- Any request for a design/UX improvement plan on a codebase that already exists

**Not for:** building the redesign itself (that is normal implementation work),
or auditing a greenfield app with no history.

## 0. Language

Match the user's language. If they write in Indonesian, plan in Indonesian and
reply in Indonesian — keep technical nouns (file names, CSS properties, prop
names, tool commands) in English. Plans get read by the person who will approve
them, so they must be legible to that person.

## Step 1 — Mine history for what was already KILLED (do this first)

The single highest-value move. A codebase's redesign graveyard tells you exactly
which directions are poisoned, and those are the directions you would otherwise
propose because they sound good.

```bash
git log --all --oneline -i --grep="revert" --grep="redesign" --grep="design" | head -30
git log --all -i --oneline --grep="<metaphor name>"
```

Then grep the source for comments that *record* a rejection — these outrank any
spec document because they sit next to the code and were written by whoever
fixed it:

```
grep -rn -i "previous attempt\|was rejected\|do not replace\|shipped green" src/
```

**Rule: never propose a direction that has a revert in the log.** Reintroducing a
killed metaphor costs a full round of user trust and a revert, not a review
comment. Also check whether a *library* named in an old spec is still a
dependency — a spec asking for GSAP means nothing if GSAP was later deleted.

## Step 2 — Measure the declared-vs-consumed gap

This gap is the actual explanation for why the UI looks the way it does, and it
turns "I think this feels generic" into a number the user can act on. Run
`scripts/frontend/frontend-redesign-planning/deadcode-audit.py <project-root>` (bundled with this skill) or the
equivalent hand probes. Four diffs, all cheap:

| Diff | Answers |
|---|---|
| CSS classes declared vs referenced in components | How much of the design system is real |
| Vendored UI components vs imported | What vocabulary is available but unused |
| `dependencies` vs imported | What the bundle pays for and never uses |
| Backend procedures + WS event types vs consumed | What live data arrives and is discarded |

Read the reused comments around the dead code too — they are where the story of
the killed redesigns survives after the code is gone.

## Step 3 — Find the design gate before designing anything

Search for lint rules or config that constrain how CSS may be written. In
shadcn/oxlint projects this is usually an error-level rule set forbidding raw
hex, inline styles, restyling primitives, and arbitrary values. It dictates the
implementation shape: every new rule must become a token or named class in the
global stylesheet, never a one-off utility at the call site.

```bash
find . -name ".oxlintrc.json" -o -name ".eslintrc*" -o -name "biome.json" | grep -v node_modules
cat <the config>   # read the rule names and any per-pattern "allow" lists
```

## Step 4 — Check for a prior spec and verify it is still valid

If a design spec already exists, do not assume it is a blank slate. Check its
assumptions against the current tree: the build tool it names, the routes it
lists, the dependencies it uses. A spec written before a framework migration
will confidently describe a build command and file layout that no longer exist.
Say plainly which parts are stale.

## Step 5 — Verify each finding before it enters the plan

Every claim in the plan gets a `file:line` or a command output behind it. Audit
passes that routinely surface real defects — a `@keyframes` block declared twice
(the second silently wins), a utility class referenced in markup but never
defined (the feature it guards is dead), a token pair that misses WCAG AA.

```bash
# duplicate @keyframes — second definition silently wins
grep -o '@keyframes [a-z-]*' globals.css | sort | uniq -d
# defined-vs-referenced utility classes, both directions
python3 - <<'PY'
import re,glob
css=open("src/app/globals.css").read()
defined=set(re.findall(r'\.([a-z][a-z0-9-]*)\s*\{',css))
used=set()
for f in glob.glob("src/**/*.tsx",recursive=True):
    used|=set(re.findall(r'\b([a-z][a-z0-9-]{3,})\b',open(f).read()))
print("referenced but never defined:",sorted(used-defined))
PY
```

## Step 6 — Look at the running product

Load the live URL if there is one and screenshot it. The rendered pixels catch
what reading code cannot: content stretching with no max-width, charts collapsed
into slivers, type too small to read, a nav that hides destinations off-screen.

Verify the build baseline before writing the plan (`typecheck`, `lint`, `build`)
so the plan states a known-good starting point.

## Step 7 — Write the plan

Required sections, in this order:

1. **Why this plan exists** — the audit numbers, and the hard constraints with
   what killed them. Lead with evidence, not adjectives.
2. **Design thesis** — one direction, named, with the reasoning. State the
   accepted visual language and what the creative budget is spent on instead of
   atmosphere. Rejected options are named in the risks, not buried.
3. **Workstreams** — independently revertible, ordered by dependency. Each one
   carries: what it does, its risk, its verification step. The first workstream
   removes dead weight; later ones build into the corrected layout.
4. **Out of scope** — with the reason and the `file:line` that decided it.
5. **Delivery order + risk register** with a mitigation per risk.
6. **Measurable success criteria** — before/after numbers, not "looks better".
7. **Open questions for the user** — the decisions that change the work, such as
   how much to delete or whether a new persistent element is acceptable.
8. **Approval** — state plainly that nothing is implemented and the tree is clean.

Put the plan in the repo's own spec directory if one exists, following its
naming. Verify nothing but the document changed (`git status`).

## Pitfalls

- **Proposing a library the project deleted.** Old specs name tools that were
  later removed. Check `package.json` before naming any dependency.
- **Treating "unused" dependency greps as truth.** They produce false positives:
  packages imported by CSS rather than JS (`tailwindcss`, `tw-animate-css`), and
  packages replaced by a drop-in alias that is now imported instead (`clsx` +
  `tailwind-merge` → `cn`). Verify each candidate in the real import graph before
  proposing removal.
- **Designing against endpoints that do not exist.** Read the backend router and
  the client type layer. A plan whose panels need new API surface is an estimate,
  not a plan; either scope it to what exists or flag the backend work explicitly.
- **Treating an old spec as current.** See Step 4.
- **Calling the redesign done from reading code.** Whatever gets built is
  verified against the running product, not the source.
- **`execute_code` working directory drifts from the terminal session.** The
  kernel persists state across calls; `os.chdir(project_root)` explicitly rather
  than assuming it matches.
- **Every stat tile navigates nowhere.** Check that drill-down links have a
  target which actually reads the query parameter on mount. A link to a route
  that initialises its filter to a default is a dead link, and it is the usual
  state in an app that grew one filter at a time.
- **Over-designing the plan.** A plan that proposes a new navigation metaphor,
  a new animation library, or a second accent colour has ignored the thesis it
  just stated.
