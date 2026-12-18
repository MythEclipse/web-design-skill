---
name: writing-guidelines
description: Review docs/prose for Writing Guidelines compliance. Use when asked to "review my docs", "check writing style", "audit prose", "review docs voice and tone", or "check this page against the writing handbook".
metadata:
  author: vercel
  version: "1.0.0"
  argument-hint: <file-or-pattern>
---

# Writing Guidelines

Review files for compliance with Writing Guidelines.

## How It Works

1. Read the bundled guidelines at [references/command.md](references/command.md)
2. Read the specified files (or prompt user for files/pattern)
3. Check against all rules in the guidelines
4. Output findings in the terse `file:line` format

## Guidelines Source

The rules are bundled with this skill in the [references/command.md](references/command.md) file. Read that file before each review. Do not fetch rules from the network.

The snapshot is pinned to a specific upstream commit:

Source: https://github.com/vercel-labs/writing-guidelines/blob/main/command.md

SHA-256: `fb638d7821bb4472e4492aedcfb51f2636c7d31d34ff9f01cca5bcdce9b1841f`

## Quick rule summary (the full list is in references/command.md)

- Every page has a plan (overview, goal, audience, content plan, open questions) referenced or linked
- Declare the content type: Tutorial, How-to, Reference, Conceptual, Troubleshooting, or Landing; a page does one job, not three
- Title is user-shaped (the user's question), not feature-shaped; goal is verb-driven (configure, explain, debug)
- Active voice; direct address `you`, never `the user`; imperative for steps ("Click **Add Project**")
- Sentences under 20 words; contractions encouraged; present tense; limit `we` to deliberate company actions; no rhetorical questions
- Banned words: `easy`, `simple`, `quick`, `very`, `just`, `really` — replace with concrete description
- Cut filler: every sentence says one new thing; name the subject, the action and the consequence; no metaphors
- Code samples must run as written; show the expected output; link to reference for every option you mention
- Second-read test: read each sentence once at speech pace; if you re-read to parse it, rewrite it

## Usage

When a user provides a file or pattern argument:
1. Read [references/command.md](references/command.md)
2. Read the specified files
3. Apply all rules from the guidelines
4. Output findings using the format specified in the guidelines

If no files specified, ask the user which files to review.
