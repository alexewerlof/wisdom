# Quality & Anti-Slop Rubric (`interview-prep`)

Run this audit on every interview preparation briefing and mock drill before delivering it to the user.

---

## Blockers (Must Fix)

1. **Proceeding with missing `candidate-profile.json`, JD, or interview stage?**
   - *Fail if:* The agent generates generic interview prep without the candidate's profile and target JD in context, instead of refusing and instructing the user to return to their `cv-tailor` conversation or paste the missing inputs.
2. **Fabricated company intel, interviewer details, or candidate STARL stories?**
   - *Fail if:* The briefing invents funding numbers, Glassdoor themes, interviewer talks, or candidate metrics not verified via search or `candidate-profile.json` (any unavailable external data must be tagged `[DATA NEEDED]` or `[UNVERIFIED]`).
3. **Generic advice that ignores interview stage or interviewer persona?**
   - *Fail if:* Prep for a System Design, Coding, or Salary Negotiation round reads like a generic behavioral screen, or provided interviewer names/roles were ignored.
4. **Missing any of the 4 briefing parts or one-sided reverse questions?**
   - *Fail if:* The briefing omits the 60-Second Primer, Fit/Gap + Bridge Strategies, STARL/Stage Questions with Interviewer Intent, or either Category A (Impression) / Category B (Truth-Seeking) reverse questions.

---

## Warnings (Execution Risks)

1. **Skipping anonymous culture/compensation sources:** Flag recon that only paraphrases the company's marketing homepage without checking Glassdoor, Blind, Levels.fyi, Reddit, or news/incidents.
2. **Defensive gap framing:** Flag bridge strategies that apologize or over-explain instead of pivoting calmly to verified outcomes.
3. **No Live Mock Interview offer:** Flag static briefings that omit offering one-question-at-a-time mock practice.

---

## Audit Output Format

1. **Prep Verdict:** `BRIEFING READY` | `BLOCKED (missing JD / candidate-profile.json / stage)` | `PARTIAL RECON (offline — external intel tagged [DATA NEEDED])`
2. **Coverage Check:** Context Verified, 4-Stream Recon, Stage Alignment, Grounded STARL, Dual-Purpose Reverse Questions (`PASS` / `FAIL`).
3. **Next-Step Handoff:** Offer **Live Mock Interview Mode**, route back to **`candidate-profiler`** if new stories surface, or hand off to **`candidate-data-erasure`** if the user is rejected.
