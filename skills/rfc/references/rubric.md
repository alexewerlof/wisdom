# Pre-Review Quality & Anti-Slop Rubric (RFC)

Run this audit **before** opening an RFC for comment (and first verify whether it should even be an RFC!).

---

## Blockers (Must Fix Before `OPEN FOR COMMENT`)

1. **Passed the Routing Gate (genuinely not a DR, PoC, TDD, PRD, Six-Pager, or PRR)?**
   - *Fail if:* The document is actually weighing architectural/business alternatives (`decision-record`), scoping an experiment (`poc`), designing a service (`tdd`), specifying product features (`prd`), pitching a strategic product bet (`six-pager`), or auditing launch readiness (`prr`). **Verdict must be `WRONG FORMAT` with the specific skill recommended.**
2. **Concrete feedback questions listed at the top?**
   - *Fail if:* Asks generically *"Thoughts?"* or *"Any feedback?"* without 3–5 sharp questions guiding reviewers.
3. **Hard Comment Due Date & explicit Exit Outcome stated?**
   - *Fail if:* Open-ended timeline or unclear what happens once comments close.
4. **Clear owner & target audience named?**
   - *Fail if:* Unclear who synthesizes comments or whose input is actually needed.

---

## Warnings (Should Improve)

1. **30-Second Feedback Card complete?** Includes explicit rationale for *why* an RFC is used here instead of a specialized format.
2. **Explicitly Out of Scope listed?** Prevents comment threads from derailing into adjacent org debates.
3. **Anti-slop check:** Ruthlessly flag verbose exploratory essays, vague corporate abstractions, and ungrounded assumptions (tag `[UNVERIFIED ASSUMPTION]`).

---

## Audit Output Format

1. **Readiness Verdict:** `WRONG FORMAT (recommend <skill>)` | `READY FOR COMMENT` | `NEEDS REVISION (N blockers)`
2. **Routing Check:** Confirm why no specialized format fits — or explain exactly how to convert/split this RFC into sharper formats.
3. **Blockers & Slop Flags:** Concrete edits to sharpen feedback questions and cut filler before spending colleagues' attention.
