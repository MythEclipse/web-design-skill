---
name: img2threejs
description: "Rebuild a reference image as a procedural Three.js model."
license: Apache-2.0
version: 2.0.0
---
# img2threejs — Image to procedural Three.js

Rebuild the object visible in a reference image as a **code-only** procedural Three.js model,
gated by a staged sculpting pipeline and an AI-vision self-correction loop. This is
reconstruction-by-code, **not** photogrammetry, mesh extraction, or downloaded art packs. That
promise governs how the model is *built* — it says nothing about which file formats it can
subsequently be *exported* to; an explicitly-selected emission target (`--target <kind>`) is a
terminal, whole-artifact transform of the already-built model, verified to its own stated limit,
never a second way to build one.

Agent-agnostic: works under Claude Code, Codex, or OpenCode. Wherever this doc says "agent
vision" or "agent browser tool", use whatever the host provides — native image reading, a
browser MCP (playwright/chrome-devtools), the project preview, or a user-supplied screenshot.

This file is the always-loaded router: it holds the order of operations and every hard rule as one
line. The full contract behind each rule lives in the `grimoire/` or `docs/` file that rule names —
read the named file at the moment you reach that stage, not before.

## Routing table

| Ask / when | Load |
|---|---|
| Shared checkout, when to use, core promise, mandatory local state gate, required inputs | `references/img2threejs/intake-and-state.md` |
| The loop steps 1–5: image analysis, local spec search, domain intake, pre-spec assessment, spec authoring, material evidence, validation | `references/img2threejs/loop-intake-to-spec.md` |
| The loop steps 6–12: locked build passes, render + off-axis gates, deterministic gates, review, sync, completion | `references/img2threejs/loop-build-and-review.md` |
| GLB-mediated v2 render-fidelity track (1.5 alpha) | `references/img2threejs/glb-render-fidelity.md` |
| Gates (do not skip), self-correction, transparency, left/right, hair | `references/img2threejs/gates-and-self-correction.md` |
| Domain plugins, img2 harness, forge runtime contracts, implementation rules, output | `references/img2threejs/domain-plugins-and-implementation.md` |
| Historical lab note: three intake steps expressed as plugin rows (`lab/pipeline-as-data`, v1.5.1) — background only, not part of the v2 contract | `references/img2threejs/LAB-FINDINGS.md` |

## Non-negotiables

- **Run `python3 references/img2threejs/forge/next.py --state .img2threejs/state.json [<spec>]` first**, at every start, resume, and before every correction iteration. Obey a hard stop; never continue from memory.
- Sculpt from a photo, in order — never one-shot a mesh. State explicitly when output is approximate/stylized/low-poly.
- Never let a script *score* visuals — that is the agent's job. Scripts do enforcement; agent vision does judgment.
- Before any visual review or `continue` decision, MUST read `references/img2threejs/grimoire/review/gates_reference.md` and `references/img2threejs/grimoire/review/self_correction.md` completely.
- Report what changed each pass with evidence; never claim "done" when only "improved".
- A passing gate is not proof of 3D realism.
