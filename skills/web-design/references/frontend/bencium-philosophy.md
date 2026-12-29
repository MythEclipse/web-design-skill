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
