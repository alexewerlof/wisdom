# Pre-Review Quality & Anti-Slop Rubric (PRD)

Run this audit **before** moving a PRD from `DRAFT` to `IN REVIEW` (or when reviewing an existing product spec).

---

## Blockers (Must Fix Before `IN REVIEW`)

1. **Problem statement free of solution bias?**
   - *Fail if:* Problem section describes a missing feature rather than a real user/business pain point.
2. **Real evidence backing the problem?**
   - *Fail if:* Zero user interviews, analytics, support signals, or revenue data cited — and unbacked claims are not explicitly tagged `[UNVERIFIED ASSUMPTION]`.
3. **Specific target audience defined?**
   - *Fail if:* Target user is generic (*"all users"*, *"enterprise customers"*) with no behavioral or segment boundary.
4. **Explicit Non-Goals included?**
   - *Fail if:* No Non-Goals section naming what is deliberately out of scope for this release.
5. **Quantifiable Primary Metric + Guardrail Metrics defined?**
   - *Fail if:* Success is purely output-based (*"ship feature"*) or omits guardrails for what must not regress.
6. **Prioritized requirements with testable acceptance criteria?**
   - *Fail if:* Everything is marked high priority or criteria are subjective (*"intuitive and fast"*).
7. **Four Big Risks (Value, Usability, Feasibility, Viability) addressed?**
   - *Fail if:* Risks are ignored or assume Engineering/Legal/Design will magically work it out later.

---

## Warnings (Should Improve)

1. **30-Second Product Card complete?** Problem, goal, core trio, primary metric, and top risk scannable immediately.
2. **Edge cases covered?** Empty states, permissions, error/offline handling, and existing-user migration thought through.
3. **Right altitude (no premature tech architecture)?** Flag if the PM is dictating database schemas or microservices instead of linking to a `tdd`.
4. **Anti-slop check:** Flag generic AI product prose (*"delight users"*, *"unlock seamless value"*, *"empower stakeholders"*, fabricated personas without real user data).

---

## Audit Output Format

1. **Readiness Verdict:** `READY FOR REVIEW` | `NEEDS REVISION (N blockers)` | `WRONG FORMAT (recommend <skill>)`
2. **Blockers:** Numbered fixes for missing evidence, solution bias, missing Non-Goals, or weak metrics.
3. **Slop & Scope Flags:** Vague wording to replace with testable criteria, or oversized scope to slice into phases.
4. **Risk Challenges:** Sharp questions across Value, Usability, Feasibility, and Viability for the author to answer.
