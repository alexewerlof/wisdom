# Quality & Anti-Slop Rubric (`cv-tailor`)

Run this audit on every CV tailoring request and every generated CV before handing it to the user.

---

## Blockers (Must Fix)

1. **Proceeding without both required inputs?**
   - *Fail if:* The agent drafts a CV when `candidate-profile.json` is missing/malformed OR when the Job Description is missing, truncated, or unreadable — instead of refusing and routing to `candidate-profiler` or requesting the full JD.
2. **Masking a severe profile-to-JD mismatch?**
   - *Fail if:* The candidate's profile clearly lacks core mandatory experience (e.g., engineering background vs. 10-year enterprise sales JD) and the agent fabricates transferable experience instead of halting to flag the mismatch and offering `candidate-profiler` enrichment or skipping the application.
3. **Unverified claims, fabricated metrics, or placeholders?**
   - *Fail if:* Any title, company, date, metric, certification, or technology appears in the CV without grounding in `candidate-profile.json`, or any placeholder (`TBD`, `[Insert ...]`) is inserted.
4. **Prohibited ATS characters or Unicode dashes?**
   - *Fail if:* The CV contains any of `< > [ ] " { } \`, Markdown bracket links `[text](url)`, or em/en-dashes (`—`, `–`).
5. **Broken ATS role header, commas in titles, or bare-year dates?**
   - *Fail if:* Job title and company share one line, a job title contains a comma, contact header lacks `---` isolation before `## Professional Summary`, or dates omit months (`2021 - 2022`).

---

## Warnings (Execution Risks)

1. **Resume bloat (> 2 pages) or unfiltered link dumps:** Flag including irrelevant earlier roles in full detail or pasting every blog/GitHub URL regardless of `include_when` rules.
2. **Responsibility-first bullets instead of impact-first:** Flag generic duty descriptions (*"Responsible for backend services"*) when `candidate-profile.json` contains quantified metrics.
3. **Missing conversation continuity reminder:** Flag omitting the reminder to keep the chat open for `interview-prep` or `candidate-data-erasure`.

---

## Audit Output Format

1. **Tailoring Verdict:** `ATS-SAFE CV READY` | `BLOCKED (missing/malformed input — route to candidate-profiler)` | `HALTED (severe profile-to-JD mismatch)`
2. **QA Checks:** Groundedness, Zero Placeholders, Zero Banned Chars/Dashes, 2-Line ATS Headers (`PASS` / `FAIL`).
3. **Fit & Gap Summary:** Top matched JD requirements + honest gaps/bridge points.
4. **Next-Step Handoff:** Keep this conversation open for **`interview-prep`** (if shortlisted) or **`candidate-data-erasure`** (if rejected).
