# Six-Pager & PR/FAQ FAQ & Common Pitfalls

## Frequently Asked Questions

### Why ban PowerPoint / slide decks?
Slide decks optimize for persuasion and visual polish at the expense of logical rigor: bullet points hide causal links, omit uncomfortable edge cases, and let a charismatic presenter talk past glaring holes. Linear narrative prose exposes every weak link in the chain of reasoning.

### Isn't 6 pages too long in the age of short attention spans?
Six pages is a **maximum ceiling**, not a quota. A razor-sharp 3-page PR/FAQ is vastly better than a padded 6-pager. The reason the format remains powerful in the AI era is the **Study Hall silent-read**: 15 focused minutes of reading dense, weasel-word-free prose beats ten 1-hour status meetings and avoids relying on lossy AI summaries.

### How does a Six-Pager connect to a PRD, PoC, Decision Record, and TDD?
- **Six-Pager / PR/FAQ:** Answers *"Is this future customer vision and business bet worth funding at all?"*
- **PoC (`poc`):** Tests the #1 riskiest assumption empirically if the FAQ reveals critical unknowns.
- **PRD (`prd`):** Breaks the greenlit vision into concrete P0/P1 requirements, non-goals, user flows, and release metrics.
- **Decision Record (`decision-record`) & TDD (`tdd`):** Settle key architectural trade-offs and design the target system.

### What if a PR/FAQ gets `STOPPED`? Is that a failure?
No — it is the mechanism working as designed. Killing a flawed product concept after two weeks of writing costs a tiny fraction of killing it after nine months of engineering and go-to-market spend.

---

## Common Pitfalls & Mitigations

| Pitfall | How It Fails | Mitigation |
| --- | --- | --- |
| **Weasel words & AI marketing fluff** | Words like *"significantly faster"*, *"delightful"*, *"seamless"*, *"large market"*, *"best-in-class"* sound impressive while saying nothing testable. | Run a strict **weasel-word hunt** in [rubric.md](./rubric.md): replace every vague qualifier with a number, comparison, or concrete mechanism. |
| **Softball FAQs** | FAQ only asks easy promotional questions (*"Why will customers love this?"*) while dodging pricing, cannibalization, or engineering cost. | Mandate uncomfortable **Customer** and **Internal/Business FAQs** (pricing, limitations, unit economics, top 3 failure modes, opportunity cost). |
| **Working *forwards* from a tech hammer** | Press release is thinly veiled engineering jargon celebrating an internal platform rewrite that customers don't notice. | Rewrite the Press Release strictly through the **customer's lens**; if no customer benefit exists, use a `tdd` or `decision-record` instead. |
| **Committee authorship** | Five teams edit by consensus, smoothing out every sharp trade-off into beige mush. | Assign **one single-threaded author** who incorporates feedback while owning one coherent point of view. |
| **Overstuffing the Appendix to dodge the 6-page cap** | Putting half the real argument in a 25-page appendix so the main doc is unreadable on its own. | Enforce standalone readability: the 6-page body must carry the full logical argument; the appendix only backs up cited figures. |
| **LLM ghostwriting without human thinking** | Author feeds 3 bullets into an LLM and brings a 6-page AI-written essay to leadership — collapsing instantly under the first follow-up question. | Use the AI strictly as a **sparring partner and auditor**; tag every unverified figure `[UNVERIFIED ASSUMPTION]` until the human author validates it. |
