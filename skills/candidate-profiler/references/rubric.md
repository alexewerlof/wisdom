# Quality & Anti-Slop Rubric (`candidate-profiler`)

Run this audit before declaring `candidate-profile.json` ready for downstream skills (`cv-tailor`, `interview-prep`, `candidate-data-erasure`).

---

## Blockers (Must Fix)

1. **Question-dumping instead of one-question-at-a-time dialogue?**
   - *Fail if:* The agent hits the user with a multi-question questionnaire (3+ questions in one turn) instead of conducting a focused, incremental interview.
2. **Fabricated facts, metrics, dates, or placeholder text?**
   - *Fail if:* `candidate-profile.json` contains invented numbers, assumed technologies, unverified titles, or placeholders (`TBD`, `TODO`, `[Insert ...]`, `example.com`).
3. **Validator skipped or unresolved schema errors?**
   - *Fail if:* `scripts/validate_profile.py` was not run (or schema rules were not checked when no shell exists), or any `error`-severity code (`INVALID_JSON`, `MISSING_REQUIRED_FIELD`, `INVALID_DATE_FORMAT`, `INVERTED_DATE_RANGE`, `CHAPTER_OUTSIDE_ROLE_DATES`, `PLACEHOLDER_DETECTED`) remains unresolved.
4. **Bare years or seasons instead of `YYYY-MM` dates?**
   - *Fail if:* Work history or education uses `"2022"` or `"Spring 2023"` instead of `YYYY-MM` (or `"Present"` for active roles), breaking downstream ATS compliance.
5. **Unresolved timeline conflicts or silent contradictions?**
   - *Fail if:* Date overlaps or contradictions between starter notes and user answers were silently overwritten instead of halting for explicit clarification.

---

## Warnings (Execution Risks)

1. **Missing `basics.jurisdiction`:** Flag profiles lacking `country_code` (and `region` where relevant); `candidate-data-erasure` relies on it to select the right privacy statute.
2. **Long tenure (>= 24 months) blended into one flat block:** Flag multi-year roles without checking whether the candidate evolved across teams, promotions, or `chapters[]`.
3. **Unquantified achievements (`UNQUANTIFIED_RESULT`):** Flag vague results (*"improved performance"*, *"saved money"*) where the agent failed to ask for a %, multiplier, latency/cost delta, or scale estimate.
4. **Uninterviewed optional sections (`SECTION_NOT_INTERVIEWED` / `SECTION_EMPTY_UNCONFIRMED`):** Flag omitting `education`, `certifications`, `honors_and_awards`, or `hobbies_and_extracurriculars` without asking the user and either populating them or explicitly recording `null`.
5. **Missing conditional link rules:** Flag dumping every blog/GitHub URL unconditionally without `include_when` tags for `cv-tailor`.

---

## Audit Output Format

1. **Profile Verdict:** `READY FOR CV-TAILOR` | `NEEDS CLARIFICATION (N errors, M warnings)` | `BLOCKED (malformed or incomplete JSON)`
2. **Validator Summary:** Counts of roles, achievements, competencies, education, plus remaining error/warning codes from `validate_profile.py`.
3. **Next Single Question (if not ready):** Exactly one targeted question addressing the highest-priority blocker or gap.
4. **Companion Handoff:** Route to **`cv-tailor`** once `ready_for_cv_tailor: true`.
