# Pre-Review Quality & Anti-Slop Rubric (PoC)

Run this audit **before** moving a PoC from `DRAFT` to `ACTIVE` (or when reviewing an existing PoC plan).

---

## Blockers (Must Fix Before `ACTIVE`)

1. **Falsifiable hypothesis present?**
   - *Fail if:* The PoC says "explore X" or "try out Y" without defining what concrete evidence proves *and* disproves the hypothesis.
2. **Tied to a real decision or unknown?**
   - *Fail if:* No parent Decision Record, PRD, or concrete question is named — or the outcome wouldn't actually change anyone's decision.
3. **Explicit Out-of-Scope section included?**
   - *Fail if:* Boundaries are fuzzy and adjacent problems aren't explicitly deferred.
4. **Safe environment / cohort & non-production guardrail stated?**
   - *Fail if:* Experiment could impact production users, expose PII/secrets, or ship without review.
5. **Hard time-box AND Teardown Owner named?**
   - *Fail if:* Open-ended duration or nobody is accountable for cleaning up experimental artifacts.
6. **Cross-team participants & prerequisites named?**
   - *Fail if:* Dependencies on other teams, access, or data exist without named providers or calendar checks.

---

## Warnings (Should Improve)

1. **30-Second Experiment Card complete?** Hypothesis, decision unblocked, time-box, environment, and teardown owner visible immediately.
2. **Concrete Test Matrix?** Specific scenarios with expected outcomes rather than vague "verify it works."
3. **Anti-slop check:** Flag buzzwords, padded goals, or hidden attempts to build a production feature under the label of a "PoC."
4. **Too big for one PoC?** If testing more than 1–2 tightly coupled unknowns, advise splitting into PoC 1, PoC 2, etc.

---

## Audit Output Format

1. **Readiness Verdict:** `READY FOR ACTIVE` | `NEEDS REVISION (N blockers)` | `WRONG FORMAT (recommend <skill>)`
2. **Blockers:** Numbered fixes needed before investing team effort.
3. **Scope & Bias Challenges:** Questions that test whether the experiment could suffer from confirmation bias or creep into production.
