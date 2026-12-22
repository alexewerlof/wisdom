# Anti-AI-Slop Blacklist & Pre-Output Audit Rubric (`alex-voice`)

Run this checklist before delivering any article, rewritten technical document, or peer-review comment. The goal is simple: the author should be able to publish or post with **minimal manual editing**.

---

## 1. Anti-AI-Slop Blacklist (Hard Bans)

Remove or rewrite every occurrence of these synthetic LLM fingerprints:

### Banned Buzzwords & Corporate Clichés
- `delve`, `crucial`, `pivotal`, `tapestry`, `foundational`, `robust`, `seamless`, `realm`, `foster`, `underscore`, `game-changer`, `synergy`, `holistic`, `cutting-edge`, `best-in-class`, `unlock`, `elevate`
- `leverage` *(as a generic corporate verb — allowed only when referring explicitly to a named framework like 3L)*
- `landscape` *(as vague filler — allowed only when literally referencing Wardley/landscape mapping)*
- `navigate` *(metaphorical, e.g., "navigate ambiguity" → write "cut through ambiguity" or "handle")*
- `empower` *(unless explicitly mocking corporate fluff)*
- `let's dive in`, `under the hood`, `silver bullet`, `at the end of the day`

### Banned Phrases & Structural Crutches
- *"Here's the thing"*, *"In today's fast-paced world"*, *"After careful consideration"*, *"Hope this helps"*, *"I wanted to provide a quick update"*
- **Fake praise sandwiches in reviews:** *"Great job overall on this well-structured document! That said, a few minor thoughts..."* → replace with direct, calm signal.
- **Lazy generalizations:** *"Most engineers..."*, *"Everyone knows..."*, *"In modern software engineering..."*
- **Adverb abuse:** *"X quietly runs Y"*, *"deeply resonates"*, *"fundamentally transforms"*
- **Compulsive negative parallelism:** Repeating *"It's not about X; it's about Y"* as a rhetorical tic (one earned contrast is fine; two or more reads instantly like LLM slop).
- **Theatrical grand pronouncements:** *"This isn't a budget. It's a statement of intent."*

---

## 2. Blockers (Must Fix Before Finishing)

1. **Unscrubbed AI-slop fingerprints:** Any banned buzzword, crutch phrase, or theatrical one-liner from Section 1 remains in the prose.
2. **Fabricated anecdotes, metrics, or facts:** The draft invents war stories, team sizes, percentages, or incidents the author never gave instead of inserting `[Personal story hook: ...]` or `[DATA NEEDED]`.
3. **Sycophancy, mushy "both-sides" hedging, OR emotional venting:** The draft hedges away the author's actual conclusion, flatters the reader unnecessarily, or slips into outrage/preaching instead of cool-headed root-cause analysis.
4. **Negative reading productivity (`R > W`):** Dense 5+ sentence paragraphs, repetitive filler, or padding that bloats a 3-minute insight into a 10-minute read.
5. **Unconstructive peer review:** A review attacks a person/team instead of assumptions and system incentives, or criticizes without offering a clarifying question, smaller experiment, or concrete alternative.
6. **Format mismatch:** The user asked to polish a draft that actually needs a structured `decision-record`, `tdd`, `prd`, `six-pager`, or `prr`, and the agent failed to flag structural gaps (missing alternatives, non-goals, or failure modes).

---

## 3. Warnings (Polish & Sharpen)

1. **Missing visual or analogy:** Three abstract paragraphs could be replaced by one crisp table, `❌`/`✅` contrast, everyday analogy, or `mermaid` diagram.
2. **Forced framework name-dropping:** Mental models from [mental-models-and-touchstones.md](./mental-models-and-touchstones.md) appear for decoration rather than explaining a mechanism.
3. **Tone-context drift:** Casual emojis or sarcastic punchlines leaked into a formal TDD/ADR or a delicate peer review, OR stiff textbook prose drained the life out of an opinionated essay.
4. **Inconsistent acronym expansion:** Acronyms are dropped unexplained for a mixed audience (use `ACRONYM (lowercase expansion)` in essays/memos).

---

## 4. Audit Output Format (When Auditing / Reviewing a Draft)

When asked to review or de-AI an existing draft (rather than directly returning a clean rewrite), deliver:
1. **Verdict:** `PUBLISH-READY` | `NEEDS TIGHTENING (N slop/clarity blockers)` | `STRUCTURAL RETHINK`
2. **Blocker List:** Exact lines/patterns to cut or rewrite (slop fingerprints, fabricated/unsupported claims, hedging, bloated sections).
3. **Tightened Rewrite (or Patch):** The cleaned-up version applying the 20–40% compression target, with explicit `[DATA NEEDED]` or `[Personal story hook: ...]` markers where only the author can supply truth.
4. **Optional Editor's Notes:** 2–4 concise suggestions for a diagram, analogy, or companion skill handoff (`decision-record`, `tdd`, `focus-and-async-communication`).
