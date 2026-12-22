# Pre-Review Quality & Anti-Slop Rubric (Six-Pager / PR/FAQ)

Run this audit **before** bringing a Six-Pager or PR/FAQ into a Study Hall `REVIEW` meeting.

---

## Blockers (Must Fix Before `REVIEW`)

1. **Zero weasel words & empty hype?**
   - *Fail if:* Document relies on vague qualifiers (*"significantly"*, *"vast majority"*, *"seamless"*, *"revolutionary"*, *"best-in-class"*, *"delightful"*, *"soon"*) instead of concrete numbers, dates, or observable customer behaviors.
2. **Customer-first Press Release (for PR/FAQ) ≤ 1 page?**
   - *Fail if:* Press Release exceeds 1 page, reads like internal technical jargon, or fails to name a specific target customer, concrete problem, and clear before/after benefit.
3. **Total body ≤ 6 pages & standalone prose?**
   - *Fail if:* Exceeds 6 pages (excluding Appendix), devolves into PowerPoint-style bullet fragments that hide causal reasoning, or requires reading the Appendix to follow the argument.
4. **Hard Internal & Customer FAQs genuinely answered (no softballs)?**
   - *Fail if:* Dodges unit economics/cost, pricing/adoption friction, explicit product limitations, opportunity cost (what we won't do), or top 3 failure modes.
5. **Numbers grounded or explicitly tagged?**
   - *Fail if:* Market size, revenue impact, or adoption projections appear out of thin air without stated calculation assumptions or `[UNVERIFIED ASSUMPTION]` tags.
6. **Single-threaded author & explicit Ask stated?**
   - *Fail if:* Ownership is diffuse ("The Team") or leadership doesn't know what exact decision/funding/next step is being requested.

---

## Warnings (Should Improve)

1. **30-Second Initiative Card complete?** Gives reviewers immediate orientation before the silent read begins.
2. **Realistic quotes (PR/FAQ):** Flag cheesy, robotic, or AI-sounding executive/customer quotes (*"We are thrilled to empower..."*).
3. **Clear path to de-risking:** If major unknowns exist, does the FAQ propose a small `poc` or phased gate before full investment?
4. **Right format check:** If this is an incremental feature spec for an already-funded product, suggest `prd`; if it's an internal technical design, suggest `tdd` or `decision-record`.

---

## Audit Output Format

1. **Readiness Verdict:** `READY FOR STUDY HALL REVIEW` | `NEEDS REVISION (N blockers)` | `WRONG FORMAT (recommend <skill>)`
2. **Blockers:** Missing hard FAQs, page-limit breaches, ungrounded claims, or missing customer focus.
3. **Weasel-Word & AI-Slop Hits:** Exact phrases quoted verbatim with concrete replacements or data questions.
4. **Toughest Executive Questions:** 3–5 sharp questions a skeptical reviewer will ask during Q&A so the author prepares before the meeting.
