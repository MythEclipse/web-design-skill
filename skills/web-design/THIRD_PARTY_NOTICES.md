# Third-Party Notices & Provenance

All external reference material is unpacked directly into purpose-named folders under
`skills/web-design/references/` (no `third-party/` silo remains). Upstream provenance
and licenses are preserved here for legal attribution.

---

## Original Third-Party Pack Index (pre-unpack)

# Third-party skills — what is integrated here and where the rules live

All the skills written by other people are copied into this folder in full; their rules are read from these local files, not from the network. This page is the index: what each pack contains, and which file to open for a given job. Provenance (source repo, commit, license) is kept at the bottom for attribution; each folder also carries its upstream LICENSE.

## Which pack for which job

| you need | open |
|---|---|
| one visual technique with code (dither background, gooey blob, scroll worlds, editorial layouts, marquee, liquid glass, no-AI-slop gate) | `mengto-web-design/<slug>/SKILL.md` — 117 technique cards + 9 under `ui/` |
| exact-value review pass: type, colour, motion, a11y, layout, icons, shadows, hit areas | `jakubkrehel-skills/better-*/SKILL.md` (typography, colors, motion, accessibility, layout, ui, interface, writing), `interface-review/`, `viewport-audit/` |
| animation decision framework + recipes (frequency gate, easing, duration, springs, interruption) | `emilkowalski-skill/emil-design-eng/SKILL.md`, `animate/SKILL.md`, `animate/RECIPES.md`, `choreograph/`, `review-animations/`, `improve-animations/`, `fix-layout-shift/`, `gestures/`, `pick-ui-library/`, `learn-taste/` |
| UI code review checklist (a11y, focus, forms, animation, typography, content, images) | `vercel-agent-skills/web-design-guidelines/SKILL.md` + `references/command.md` |
| React/Next performance (70 rules), composition, View Transitions | `vercel-agent-skills/react-best-practices/SKILL.md` + `rules/`, `composition-patterns/`, `react-view-transitions/SKILL.md` + `references/` |
| docs/prose review rules | `vercel-agent-skills/writing-guidelines/SKILL.md` + `references/command.md` |
| frontend visual direction, typography restraint, writing in design | `anthropic-frontend-design/SKILL.md` |
| Gemini-style frontend design (3-size body, hero-or-not, colour beyond beige) + parallax | `gemini-demolab/gemini-frontend-design.md`, `gemini-demolab/nano-banana-parallax/` |
| searchable UI/UX data: 89 styles (80 searchable, 51 active), 194 palettes, 74 font pairs, 141 UX guidelines, 105 icons, 23 stacks | `ui-ux-pro-max/SKILL.md`, `data/*.csv`, `scripts/search.py` |
| distinctive-direction library: palettes, directions, blocks, patterns, moves, sites + 43 references + scripts + demo HTML | `taste-skill/SKILL.md`, `library/*.json`, `references/`, `subskills/`, `scripts/`, `assets/` |
| production UI engineering, a11y audit script, perf patterns, DevTools testing | `addyosmani-agent-skills/frontend-ui-engineering/`, `accessibility-engineering/` (+ `scripts/audit-a11y.sh`), `performance-optimization/`, `browser-testing-with-devtools/` |
| taste extraction → refine; improve-ui; DESIGN.md reconstruction; device frames; filming/photographing software; canvases; session reels | `ibelick-skills/<name>/SKILL.md` |
| video/Remotion motion craft: animation principles, art direction, colour motion, shot composition, beat sync, logo animation, backgrounds | `iart-motion-skills/<name>/SKILL.md` |
| mobile screens via Sleek API (needs `SLEEK_API_KEY`) | `sleek-design-mobile-apps/SKILL.md` + `endpoints.md`, `designing.md`, `implementing.md`, `styling/`, `spec.json` |
| extract tokens from a live website | `extract-design-system/SKILL.md` (runs the in-page snippet, no CLI) |

## What each pack gives you (the integrated rules)

- **anthropic-frontend-design** — five "AI design cluster" tells (cream + serif + terracotta; near-black + acid green; broadsheet hairline; SaaS card kit; template chrome) and the plan → review against brief → build → critique pass. Strong on typography restraint and copy.
- **vercel-agent-skills** — the concrete review checklist (focus-visible, `transition: all`, curly quotes, `tabular-nums`, `min-w-0`, `autocomplete`, `text-wrap: balance`); 70 React/Next performance rules by impact (waterfalls, bundle, RSC, re-render, JS); composition patterns (compound components, lift state, no boolean prop proliferation, React 19 APIs); View Transitions pattern table (shared element → Suspense → list → state → route); writing rules (active voice, banned words easy/simple/quick/very/just/really, sentences under 20 words).
- **emilkowalski-skill** — animation decision framework: frequency gate (100+/day: never animate; keyboard-initiated actions never animate), purpose, ease-out on enter, `scale(0)` banned (start 0.95 + opacity), interruptibility, `transform-origin` from trigger, reduced-motion and hover gating ship with the animation, tokens not invented curves. Plus `pick-ui-library`, `learn-taste`, `review-animations`, `improve-animations`.
- **taste-skill** — reference library for "distinctive direction": `library/directions.json`, `palettes.json`, `patterns.json`, `moves.json`, `sites.json`, `stories.json`, `studied-moves.json`, `norms.json`; references on motion, effects, backgrounds, copy-tells, layouts, cards; runnable demo pages under `assets/`; 63 scripts.
- **ui-ux-pro-max** — searchable CSVs (`data/ux-guidelines.csv`, `styles.csv`, `colors.csv`, `typography.csv`, `motion.csv`, `charts.csv`, `ui-reasoning.csv`) and `scripts/search.py --domain <ux|style|color|typography|gsap|chart|stack>`.
- **jakubkrehel-skills (better-\*)** — the most exact review layer: outer radius = inner + padding, `oklch(0 0 0 / 0.1)` image outline, icon stroke 1.5px at 400 → 2.5px at 700, hit area 24×24 AA (44 touch / 40 desktop), `@media (hover: hover)`, `overscroll-behavior: contain`, focus ring 3:1, transitions not keyframes for reversible state, duration by size (tooltip 150ms → modal 350-450ms). Entry points: `better-interface/`, `interface-review/`, `viewport-audit/`.
- **addyosmani-agent-skills** — `frontend-ui-engineering` (production UI, WCAG, responsive), `accessibility-engineering` (+ `scripts/audit-a11y.sh`), `performance-optimization` (`references/optimization-patterns.md`, `references/shared/performance-checklist.md`), `browser-testing-with-devtools`.
- **gemini-demolab** — three-size body discipline (only h1 + wordmark exempt), ≤2 font families, no text <13px above the fold, sentence case for labels, ≤65ch prose, skip-the-hero rule for news/blogs/dashboards/docs, "explore colours beyond beige", verify the rendered page visually.
- **ibelick-skills** — taste extraction (`extract-taste` → a real-code taste canvas; `refine-taste`), `improve-ui` (audit → implementation plan, read-only), `create-design-md` (DESIGN.md reconstruction), `device-frames`, `filming-software`, `photographing-software`, `component-canvas`, `session-reels`, `create-canvas`, `ui-skills-root` (routing consolidated into top-level `SKILL.md`).
- **iart-motion-skills** — timing/easing vocabulary for motion design (`animation-principles`: emotional intent → visual narrative → physical weight, easing curves, 12 principles), `motion-art-direction`, `color-motion`, `shot-composition`, `beat-sync-editing`, `logo-animation`, `motion-background`, `remotion-video`, `after-effects`.
- **mengto-web-design** — 117 technique cards, each a self-contained recipe + demo for one effect (`dither-background` Bayer matrix, `gooey-blob-system` SVG filter blur + colormatrix, `build-threejs-scroll-worlds`, `scroll-scrubbed-*`, `progressive-blur`, `css-border-gradient`, `noise`/`paper` textures, `editorial-*` layouts, `build-awwwards-quality-sites` art-direction bar) and 9 `ui/` skills — `no-ai-design-slop` / `audit-ai-design-slop` (passive design gate + evidence-backed audit), liquid glass, segmented-field-menu. Open the one matching your pattern.
- **sleek-design-mobile-apps / extract-design-system** — API-driven screen design (OpenAPI spec bundled at `sleek-design-mobile-apps/spec.json`) and local token extraction from a live URL.

## Local-only rule

These packs are copied in whole. Where an upstream file told the agent to fetch rules or install a skill, the copy here carries the content inline: `modern-web-guidance` is 210 offline guides under `references/modern-web-guidance/`; `ui-sdk` docs are bundled flat at `references/ui-sdk/`; the Vercel review rules are `references/command.md` files; `extract-design-system` runs an in-page snippet instead of a CLI. Nothing in this folder asks the agent to download its own rules.

## Provenance (attribution only — the content is local)

| folder | upstream | commit (2026-12-18) | license |
|---|---|---|---|
| `anthropic-frontend-design/` | anthropics/skills `skills/frontend-design` | main @ 2026-12-17 | Apache-2.0 |
| `vercel-agent-skills/` | vercel-labs/agent-skills (web-design-guidelines, react-best-practices, composition-patterns, react-view-transitions, writing-guidelines) | main @ 2026-12-11 | MIT |
| `emilkowalski-skill/` | emilkowalski/skill (23 skills) | 82d613b (2026-12-17) | MIT |
| `taste-skill/` | leonxlnx/taste-skill `skills/taste-skill` (photos dir excluded: 65 MB) | bada7b7 (2026-12-17) | MIT |
| `ui-ux-pro-max/` | nextlevelbuilder/ui-ux-pro-max-skill | 33026f9 (2026-12-18) | MIT |
| `sleek-design-mobile-apps/` | sleekdotdesign/agent-skills `skills/design-mobile-apps` | main @ 2026-11-30 | MIT |
| `extract-design-system/` | arvindrk/extract-design-system | main @ 2026-09-05 | MIT |
| `jakubkrehel-skills/` | jakubkrehel/skills (17 skills, 8 `better-*`) | f8457b0 (2026-12-12) | MIT |
| `addyosmani-agent-skills/` | addyosmani/agent-skills (4 of 26 skills) | 57d90c8 (2026-12-02) | MIT |
| `gemini-demolab/` | google-gemini/demolab | 482f4ef (2026-12-08) | Apache-2.0 |
| `ibelick-skills/` | ibelick/skills (15 skills) | 9cbc21e (2026-12-11) | MIT |
| `iart-motion-skills/` | iart-ai/motion-design-skills (9 skills) | 1af5229 (2026-12-08) | MIT |
| `mengto-web-design/` | mengto/skills `agent-skills/web-design/` + `agent-skills/ui/` (demo media + bundled three.js not copied) | main @ 2026-12-17 | MIT |

Changes made on import: install instructions and "fetch the rules" steps removed (rules bundled locally); links between bundled skills re-pointed to local paths; `aiforui.dev` promo lines dropped; READMEs trimmed to the content index. Keep the upstream LICENSE file when copying any of these out.

License files: 10 of the 13 packs ship the upstream `LICENSE`. `vercel-agent-skills` declares `license: MIT` in each bundled skill's frontmatter instead of a single file; `sleek-design-mobile-apps` and `extract-design-system` ship no license file upstream — their license is recorded in the provenance table above and applies to the copies here.

---

## Bundled Upstream License Texts

### `addyosmani-agent-skills/LICENSE`

```text
MIT License

Copyright (c) 2025 Addy Osmani

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### `anthropic-frontend-design/LICENSE.txt`

```text
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.

      "Licensor" shall mean the copyright owner or entity authorized by
      the copyright owner that is granting the License.

      "Legal Entity" shall mean the union of the acting entity and all
      other entities that control, are controlled by, or are under common
      control with that entity. For the purposes of this definition,
      "control" means (i) the power, direct or indirect, to cause the
      direction or management of such entity, whether by contract or
      otherwise, or (ii) ownership of fifty percent (50%) or more of the
      outstanding shares, or (iii) beneficial ownership of such entity.

      "You" (or "Your") shall mean an individual or Legal Entity
      exercising permissions granted by this License.

      "Source" form shall mean the preferred form for making modifications,
      including but not limited to software source code, documentation
      source, and configuration files.

      "Object" form shall mean any form resulting from mechanical
      transformation or translation of a Source form, including but
      not limited to compiled object code, generated documentation,
      and conversions to other media types.

      "Work" shall mean the work of authorship, whether in Source or
      Object form, made available under the License, as indicated by a
      copyright notice that is included in or attached to the work
      (an example is provided in the Appendix below).

      "Derivative Works" shall mean any work, whether in Source or Object
      form, that is based on (or derived from) the Work and for which the
      editorial revisions, annotations, elaborations, or other modifications
      represent, as a whole, an original work of authorship. For the purposes
      of this License, Derivative Works shall not include works that remain
      separable from, or merely link (or bind by name) to the interfaces of,
      the Work and Derivative Works thereof.

      "Contribution" shall mean any work of authorship, including
      the original version of the Work and any modifications or additions
      to that Work or Derivative Works thereof, that is intentionally
      submitted to Licensor for inclusion in the Work by the copyright owner
      or by an individual or Legal Entity authorized to submit on behalf of
      the copyright owner. For the purposes of this definition, "submitted"
      means any form of electronic, verbal, or written communication sent
      to the Licensor or its representatives, including but not limited to
      communication on electronic mailing lists, source code control systems,
      and issue tracking systems that are managed by, or on behalf of, the
      Licensor for the purpose of discussing and improving the Work, but
      excluding communication that is conspicuously marked or otherwise
      designated in writing by the copyright owner as "Not a Contribution."

      "Contributor" shall mean Licensor and any individual or Legal Entity
      on behalf of whom a Contribution has been received by Licensor and
      subsequently incorporated within the Work.

   2. Grant of Copyright License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      copyright license to reproduce, prepare Derivative Works of,
      publicly display, publicly perform, sublicense, and distribute the
      Work and such Derivative Works in Source or Object form.

   3. Grant of Patent License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      (except as stated in this section) patent license to make, have made,
      use, offer to sell, sell, import, and otherwise transfer the Work,
      where such license applies only to those patent claims licensable
      by such Contributor that are necessarily infringed by their
      Contribution(s) alone or by combination of their Contribution(s)
      with the Work to which such Contribution(s) was submitted. If You
      institute patent litigation against any entity (including a
      cross-claim or counterclaim in a lawsuit) alleging that the Work
      or a Contribution incorporated within the Work constitutes direct
      or contributory patent infringement, then any patent licenses
      granted to You under this License for that Work shall terminate
      as of the date such litigation is filed.

   4. Redistribution. You may reproduce and distribute copies of the
      Work or Derivative Works thereof in any medium, with or without
      modifications, and in Source or Object form, provided that You
      meet the following conditions:

      (a) You must give any other recipients of the Work or
          Derivative Works a copy of this License; and

      (b) You must cause any modified files to carry prominent notices
          stating that You changed the files; and

      (c) You must retain, in the Source form of any Derivative Works
          that You distribute, all copyright, patent, trademark, and
          attribution notices from the Source form of the Work,
          excluding those notices that do not pertain to any part of
          the Derivative Works; and

      (d) If the Work includes a "NOTICE" text file as part of its
          distribution, then any Derivative Works that You distribute must
          include a readable copy of the attribution notices contained
          within such NOTICE file, excluding those notices that do not
          pertain to any part of the Derivative Works, in at least one
          of the following places: within a NOTICE text file distributed
          as part of the Derivative Works; within the Source form or
          documentation, if provided along with the Derivative Works; or,
          within a display generated by the Derivative Works, if and
          wherever such third-party notices normally appear. The contents
          of the NOTICE file are for informational purposes only and
          do not modify the License. You may add Your own attribution
          notices within Derivative Works that You distribute, alongside
          or as an addendum to the NOTICE text from the Work, provided
          that such additional attribution notices cannot be construed
          as modifying the License.

      You may add Your own copyright statement to Your modifications and
      may provide additional or different license terms and conditions
      for use, reproduction, or distribution of Your modifications, or
      for any such Derivative Works as a whole, provided Your use,
      reproduction, and distribution of the Work otherwise complies with
      the conditions stated in this License.

   5. Submission of Contributions. Unless You explicitly state otherwise,
      any Contribution intentionally submitted for inclusion in the Work
      by You to the Licensor shall be under the terms and conditions of
      this License, without any additional terms or conditions.
      Notwithstanding the above, nothing herein shall supersede or modify
      the terms of any separate license agreement you may have executed
      with Licensor regarding such Contributions.

   6. Trademarks. This License does not grant permission to use the trade
      names, trademarks, service marks, or product names of the Licensor,
      except as required for reasonable and customary use in describing the
      origin of the Work and reproducing the content of the NOTICE file.

   7. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides the Work (and each
      Contributor provides its Contributions) on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or conditions
      of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
      PARTICULAR PURPOSE. You are solely responsible for determining the
      appropriateness of using or redistributing the Work and assume any
      risks associated with Your exercise of permissions under this License.

   8. Limitation of Liability. In no event and under no legal theory,
      whether in tort (including negligence), contract, or otherwise,
      unless required by applicable law (such as deliberate and grossly
      negligent acts) or agreed to in writing, shall any Contributor be
      liable to You for damages, including any direct, indirect, special,
      incidental, or consequential damages of any character arising as a
      result of this License or out of the use or inability to use the
      Work (including but not limited to damages for loss of goodwill,
      work stoppage, computer failure or malfunction, or any and all
      other commercial damages or losses), even if such Contributor
      has been advised of the possibility of such damages.

   9. Accepting Warranty or Additional Liability. While redistributing
      the Work or Derivative Works thereof, You may choose to offer,
      and charge a fee for, acceptance of support, warranty, indemnity,
      or other liability obligations and/or rights consistent with this
      License. However, in accepting such obligations, You may act only
      on Your own behalf and on Your sole responsibility, not on behalf
      of any other Contributor, and only if You agree to indemnify,
      defend, and hold each Contributor harmless for any liability
      incurred by, or claims asserted against, such Contributor by reason
      of your accepting any such warranty or additional liability.

   END OF TERMS AND CONDITIONS
```

### `emilkowalski-skill/LICENSE`

```text
MIT License

Copyright (c) 2026 Emil Kowalski

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### `gemini-demolab/LICENSE`

```text
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.

      "Licensor" shall mean the copyright owner or entity authorized by
      the copyright owner that is granting the License.

      "Legal Entity" shall mean the union of the acting entity and all
      other entities that control, are controlled by, or are under common
      control with that entity. For the purposes of this definition,
      "control" means (i) the power, direct or indirect, to cause the
      direction or management of such entity, whether by contract or
      otherwise, or (ii) ownership of fifty percent (50%) or more of the
      outstanding shares, or (iii) beneficial ownership of such entity.

      "You" (or "Your") shall mean an individual or Legal Entity
      exercising permissions granted by this License.

      "Source" form shall mean the preferred form for making modifications,
      including but not limited to software source code, documentation
      source, and configuration files.

      "Object" form shall mean any form resulting from mechanical
      transformation or translation of a Source form, including but
      not limited to compiled object code, generated documentation,
      and conversions to other media types.

      "Work" shall mean the work of authorship, whether in Source or
      Object form, made available under the License, as indicated by a
      copyright notice that is included in or attached to the work
      (an example is provided in the Appendix below).

      "Derivative Works" shall mean any work, whether in Source or Object
      form, that is based on (or derived from) the Work and for which the
      editorial revisions, annotations, elaborations, or other modifications
      represent, as a whole, an original work of authorship. For the purposes
      of this License, Derivative Works shall not include works that remain
      separable from, or merely link (or bind by name) to the interfaces of,
      the Work and Derivative Works thereof.

      "Contribution" shall mean any work of authorship, including
      the original version of the Work and any modifications or additions
      to that Work or Derivative Works thereof, that is intentionally
      submitted to Licensor for inclusion in the Work by the copyright owner
      or by an individual or Legal Entity authorized to submit on behalf of
      the copyright owner. For the purposes of this definition, "submitted"
      means any form of electronic, verbal, or written communication sent
      to the Licensor or its representatives, including but not limited to
      communication on electronic mailing lists, source code control systems,
      and issue tracking systems that are managed by, or on behalf of, the
      Licensor for the purpose of discussing and improving the Work, but
      excluding communication that is conspicuously marked or otherwise
      designated in writing by the copyright owner as "Not a Contribution."

      "Contributor" shall mean Licensor and any individual or Legal Entity
      on behalf of whom a Contribution has been received by Licensor and
      subsequently incorporated within the Work.

   2. Grant of Copyright License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      copyright license to reproduce, prepare Derivative Works of,
      publicly display, publicly perform, sublicense, and distribute the
      Work and such Derivative Works in Source or Object form.

   3. Grant of Patent License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      (except as stated in this section) patent license to make, have made,
      use, offer to sell, sell, import, and otherwise transfer the Work,
      where such license applies only to those patent claims licensable
      by such Contributor that are necessarily infringed by their
      Contribution(s) alone or by combination of their Contribution(s)
      with the Work to which such Contribution(s) was submitted. If You
      institute patent litigation against any entity (including a
      cross-claim or counterclaim in a lawsuit) alleging that the Work
      or a Contribution incorporated within the Work constitutes direct
      or contributory patent infringement, then any patent licenses
      granted to You under this License for that Work shall terminate
      as of the date such litigation is filed.

   4. Redistribution. You may reproduce and distribute copies of the
      Work or Derivative Works thereof in any medium, with or without
      modifications, and in Source or Object form, provided that You
      meet the following conditions:

      (a) You must give any other recipients of the Work or
          Derivative Works a copy of this License; and

      (b) You must cause any modified files to carry prominent notices
          stating that You changed the files; and

      (c) You must retain, in the Source form of any Derivative Works
          that You distribute, all copyright, patent, trademark, and
          attribution notices from the Source form of the Work,
          excluding those notices that do not pertain to any part of
          the Derivative Works; and

      (d) If the Work includes a "NOTICE" text file as part of its
          distribution, then any Derivative Works that You distribute must
          include a readable copy of the attribution notices contained
          within such NOTICE file, excluding those notices that do not
          pertain to any part of the Derivative Works, in at least one
          of the following places: within a NOTICE text file distributed
          as part of the Derivative Works; within the Source form or
          documentation, if provided along with the Derivative Works; or,
          within a display generated by the Derivative Works, if and
          wherever such third-party notices normally appear. The contents
          of the NOTICE file are for informational purposes only and
          do not modify the License. You may add Your own attribution
          notices within Derivative Works that You distribute, alongside
          or as an addendum to the NOTICE text from the Work, provided
          that such additional attribution notices cannot be construed
          as modifying the License.

      You may add Your own copyright statement to Your modifications and
      may provide additional or different license terms and conditions
      for use, reproduction, or distribution of Your modifications, or
      for any such Derivative Works as a whole, provided Your use,
      reproduction, and distribution of the Work otherwise complies with
      the conditions stated in this License.

   5. Submission of Contributions. Unless You explicitly state otherwise,
      any Contribution intentionally submitted for inclusion in the Work
      by You to the Licensor shall be under the terms and conditions of
      this License, without any additional terms or conditions.
      Notwithstanding the above, nothing herein shall supersede or modify
      the terms of any separate license agreement you may have executed
      with Licensor regarding such Contributions.

   6. Trademarks. This License does not grant permission to use the trade
      names, trademarks, service marks, or product names of the Licensor,
      except as required for reasonable and customary use in describing the
      origin of the Work and reproducing the content of the NOTICE file.

   7. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides the Work (and each
      Contributor provides its Contributions) on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or conditions
      of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
      PARTICULAR PURPOSE. You are solely responsible for determining the
      appropriateness of using or redistributing the Work and assume any
      risks associated with Your exercise of permissions under this License.

   8. Limitation of Liability. In no event and under no legal theory,
      whether in tort (including negligence), contract, or otherwise,
      unless required by applicable law (such as deliberate and grossly
      negligent acts) or agreed to in writing, shall any Contributor be
      liable to You for damages, including any direct, indirect, special,
      incidental, or consequential damages of any character arising as a
      result of this License or out of the use or inability to use the
      Work (including but not limited to damages for loss of goodwill,
      work stoppage, computer failure or malfunction, or any and all
      other commercial damages or losses), even if such Contributor
      has been advised of the possibility of such damages.

   9. Accepting Warranty or Additional Liability. While redistributing
      the Work or Derivative Works thereof, You may choose to offer,
      and charge a fee for, acceptance of support, warranty, indemnity,
      or other liability obligations and/or rights consistent with this
      License. However, in accepting such obligations, You may act only
      on Your own behalf and on Your sole responsibility, not on behalf
      of any other Contributor, and only if You agree to indemnify,
      defend, and hold each Contributor harmless for any liability
      incurred by, or claims asserted against, such Contributor by reason
      of your accepting any such warranty or additional liability.

   END OF TERMS AND CONDITIONS

   APPENDIX: How to apply the Apache License to your work.

      To apply the Apache License to your work, attach the following
      boilerplate notice, with the fields enclosed by brackets "[]"
      replaced with your own identifying information. (Don't include
      the brackets!)  The text should be enclosed in the appropriate
      comment syntax for the file format. We also recommend that a
      file or class name and description of purpose be included on the
      same "printed page" as the copyright notice for easier
      identification within third-party archives.

   Copyright [yyyy] [name of copyright owner]

   Licensed under the Apache License, Version 2.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.
```

### `iart-motion-skills/LICENSE`

```text
MIT License

Copyright (c) 2026 iart.ai

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### `ibelick-skills/LICENSE`

```text
MIT License

Copyright (c) 2026 Julien Thibeaut

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### `jakubkrehel-skills/LICENSE`

```text
MIT License

Copyright (c) 2026 Jakub Krehel

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### `mengto-web-design/LICENSE`

```text
MIT License

Copyright (c) 2026 Meng To

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### `taste-skill/LICENSE`

```text
MIT License

Copyright (c) 2026 Leonxlnx

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### `ui-ux-pro-max/LICENSE`

```text
MIT License

Copyright (c) 2024 Next Level Builder

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
