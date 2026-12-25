# Quality & Anti-Slop Rubric (`candidate-data-erasure`)

Run this audit on every post-rejection data erasure draft before delivering it to the user.

---

## Blockers (Must Fix)

1. **Assuming GDPR without verifying the user's jurisdiction?**
   - *Fail if:* The draft cites EU GDPR / Article 17 when `basics.jurisdiction` is outside the EU/EEA/UK (e.g., India, Brazil, California, Canada) and no EU/UK employer scope was confirmed, OR when jurisdiction was unknown and the agent failed to ask.
2. **Fabricated legal citations, wrong statutory deadlines, or leftover placeholders?**
   - *Fail if:* The draft invents non-existent statute sections, uses the wrong statutory timeframe for the cited law, or leaves unreplaced `[Company]`, `[Date]`, or `[Recruiter]` placeholders in a ready-to-send email (unknown DPO emails must be explicitly flagged `[DATA NEEDED]`).
3. **Incomplete sub-processor or "talent pool" coverage?**
   - *Fail if:* The request only asks to delete the resume/ATS record without explicitly revoking talent-pool consent and demanding deletion across AI interview recorders/transcribers, assessment platforms, CRMs, background-check vendors, and internal notes/threads.
4. **Missing relative statutory deadline phrasing?**
   - *Fail if:* The notice lists only a hard calendar date without keeping the relative phrasing (*"within 30/45 calendar days of receipt"*), which breaks validity if the user sends the email later.

---

## Warnings (Execution Risks)

1. **Wrong email format for sender type:** Flag giving only an in-thread recruiter reply when the rejection came from a `no-reply@` address (Option 2 DPO/Privacy escalation is required).
2. **Hostile or over-litigious tone:** Flag unnecessarily combative language when a calm, courteous, legally precise notice achieves faster compliance without burning bridges.
3. **Missing narrow retention-exemption note:** Flag omitting a brief note that any legally mandated anti-discrimination log must be minimized, isolated from talent pools, and disclosed.

---

## Audit Output Format

1. **Erasure Verdict:** `READY TO SEND (<Statute>)` | `BLOCKED (missing jurisdiction or rejection context)`
2. **Compliance Checks:** Jurisdiction Verified, Statute & Deadline Matched, Sub-Processors Covered, Zero Placeholders (`PASS` / `FAIL`).
3. **Delivery Guidance:** Recommend Option 1 (in-thread reply) vs. Option 2 (DPO/Privacy Team) based on sender address.
