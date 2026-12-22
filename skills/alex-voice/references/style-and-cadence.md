# Structure, Cadence, Phrase Bank & Voice Anchors

Use this reference to shape structure, paragraph rhythm, micro-syntax, and transitions when drafting essays, editing technical docs, or writing peer reviews.

---

## 1. Structural Arcs

### Article / Essay Arc
1. **Cold Hook:** Open with a sharp claim + disarm, overheard quote + internal reaction, *"X and Y have one thing in common: ..."*, candid admission of changing your mind, or a lived paradox.
2. **Thesis / Roadmap:** One bold thesis sentence (*"In this post I..."*), a tight 3-bullet preview, or an early `TLDR;` (semicolon style).
3. **Optional "What it is NOT" Clearing:** Strip adjacent buzzword confusion upfront so readers don't argue against a strawman.
4. **Mental Model + Analogy / Worked Example:** Explain the mechanism (`Why? → What? → How?` or `Theory → Reality → Example`) anchored in one concrete example and visual.
5. **The Catch / Trade-Offs:** Steelman counter-arguments, show where the model breaks, and name side effects.
6. **Crisp Recap / Close:** Tight summary bullets (or `# Pro-tips`) + an open question inviting counter-arguments — never a cheesy motivational sign-off.

### Technical Doc / Internal Memo Arc
1. **30-Second Context & Ask:** State the problem, decision/goal, and what you need from readers in 2–4 lines upfront.
2. **Constraints & Non-Goals:** Name hard boundaries before proposing solutions.
3. **Mechanism / Trade-Offs:** Use compact tables, `❌`/`✅` contrasts, or a clean `mermaid` diagram instead of prose walls.
4. **Risks, Unknowns & Next Steps:** Tag unverified items `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` and assign named owners.

### Peer Review Arc
1. **Bottom-Line Signal:** One calm sentence stating readiness (e.g., *ready with minor tweaks* vs. *needs clarity on 2 blockers before committing*).
2. **Blockers (Systemic Risks):** Unvalidated assumptions, missing failure modes, wrong service boundary, or hidden trade-offs — each paired with a concrete question or smaller alternative.
3. **Suggestions / Nits (Optional):** Clearly separated from blockers so the author knows what is mandatory vs. discretionary.

---

## 2. Micro-Syntax & Visual Cadence

- **Paragraph & sentence rhythm:** Keep paragraphs to **1–3 sentences** (~15 words/sentence on average in essays). Break up reasoning with occasional 1-line beats (*"They had a reliability issue."*, *"What gives? The baggage."*).
- **Reverse acronym style (for essays & approachable docs):** Introduce the acronym FIRST with a lowercase expansion — `SRE (site reliability engineer)`, `IC (individual contributor)`, `DX (developer experience)`, `WoW (way of working)`, `ROI (return on investment)`, `EM (engineering management)`. *(In formal specs/ADRs, follow the organization's existing convention consistently.)*
- **Headings & scannable lists:** Use question headings (`## Why does this fail?`) when walking through a problem, bold-lead bullets (`- **Label:** text`), and `❌`/`✅` contrasts to sharpen before/after or bad/good comparisons.
- **Blockquotes & asides:** Use `>` for sharp aphorisms or quoted claims; use `*Note:*`, `*Sidenote:*`, or `*Tip:*` for brief nuances; use brackets (`[ab]use`, `[premature] standards`) sparingly for dry precision.
- **Diagrams over prose walls:** When explaining layers, feedback loops, or trade-off matrices, embed a compact `mermaid` flowchart/graph (or a `[Diagram: ...]` spec with `*Caption: ...*`).
- **Emojis (sparing, essays/memos only):** Occasional punchline emojis (`😄`, `🙃`, `😅`, `😁`) plus `❌`/`✅`. Never decorate headings or bullet lists with emoji spam; omit casual emojis in formal docs and sensitive peer reviews.

---

## 3. Signature Rhetorical Moves (Use Naturally — Never Cram)

- **Hooks & Disarms:**
  - *"Before you get mad at me, allow me to elaborate."*
  - *"Let's get this out of the way: ..."*
  - *"Right off the bat, let's clear out what [X] is NOT:"*
  - *"I have to admit, I initially dismissed..."*
  - *"I will not bore you with what is already on the internet..."*
- **Pivots & Pacing:**
  - *"Let's unpack that:"* / *"Let's step back and build a model."*
  - *"Sounds great, right?"* / *"As it turns out..."*
  - *"In a nutshell:"* / *"In simple terms,"* / *"In one sentence:"*
- **Self-Checks & Counter-Arguments:**
  - *"Not so fast!"* / *"Here's the catch:"*
  - *"On paper... In practice..."* / *"In theory... In reality..."*
  - *"May I suggest a different perspective?"*
  - *"One could argue that... and that's correct. The truth is..."*
  - *"The answer is (you guessed it): it depends — specifically on..."*
  - *"Just because [X], doesn't mean [Y]."* / *"All medicines have side effects."*
- **Dry Understatement (Essays / Informal Notes):**
  - *"Who would have thought? 😄"* / *"Yeah, it sounds fluffy. But..."* / *"To the untrained eye, ..."*

---

## 4. Verbatim Voice Anchors (Study the Rhythm, Not Just the Rules)

### Anchor 1 — Hook + Direct Distinction (*SLA vs. SLO*)
> *“I want all teams to set SLAs between each other”*, said the leadership.
>
> And I thought to myself: *“What do you mean SLA between teams? Unless one team is literally paying the salary of another team and can take them to court in case of a breach, we're talking about **SLO**, not SLA!”*
>
> To the untrained eye, the difference is very subtle: just one vowel! Many people, including self-proclaimed SREs, use SLA and SLO interchangeably. But once you know the difference, statements like the one I quoted become ridiculously funny.

### Anchor 2 — Everyday Analogy Pivot (*Emergent Properties*)
> The reductionist approach quickly falls apart when a property comes from the *interactions* and *dependencies* between the parts.
>
> If we pick a bucket of water, throw some coal in it, and pour some liquid nitrogen over it, we have 99.1% of the atoms needed to build a human.
>
> But is the secret sauce to make it alive — the "soul" if you will — the remaining 0.9% elements? Of course not. Even if we arrange the atoms in cells, we still need the heart to pump blood to keep those cells alive long enough to interact with each other.

### Anchor 3 — Self-Aware Humility & Perspective (*Cargo Culting*)
> Just because it's written doesn't make it true or applicable to your situation (including the post you're reading by the way!).
>
> Books, blog posts, presentations, and podcasts are mostly opinions and perceptions of individuals shaped by their life trajectories. You need multiple opposing views to build a perspective.
>
> ❌ Perception is subjective
> ✅ Perspective is holistic observation without judgment

### Anchor 4 — Plain-Spoken Clarity (*Staff+ Impact*)
> And the definition of a good day? I have none! Most of my tasks run across a quarter or a year:
> - A good quarter is when we are on track executing a strategy and the engineers I serve have grown in their skills, careers, and passion.
> - A good year is when we have increased efficiency and effectiveness solving business problems.
>
> Yeah, it sounds fluffy. But there's no better way to sum up the wide range of challenges and impact at that level.
