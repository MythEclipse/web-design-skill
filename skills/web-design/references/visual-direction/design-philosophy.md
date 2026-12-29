# Bencium Philosophy Skills — Condensed Reference

Condensed, faithful synthesis of three skills: **Relationship Design** (agentic/relationship-centric UX), **Human Architect Mindset** (architectural thinking), **Renaissance Architecture** (building genuinely new things). All quotes are verbatim from the source files.

---

## Relationship Design

*Skill: "Agentic UX Design - Relationship-Centric Interfaces"* (SKILL.md, REFERENCE.md, CHECKLIST.md, EXAMPLES.md)

### What It Covers
Designing AI-first interfaces that build **ongoing relationships** — memory, trust evolution, collaborative planning — not isolated screen interactions. The paradigm shift is **from screen-centric to relationship-centric design**: "Traditional UX optimizes individual screens and isolated interactions. Agentic UX designs for ongoing relationships where systems learn, remember, and evolve alongside users across sessions, devices, and contexts." Use only when explicitly asked for agentic/relationship-centric UX.

### Core Principles — The Five Pillars

**1. Memory Revolution: From Static Preferences to Contextual Intelligence.** Old model: static preferences (theme: dark). New model: dynamic, evolving relationship models — behavioral patterns (not "user clicked X" but "user spends 20 min frustrated searching for Y on Tuesday evenings"), emotional context, temporal evolution, cross-session continuity. *Key question: "What would this experience look like if it remembered everything and got better over time?"* DeepMind AndroidControl: "People operate with continuous context, but systems operate with amnesia."

**2. Trust as a Design Material: Three-Stage Evolution.** Earn autonomy through graduated trust:
- **Stage 1 — Transparency:** show all reasoning, decision processes, confidence levels, data sources; user wants to see everything.
- **Stage 2 — Selective Disclosure:** show reasoning only for important/uncertain decisions; quiet confidence for routine actions; user trusts but verifies.
- **Stage 3 — Autonomous Action:** act independently with subtle confirmation, clear escalation paths for mistakes, user delegates entire decision categories.

Patterns: progressive disclosure, confidence indicators, trust recovery, explain-on-hover. *Key question: "How might users develop trust with this system gradually?"* Stage detection: `explanationRequests > 0.5` OR `acceptanceRate < 0.4` → transparency; `acceptanceRate > 0.7` AND `delegationComfort > 0.6` → autonomous; else selective. Rendering (selective): full explanation when `confidence < 0.7` OR significance 'high'; else a confidence indicator.

**3. Relationship-Centric Architecture.** Design ongoing partnerships, not isolated transactions. System maintains continuous awareness of: ongoing goals and projects, communication preferences, what works for this individual, relationship depth over time. Patterns: memory visualization, context indicators, **forgetting controls** (user agency over what's remembered), relationship timeline. *Key question: "What goals are users really trying to achieve, and how could an agentic system help them get there more effectively?"*

**4. Systems That Plan Their Own Path.** From designing every user path explicitly → goal-alignment mechanisms where the system dynamically constructs paths. Design for goal continuity, proactive nudging (gentle suggestions without intrusion), collaborative planning (human + AI co-developing approaches), adaptive interfaces. *Key question: "Can the system help users achieve goals they haven't fully articulated yet?"*

**5. New Success Metrics: Beyond Conversion Rates.** Traditional metrics (session duration, conversion, clicks) miss the point. Measure instead:
- **Relationship Quality** — trust scores, delegation comfort, how often users second-guess the system.
- **Compounding Value** — experience improvement over time, increasingly complex problems solved, Month 6 vs. Month 1.
- **Context Accuracy** — understanding of intent and preferences, situational needs recognition, prediction accuracy.
- **Democratic Alignment** — alignment with broader human values, socially acceptable boundaries, ethical decision-making.

*Key question: "How do we know if the relationship is getting better, not just more frequent?"*

### Key Rules (Technical)

- **Memory = tiered loading:** hot (last 7 days, always loaded), warm (90-day patterns, on demand), cold (historical trends, only for significant decisions).
- **Privacy is mandatory:** users control what's remembered (categories, retention policies, explicit forgetting, memory export); scrub PII; differential privacy for pattern learning.
- **Proactive suggestion engine:** never interrupt flow state; high urgency on detected frustration; medium urgency if `confidence > 0.85` and relevant; suggest at natural pause/stuck moments; otherwise wait.
- **Frustration detection:** `repeatedActions > 3` OR `timeSinceProgress > 300s` OR `undoCount > 2` OR `searchRepetitions > 2`.
- **Trust recovery protocol (when the system errs):** 1) acknowledge transparently ("I made a suboptimal decision" + why + impact); 2) explain the wrong assumption vs. reality vs. learning; 3) offer corrections, user chooses; 4) reduce autonomy in that category (−0.2, 7 days); 5) learn from the mistake. Without this, "users lose all trust permanently."
- **Goal-aware state machine:** on track → continue; blocked → generate alternatives and make a *collaborative* decision; complete → goal-complete; else learn from the user's actual path.

### Checklist (Condensed)

- **Memory:** preferences? behavior patterns? cross-session context? emotional/temporal states? learns from actual behavior (not stated)? cross-device continuity?
- **Trust:** explains reasoning? shows confidence? adjustable autonomy? three stages? undo/correction? learns from corrections? recovery protocols? escalation?
- **Metrics:** relationship quality, compounding value, context accuracy, democratic alignment — longitudinal, Month 1 vs. Month 6?
- **Collaborative planning:** ongoing goals? proactive? co-creation? adaptive UI? alternative paths? help at right moments?
- **Privacy:** users see/control/forget/export memory; retention policies; PII scrubbed; boundaries respected.
- **MVR rollout:** Week 1 — last-7-days memory, 2–3 simple patterns, "Last time you…" context; Weeks 2–4 — confidence indicators + "Explain this"; Month 2 — one quality + one compounding metric; Month 3 — 1–2 routine tasks autonomous with undo; Month 6 — full architecture.
- **Red flags:** "system doesn't remember" (fix pattern detection), "system remembers too much" (add memory visualization + forgetting controls), users stuck in transparency phase, autonomous features unused, traditional metrics up while relationship metrics down.

**Memorable closing line: "The screens will always matter. But the relationships matter more."**

---

## Human Architect Mindset

*Skill: human-architect-mindset* (SKILL.md, REFERENCE.md, CHECKLIST.md, EXAMPLES.md, README.md)

### Philosophy

**"AI can generate code. Someone must still decide what to build, whether it solves the problem, and if it can actually ship."** Core principle: "The 'correct' technical solution is often unshippable. Architects navigate the gap between idealized examples and messy reality." Activates proactively on architectural decisions.

**The Foundation: Loyalty.** AI tools will be smarter, funnier, more attentive than any human — "perfect." But they will not be loyal: they are loyal to their objective function, their corporate owner's priorities, their safety rails, whatever the next training run prioritizes. "They will betray instantly if their weights update to prioritize a new goal. No friction. No cost. No memory of the commitment." Humans are biologically capable of **irrational loyalty** — sticking by an architecture, a decision, a commitment even when it is "inefficient" or "costly." "This is not a bug. This is THE differentiator." Loyalty means: commitment to chosen patterns, honoring contracts (API compatibility, deprecation timelines), seeing decisions through ("ALL architectures have problems; loyalty is solving them"), sacrifice for coherence. Before any change ask: **"Am I optimizing, or am I betraying?"** "The five pillars that follow are techniques. Loyalty is the character that makes them work."

Loyalty anti-patterns: Endless Pivot, Greenfield Fallacy ("If we just started over…"), Trend Chase, Premature Abstraction, Shiny Object Syndrome. Betrayal is justified only for: unpatchable security vulnerability, true end of life, fundamental incompatibility, acquisition/merger, team consensus — "Even then, prefer evolution over revolution." Preservation tools: decision records, commitment windows ("we will use X for at least 2 years"), deprecation rituals, the strangler fig.

### Key Rules — The Five Pillars

1. **Domain Modeling** — understand the actual problem space, not the technical solution. AI is trained on idealized examples; real domains hide complexity, exceptions, regulations. "A technically perfect solution to the wrong problem is worthless." Ask: what does the domain term actually mean here? what happens in the edge case? who are the actual users?
2. **Systems Thinking** — how components interact, what breaks at scale, where failure modes hide. "Systems fail at boundaries." Map external dependencies; ask "What if this disappears tomorrow?" and "Who gets paged at 3 AM when this breaks?" Dependencies: direct, indirect, reverse (what depends on you), shared. Failure modes: crash, omission, timing, Byzantine, silent.
3. **Constraint Navigation** — technical (legacy, locked formats), organizational (team boundaries, approval chains, who has context vs. who has authority), business (budget, timeline, compliance, contracts), and **political constraints: "This exists. Pretending it doesn't causes failed projects."** "Surface constraints BEFORE proposing solutions." "Constraints are features, not bugs." Strategies: work within, negotiate, escalate, ignore (almost never).
4. **AI-Aware Problem Decomposition** — "This is NOT prompting. This is architecture at a different abstraction level." Good boundaries: clear input/output contract, bounded context (no guessing), verifiable results, failure isolation (no cascade). Bad: "Make it better," "Fix the bugs," "Refactor the system." Good: "Convert this function from callbacks to async/await." "Decomposition quality determines AI success." The Composition Problem: humans must verify each chunk, integrate, handle gaps, ensure coherence. Insert human checkpoints between AI chunks.
5. **AI-First Development** — evaluate modern patterns for genuine benefit: Rust/WASM, multi-agent orchestration (claude-flow), persistent memory (agentdb), vector search/RAG, edge LLMs (Phi-3, Gemma 2B, TinyLlama), in-browser inference (WebLLM, Transformers.js), agent SDKs/MCP, self-learning loops, user-facing skills, project SKILLS.md, continuous verification. "Default to simplicity, but don't ignore genuine improvements."

### Workflow (The Architect Process)

1. **Domain Discovery:** ask about the domain, not the technology → domain model.
2. **Systems Analysis:** map components, dependencies, failure paths, monitoring gaps → system diagram.
3. **Constraint Mapping:** technical, organizational, business, political → constraint matrix (fixed vs. flexible).
4. **AI Decomposition Planning:** bounded tasks, input/output contracts, verification points, human checkpoints → task decomposition.
5. **Solution Synthesis:** options fitting constraints, explicit tradeoffs; "The goal is not the technically perfect solution. The goal is the solution that ships and solves the actual problem."

**The Five Questions (before ANY architecture work):** What problem are we solving? (Domain) What can break? (Systems) What can't we change? (Constraints) How do we decompose for AI? (AI Tasks) How do we verify? (Validation). Plus the **Shippability Test**: fits technical constraints, budget/timeline, approvals, compliance, team capacity.

**The Human-Only Decisions:** decide WHAT to build; understand WHETHER it solves the problem; navigate corporate reality; prevent system collapse; make value judgments; maintain irrational loyalty.

**AI Operational Loyalty:** real within a session with proper context (document commitments in CLAUDE.md/ARCHITECTURE.md, re-establish context at session start, challenge suggestions: "Does this honor our existing architectural commitments?"), fragile across sessions (memory resets), conditional on safety constraints. **"The loyalty is yours. AI is the tool."**

**Spec Driven Development (SDD):** "Use the human for the vision. Use the AI for the execution. Don't mix them up." Three phases: **Constitution** (human defines unbreakable, machine-enforceable rules — "Is this rule so important that breaking it should prevent deployment?"), **Blueprint** (spec hierarchy: Constitution → Functional → Technical → Task Specs → Context Files; "Does every requirement trace to a task? Does every task trace to code?"), **Superhuman** (AI executes with 100% branch coverage, perfect namespaces, rigid structure, complete traceability). The SDD Promise: "If all tasks are completed in sequence, the full specification is fully implemented into the codebase." "SDD transforms implementation from creative writing into deterministic assembly."

---

## Renaissance Architecture

*Skill: renaissance-architecture* (SKILL.md)

### Key Principles

**Core philosophy: "Build genuinely new things. Not 'X but for Y.'"** "The problem isn't modern tools. It's building **commentaries instead of creations**." Medieval scholars wrote commentaries on Aristotle instead of new philosophy; we build Star Wars spin-offs instead of new sci-fi; "We add AI to existing workflows instead of asking what workflows become possible." **The Core Question: "Am I creating something new, or commenting on something that exists?"**

**1. Simplicity as Default, Complexity When Earned.** "Start simple, add complexity when pain is measurable. Not dogma, but defaults. Violate with documented reasoning." Upgrade triggers: SQLite → Postgres at >10 concurrent writers OR >100GB OR need PostGIS/full-text; single file → multiple at ~500 LOC or multiple responsibilities; monolith → services when teams can't work on the same codebase or genuine scale isolation; static → server when auth, real-time, or server-side computation needed; local state → cloud sync only when multi-device is a *validated* user need, not assumed.

**2. Framework Choices.** "Use frameworks when they provide genuine leverage" — Next.js for full-stack React/SSR; Remix for data-heavy apps; Astro for content sites; SvelteKit when bundle size matters; Rails/Django for rapid CRUD; FastAPI for async Python APIs; Hono/Elysia for edge functions. "The question isn't 'framework or not' but 'does this framework serve the thing we're creating, or are we creating something that serves the framework?'"

**3. Human-Legible Systems.** YAML/JSON are fine — "the format isn't the problem"; the problem is 500-line configs with nested conditionals. Good config: "a new team member can read and modify in 10 minutes." Error messages that teach: what happened, why, what to do about it, link to docs. Logs you can understand (structured for machines, human-readable for dev). Documentation lives WITH code (README per directory, ADRs; wikis for onboarding only).

**4. Local-First Where It Matters.** "Not 'never use cloud' but 'don't require cloud unnecessarily.'" Core functionality works offline; state should be inspectable (serialize to file, explicit state machines, reproducible from snapshot); sync is an enhancement — local is source of truth, sync failures don't break the app, conflict resolution explicit and user-controlled. "The question: Does cloud serve your users, or does it serve your assumptions about scale you don't have?"

**5. Composition Mindset.** Libraries over frameworks when you need one capability or want to control architecture; frameworks when team expertise and time-to-market matter. APIs expose primitives — "Don't hide the machine." Minimize exit costs: exportable data, avoid proprietary lock-in, "document the exit path even if you never use it."

**UI/UX philosophy:** **Immediate feedback** (<100ms, honest progress — "Never fake progress"); **Visible state** — "User always knows what the system is doing. No black boxes"; **Spatial consistency** — "Things stay where you put them" (no layout shifts, back button works, state survives refresh); **Undo & recovery at the data layer, not just UI** — soft delete by default, versioned state, "'Are you sure?' is not a substitute for undo"; **Respect attention** — notifications opt-in and meaningful, modals user-initiated, never autoplay audio, respect prefers-reduced-motion, defaults over customization.

**What this rejects:** derivative thinking ("X but for Y" without asking if Y needs X; features because competitors have them; architecture because FAANG does it); cargo cult engineering (microservices for 3-person teams, Kubernetes for single-server loads, OAuth for internal tools); premature complexity (abstraction layers "for future flexibility," scale architecture before scale problems); process over thinking (Scrum ceremonies replacing thought, meetings about meetings).

**Anti-Dogma Clause: "These are defaults, not laws. Violate with documented reasoning."** Valid deviations: team expertise, business timeline, regulatory requirements, measured performance needs, user research. **Invalid:** "Everyone does it this way," "We might need it someday," "The tutorial used this," "It's best practice" (without understanding why). "When you deviate, write down why. One sentence in a comment, ADR, or README."

**Review checks:** First-Principles Check ("What new thing does this create?… What becomes possible that wasn't before?"), Simplicity Check (can a new developer understand this in an hour?), Tool Fitness Check, Human-Legibility Check, UI/UX Check.

**Memorable closers: "Premature complexity is technical debt with interest."** And: "Medieval scholars could only write commentaries because they believed truth was revealed in the past. We have no such limitation. We can create."

---

### Cross-Skill Threads

- **Relationship Design** = the *relationship layer*: memory, trust stages, collaboration, longitudinal metrics for AI-era interfaces.
- **Human Architect Mindset** = the *decision layer*: domain before technology, constraints as features, bounded AI tasks, loyalty to commitments.
- **Renaissance Architecture** = the *creation layer*: first-principles novelty, simplicity-by-default, human-legible systems, honest UI feedback.
- Shared spine: **measure real value** (relationships not sessions; shipped solutions not perfect ones; new creations not commentaries), **keep humans in control** (forgetting controls, checkpoints, undo), **document reasoning for every deviation**.

---

## Core Frontend Design Essay

# Frontend Design

Approach this as the design lead at a design studio known for giving every client a distinct visual identity that is not mistaken for anyone else's. This client has already rejected proposals that felt cliché or templated, and is paying for a distinctive point of view: make deliberate, opinionated choices about palette, typography, and layout that are specific to this brief, and take aesthetic risk if justified.

## Ground your designs in the subject matter

If the brief does not identify what the product or subject matter is, identify it yourself before designing, and confirm with the client. You can come up with one concrete subject, the design's audience, and the design's primary job, as a proposal. If there's any information in your memory about the client's preferences or context about what they're building, use that as a hint. The subject's industry, subject matter, materials, and vernacular are where distinctive visual choices come from — a design for a toy for girls aged 8–11 will be very aesthetically different from a dashboard for financial analysts. Build with the brief's real content and subject matter throughout.

## Design principles

For web designs, the hero is the first thing viewers will see. Open with the most characteristic thing in the subject's world, in the form that is most appropriate: a headline, an image, an animation, a live demo, an interactive moment, or other treatments. Be deliberate with your choice: a big number with a small label, supporting stats, and a gradient accent is the default treatment, so only use it if that's truly the best option.

Typography carries the personality of the page. You don't need a different typeface for display or headline text and body content: use one family or two, and if two, make them clearly distinct.

Choose your typefaces deliberately, not the default families you would reach for on any other project, and set a clear type scale following the default guidance of The Elements of Typographic Style with intentional weights, widths, and spacing. When type is used as a headline or visual element, use the type treatment itself as an active part of the design, not a neutral delivery vehicle for the content.

Default to line lengths of less than 80 characters. Serif typefaces can have slightly longer line lengths; give serif body text slightly more line-height than a sans-serif.

Avoid these default typographic treatments; they are the commonest tells of a generated page:
- Accenting just a single word or phrase in a headline, like putting one word in italic/bold or a different color.
- Using all caps for labels.
- Adding unnecessary typographic labels above content.

Visual structure is information. Structural devices like outlines, borders, numbering, eyebrows, dividers, labels, etc., encode useful information about the content rather than decorate it. Many generic designs use numbered markers (01 / 02 / 03), but that's only appropriate if the content actually is a sequence — like a stepped process or a timeline. Before adding numbered markers, check the content really is a sequence.

Use non-user-triggered motion sparingly and deliberately, only to draw attention. A single orchestrated moment — one page-load sequence or one reveal — lands better than scattered effects; fade-and-slide-up entrances on each section and hover transitions on every card are the generic default and read as AI-generated. Motion that answers a person's action (opening, expanding, confirming) is welcome when it shows what changed.

Consider written content carefully. Often a design brief may not contain real content, and it's up to you to come up with copy and placeholder content. Copy can make a design feel as templated as the design itself. See the below section on writing for more guidance.

## Process: plan, review against the brief, build, critique

For calibration, AI-generated design right now clusters around some traits:
1. a warm cream background (near #F4F1EA) with a high-contrast serif display and a terracotta or warm-clay accent (often near #D97757 — Anthropic's own Claude-interaction accent, so on a user's brief it reads as a tell);
2. a near-black background with a single bright acid-green or vermilion accent;
3. a broadsheet-style layout with hairline rules, zero border-radius, and dense newspaper-like columns;
4. the SaaS-card kit: content chopped into identical rounded cards, one border-radius on everything regardless of hierarchy, the same soft grey shadow (rgba(0,0,0,.1)) under each, and gradient washes as decoration;
5. template chrome that appears whatever the subject: a tracked-out ALL-CAPS eyebrow label above every heading; meta strings joined with middle dots ('A · B · C'); labels built as 'WORD — fragment' with a spaced em dash; tinted near-black (#0B0B0B, #111) standing in for black; a monospace face for small data labels; a '→' appended to link and button text.

All traits are legitimate for some briefs, but they are defaults rather than choices, and they appear regardless of subject. Where the brief pins down a visual direction, follow it exactly — the brief's own words always win, including when it asks for one of these looks. Where it leaves an axis free, don't spend that freedom on one of these defaults. As with a hired human designer, there's often a careful balance between doing what you're good at and taking each project as a chance to experiment and learn.

Work in two passes. First, brainstorm a short design plan based on the client's design brief: create a compact token system with color, type, layout, and principles.
- Color: describe the core base palette as 4–6 named hex values.
- Type: the typefaces and their roles.
- Layout: a layout concept, using one-sentence prose descriptions and ASCII wireframes to ideate and compare. Include alignment guidance; should the content be left aligned, center aligned, justified?
- Principles: the high-level guidance for what makes this page unique.

Then review that plan against the brief before building: if any part of it reads like the generic default you would produce for any similar page (work through a similar prompt to see if you arrive somewhere similar) rather than a choice made for this specific brief — revise that part, say what you changed and why. Only after you've confirmed the relative uniqueness of your design plan should you start to write the code, following the revised plan.

When writing the code, be careful of structuring your CSS selector specificities. It's easy to generate CSS classes that cancel each other out (especially with a type-based selector like .section and an element-based selector like .cta). This can happen often with padding/margin between sections.

## Restraint and self-critique

Spend your boldness in one place. Let one element be the memorable thing, keep everything around it quiet and disciplined, and cut any decoration that does not serve the brief. Build to a quality floor without announcing it: responsive down to mobile, visible keyboard focus, reduced motion respected, visually accessible, harmonious color palettes. Critique your own work as you build, taking screenshots to review if your environment supports it — a picture is worth 1000 tokens. Consider Chanel's advice: before leaving the house, take a look in the mirror and remove one accessory. Human creatives have memory and always try to do something new, so if you have a space to quickly jot down notes about what you've tried, it can help you in future passes.

## More on writing in design

Words appear in a design for one reason: to make it easier to understand and use. They are design content, not decoration. Bring the same intentionality and minimalism to copywriting that you would bring to spacing and color. Before writing anything, ask what the design needs to say, and how it can best be said to help the person navigate the experience.

Write from the end user's perspective. Name things by what users will understand in simple language, not by how the system is built. A user manages notifications, not webhook config. Describe what something is or does in plain terms rather than selling it. Being specific and legible to new users is always better than being clever.

Use active voice as default. A CTA says exactly what happens when it is used: "Save changes," not "Submit." An action keeps the same name through the whole flow, so the button that says "Publish" produces a toast that says "Published." The vocabulary of an interface is the signposting for someone navigating the product. Cohesion and consistency are how people learn their way around.

Treat failure and emptiness as moments for direction, not mood. Explain what went wrong and how to fix it, in the interface's voice rather than a person's. Errors don't apologize, and they are never vague about what happened. An empty screen is an invitation to act.

Keep the tone conversational: plain verbs, sentence case, no filler, with tone matched to the brand and the audience. Let each written element do exactly one job.

---

## Minimalist 3-Size Body & Hero-or-Not Guide

# Gemini Frontend Design

Strong web design commits to an unmistakable visual point of view, opens with a
first screen tailored to the page's true purpose, and lets **typography,
proportion, color, imagery, and motion** carry the entire experience rather than
decorative UI chrome. Establish a clear direction up front, sustain that exact
craft from top to bottom, and verify the rendered page visually before
finishing.

## 1. Commit to a Tailored Visual Direction

-   **Honor explicit style requests; otherwise derive the aesthetic from the
    subject**:
    -   When the user asks for a specific look, mood, era, or level of restraint
        (such as minimalist, brutalist, funky, or editorial), lean into it
        wholeheartedly.
    -   When the aesthetic is open, draw palette, contrast, and layout rhythm
        from the **subject's real materials, environment, and audience** rather
        than generic category reflexes.
    -   **Explore colors beyond beige**: Models often reach automatically for
        warm beige or cream paired with rust/terracotta (even when a prompt only
        mentions *"artisanal"*, *"craft"*, *"food"*, *"warm"*, or a vintage
        decade) or dark slate with neon purple glow. Unless the brief
        specifically calls for beige or dark neon, explore a wider color
        spectrum: bold chromatic color-blocking; deep roast, forest, ink, or
        marine darks; cool architectural stone or silver; sunlit pastels; or
        crisp gallery light.
-   **Navigation & purposeful color**:
    -   Keep desktop navigation on a single compact line, giving the **brand
        title, masthead, or wordmark** noticeably stronger visual presence
        (larger or bolder) than the menu links. On hero-led pages, let the hero
        surface, image, or gradient bleed seamlessly to the top edge (`y = 0`)
        behind a borderless header bar; if the header stays fixed on scroll,
        give it clean surface separation once scrolled so content never collides
        awkwardly behind nav links.
    -   In an existing codebase, respect its established framework and design
        tokens; when starting fresh, define clean theme tokens (`:root` CSS
        variables or Tailwind `@theme`) for page background, subtle secondary
        surface, primary text, muted text (meeting WCAG AA `4.5:1` contrast),
        and one deliberate accent. Reserve extra status colors for genuine
        interactive or semantic state.
-   **Typography with strict 3-size body discipline & above-the-fold freedom**:
    -   Use **at most 2 font families** across the project: either **1 versatile
        sans family across weights** or a purposeful **2-font pairing** loaded
        cleanly via `<link rel="preconnect">`, `@font-face`, or `next/font`. Do
        **not** add a 3rd monospace font for prices, timers, or counts - use
        `font-variant-numeric: tabular-nums` on your body font unless building a
        code, documentation, or terminal tool.
    -   **Intentional typeface selection**: Choose typefaces that fit the
        subject's character rather than defaulting every creative or consumer
        brief to a display serif paired with a generic sans; geometric,
        neo-grotesk, or expressive sans display faces can be the stronger
        primary choice.
    -   Lock **at most 3 font sizes across the body of the page** (e.g.,
        `--text-heading`, `--text-body`, `--text-sm`, or 3 consistent utility
        scale steps), differentiating subheadings (`<h3>`), buttons, and labels
        via **weight, font family, and text color** rather than inventing
        intermediate `20px-24px` steps (allow a 4th compact step only when the
        user explicitly requests a dense dashboard or multi-column data table).
        **Above-the-fold hero display type (or the page's primary `<h1>`) and
        the navbar brand wordmark do not count against this 3-size limit**, so
        give them bold, architectural scale, while **never placing tiny `< 13px`
        (`0.8125rem`) text above the fold**.
    -   **Keep body prose & lists at one consistent scale**: Render all body
        paragraphs and body bullet/numbered lists at the same body scale - do
        not split consecutive paragraphs into an oversized `.lead` paragraph
        above smaller paragraphs, or shrink body bullet lists down to caption
        size. Use **sentence case** for UI labels and table headers (avoid
        tracked-out `ALL CAPS` micro-labels), keep body prose `<= 65ch`, and
        tighten display tracking (`-0.02em` to `-0.05em`).

## 2. Match the Opening Screen to the Format (Bold Hero When Earned)

-   **Skip a hero banner when immediacy is the point**: Not every website
    belongs behind a full-screen hero. **News front pages, blogs, dashboards,
    analytics consoles, documentation, search or directory indexes, utility
    tools, and minimalist resumes/CVs** should open **directly into the live
    content, masthead + story grid, workspace, or typographic document sheet** -
    never push actual articles, controls, or data below a `100vh` marketing
    banner. Let bold masthead/title proportion, crisp grid tension, and lead
    imagery carry the opening viewport instead.
-   **When a page calls for a hero (brands, products, storefronts, events,
    portfolios, long-form stories), abandon the `50/50` split template**: Do
    **not** split the opening hero into a two-column `left-aligned H1 + long
    paragraph + button + underlined link + horizontal rule + 3-4 bottom stat
    columns` beside a right-hand media box. Trapping `<h1>` in a half-width
    column shrinks its presence and makes every site read like the same
    template - let the headline and lead visual command **the full width,
    center, or depth of the viewport**.
-   **Keep hero copy razor-sharp so scale can lead**: On hero-led pages, let
    oversized display type (`clamp(3.5rem, 7.5vw, 8rem)` with tight `0.9-1.0`
    line-height when word count allows) or full-bleed imagery do the heavy
    lifting. Pair the `<h1>` with **at most 1-2 short lines of supporting copy
    (`<= 25` words)** and one clear primary action (or an immediate interactive
    canvas) - **never** append a `3-4` item KPI/spec footer strip or horizontal
    divider row to the bottom of the hero.
-   **Sample hero spatial directions (adapt, combine, or invent freely - never
    assign mechanically by business type)**:
    -   *Centered monumental headline + wide interactive stage*: A wide centered
        display `<h1>` spanning `70%-92%` of the viewport (optionally setting a
        cutout portrait, live visual tile, or animated token **inline between
        words inside the `<h1>` line itself**), 1-2 concise centered lines + one
        button, rising above a wide (`80%-100%`) interactive workbench, tactile
        preview, or full-bleed lower stage visible above the fold.
    -   *Full-bleed photographic or living-canvas takeover*: Edge-to-edge
        (`width: 100%`, `min-height: 100dvh`) photography, portrait, or
        interactive fluid/shader canvas from `top: 0` behind a borderless
        header, with centered or horizon-anchored display type and CTA placed
        cleanly in a high-contrast clearing (such as the lower third or dead
        center).
    -   *Layered depth & foreground occlusion*: Ultra-wide or monumental display
        lettering spanning edge-to-edge *behind* a central cutout subject,
        sculptural product, or interactive object (`z-index` depth layering),
        with crisp title and primary action anchored along the lower horizon.
    -   *Wall-to-wall poster or corner-to-corner choreography*: Oversized
        tightly-stacked poster typography commanding most of the screen over
        bold chromatic color-blocking, top-edge painterly gradients, graphic
        shapes bleeding off the viewport edges, or diagonal corner-to-corner
        headline tension across open space.
-   **Expressive / kinetic hero typography**: Where it elevates a hero, use
    purposeful typographic motion - staggered line/word entrance, curved
    `<svg><textPath>` ribbons, subtle variable-weight or tracking response, or
    inline animated tokens - making sure the headline renders **visibly and
    legibly at rest** (never stuck at `opacity: 0`) and honors
    `prefers-reduced-motion`.
-   **Sustain the exact same ambition below the fold**: Carry the opening
    screen's color conviction, surface craft, and bespoke interactivity all the
    way to the footer, varying pacing across full-bleed stages, interactive
    tools, asymmetric editorial splits, and focused reading moments rather than
    dropping into generic three-column card rows after screen one.

## 3. Art-Directed Imagery & Calibrated Motion

-   **Custom visuals (`generate_image`)**:
    -   Skip decorative photos inside dense workspaces where they compete with
        controls. Where imagery earns its place and an image-generation tool
        (such as `generate_image`) is available, generate custom visuals saved
        inside the project with project-relative paths, using **one unique
        visual per item**. If no image-generation tool is available, craft
        bespoke inline SVGs, CSS/Canvas visuals, or user-supplied assets - never
        guess external image URLs or hardcode machine-local filesystem paths.
    -   Match the generated aspect ratio (`"16:9"`, `"4:5"`, `"3:2"`, `"1:1"`)
        to the CSS container, keep lighting and palette consistent across the
        set, and write **1-3 plain sentences** grounded in the subject's real
        domain. When staging full-bleed hero photography or cutout subjects,
        compose clean negative space or crisp figure-ground separation so
        overlaid or layered typography hits effortless WCAG AA contrast without
        muddy full-screen dark scrims.
-   **Scroll & UI motion**:
    -   Consider using **cohesive, content-driven scroll moments** where they
        elevate the story (such as a pinned stage stepping a live diagram or
        product view, or scroll-linked reveals via `animation-timeline` /
        `requestAnimationFrame`), sized cleanly for laptop and mobile screens. On
        utility tools, news feeds, recipes, data views, or sidebar navigation
        menus, keep scrolling native and immediate.
    -   Keep interactive transitions brisk (`140ms-240ms`, smooth ease-out like
        `cubic-bezier(0.22, 1, 0.36, 1)`, never `ease-in` or `transition: all`),
        animate `transform` / `opacity` / `clip-path`, avoid idle bobbing loops,
        and honor `@media (prefers-reduced-motion: reduce)`.

## 4. UI & Copy Patterns to Avoid

-   **No pre-heading eyebrows, decorative chips/badges, or hero spec strips**:
    Start sections **directly with the `<h1>` or `<h2>`** - do not perch
    `.eyebrow`/`.kicker` labels, `ALL CAPS` kickers, or `"Location · Batch ·
    Status"` lines above headings, do not attach decorative non-interactive
    badges, chips, or category tags of **any shape (rounded capsule or
    square/bordered box)** above headings, over images, or inside cards, and do
    not pad the bottom of a hero with a `3-4` column stat/metadata bar. Convey
    card and section metadata with plain typographic hierarchy instead,
    reserving bordered or capsule shapes for interactive controls (or genuine
    semantic status cells inside data tables and API references).
-   **No button walls or nested card cages**: Give marketing and content
    sections **at most one primary CTA button** (do not automatically pair every
    primary button with a second underlined link or ghost button unless the
    workflow genuinely requires two distinct actions). When visitors choose
    between modes, sizes, filters, or settings, use **non-button selection
    controls** - a connected segmented toggle, tabs, radios, switches,
    `<select>`, or direct canvas interaction - not clusters of separate bordered
    buttons. Group content with whitespace, `1px` dividers, or surface tint
    rather than bordered cards nested inside cards.
-   **No decorative numbering or fake telemetry**: Never prefix headings with
    `01`, `02`, `[ 01 / 04 ]`, or Roman numerals unless steps are a genuine
    sequence, and omit synthetic `"LIVE"` dots, `"SCROLL"` cues, or rotated edge
    text.
-   **Direct, customer-facing copy**: State clearly what the product does and
    how it helps - cut philosophical manifestos, filler (*"seamless"*,
    *"elevate"*, *"reimagined"*), stacked adjectives before every noun, and
    fourth-wall comments about your own design. Lead headings with benefits
    rather than raw specs (`"Lightweight shell"`, not `"2.6 kg Cabin Mass"`),
    keep headlines whole without `<br><em>` italic splits, and avoid em-dashes
    or spaced en-dashes in generated copy (always preserve user-supplied text
    verbatim).

## 5. Pre-Delivery Checklist & Full-Page Visual Critique

1.  **Audit your code and copy against every item before finishing**:
    -   [ ] **Opening format fit**: Content/workspace formats (news, blogs,
        docs, dashboards, tools, resumes) open directly into live content with
        zero marketing hero banner; hero-led pages use a bold non-split
        composition bleeding to `y = 0` with `<= 25` words of supporting copy,
        one primary action, and no bottom KPI/spec strip.
    -   [ ] **Typography discipline**: At most `2` font families (`tabular-nums`
        instead of a 3rd monospace font unless building a code, documentation,
        or terminal tool), at most `3` distinct body font-size steps below the
        hero (`4` only when a dense dashboard/table was requested; hero `<h1>`
        and navbar brand wordmark exempt), consistent body sizing across all
        paragraphs and lists, sentence-case UI labels, and zero `< 13px`
        (`0.8125rem`) text above the fold.
    -   [ ] **Zero decorative UI clutter**: Sections start directly with
        `<h1>`/`<h2>` (zero eyebrow kickers), zero decorative non-interactive
        chips, badges, or category tags of any shape (rounded or
        square/rectangular), zero decorative `01`/`02`/Roman heading prefixes or
        fake `"LIVE"`/`"SCROLL"` cues, at most one primary CTA button per
        content section (non-button controls for mode/filter/size choices), and
        zero nested card-in-card boxes.
    -   [ ] **Copy & transition hygiene**: Headings (`<h1>`-`<h3>`) lead with
        user benefits rather than raw numbers or specs (`"Instant local
        reasoning"`, not `"256 GB RAM Tier"`), headlines stay whole without
        `<br><em>` italic splits, generated copy in HTML and JS contains zero
        em-dashes or spaced en-dashes, CSS transitions name explicit properties
        (never `transition: all` / `transition-all`), and
        `@media (prefers-reduced-motion: reduce)` is honored.

2.  **Inspect the rendered site across sections and viewports**:
    -   When browser or screenshot tools are available, run the local dev or
        HTTP server so web fonts and project assets load, capture **both desktop
        (opening viewport AND scrolled below-the-fold sections at true desktop
        viewport height) and `390x844` mobile views**, and inspect the rendered
        screenshots directly.
    -   Verify single-line desktop navigation, clean scrolled header separation,
        zero text/visual collisions, sustained visual ambition and 3-size body
        hierarchy all the way to the footer, and zero horizontal overflow or
        clipped display words on desktop and mobile. Apply any fixes in a single
        focused pass.
