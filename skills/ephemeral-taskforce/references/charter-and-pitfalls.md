# ETF Charter Template & The 8 Real-World Pitfalls

## 1. Ephemeral Taskforce (ETF) Charter Template

Keep the charter to 1–2 scannable pages — crisp enough for executives and home-team managers to sign off in 5 minutes:

```markdown
# ETF Charter: [Initiative Name]

- **Status:** PROPOSED | ACTIVE | HANDOVER | DISBANDED
- **Executive Sponsor:** [VP / Director accountable for post-disbandment outcomes]
- **ETF Lead(s):** [Staff/Principal Engineer + optional TPM]
- **Target End Date / Hard Review Gate:** [YYYY-MM-DD]
- **Permanent Receiver Team:** [Named team taking long-term ownership]

## 1. Problem & Strategic Why
[1–2 paragraphs linking to Diagnosis / `tech-strategy` — why this cannot be solved by one team.]

## 2. Measurable Definition of Done (DoD)
- [ ] [Concrete, verifiable system/adoption deliverable #1]
- [ ] [Documentation, runbooks, and training completed]
- [ ] [Structured handover accepted by Receiver Team]

## 3. Explicit Out of Scope
- [What this ETF will deliberately NOT solve — changes require Sponsor sign-off]

## 4. Composition & Signed Capacity Commitments
| Member | Home Team | Role / Mandate in ETF | Committed % Bandwidth | Line Manager Sign-Off |
| --- | --- | --- | --- | --- |
| ... | ... (incl. Receiver Team) | ... | e.g., 50% (non-negotiable) | [Name + Perf-Review Tie-In] |

## 5. Kickoff (Weeks 1–2) & Post-Disbandment Adoption Metrics
- **Week 2 Deliverable:** Detailed execution plan (milestones, owners, dependencies, working agreements).
- **Adoption Metrics (Tracked by Sponsor post-disbandment):** [e.g., % services onboarded, incident MTTR/SLO coverage].
```

*(Note: ETFs can be tiny — even 2–3 people dividing parallel tracks like tooling/automation + team workshops — and pair seamlessly with a **TPM** when schedule and cross-functional dependencies dominate.)*

---

## 2. The 8 ETF Pitfalls & Concrete Mitigations

| # | Pitfall | Why It Happens | Concrete Mitigation |
| --- | --- | --- | --- |
| **1** | **Selecting the "Wrong" People** | Picking by title/availability instead of real skills, home-team influence, and can-do autonomy outside formal reporting lines. | **Interview prospective members** for hands-on delivery & influence. Lock a **non-negotiable `%` time commitment** with their line manager factored into home-team sprint capacity (never make ETF unpaid overtime). |
| **2** | **"Home Team" Sabotage** | Line managers pull ETF members back for "urgent" local tasks; members feel torn loyalties. | Tie a significant slice of members' **performance-review objectives** to ETF success. Sponsor runs brief regular check-ins with line managers. Publish concise org-wide progress updates to create positive peer pressure. |
| **3** | **Slow Start / Analysis Paralysis** | Diverse members struggle to gel or over-analyze a vague scope. | Time-box an intense **1–2 week kickoff phase** with one mandatory output: an execution plan with milestones, owners, dependencies, and working agreements. Ship small incremental wins immediately. |
| **4** | **Scope Creep / "Gold Plating"** | Stakeholders pile extra nice-to-haves onto a working group, destroying the "ephemeral" timeline. | Empower the ETF Lead to say **no** using the written Out-of-Scope border. Require **formal Executive Sponsor approval** for any scope expansion (deliberate friction preserves focus). |
| **5** | **Burnout / Loss of Momentum** | Sustained high intensity — especially alongside home-team juggling — drains energy on multi-month missions. | Build lighter recovery intervals into >2-month ETFs, visibly celebrate milestones, monitor workload continuously, and enforce home-team capacity boundaries. |
| **6** | **Knowledge Evaporation After Disbandment** | Learnings, rationale, and tribal context disappear the day the team dissolves. | Bake documentation (decisions, code, configs, runbooks) into tasks **from Day 1**. Embed **Receiver Team** members inside the ETF early; reserve explicit pre-disbandment time for shadowing and handover workshops. |
| **7** | **Deliverable Doesn't "Stick" (Zero Adoption)** | ETF ships in isolation and tosses the tool/standard over the wall to unwilling teams. | Involve target consumer teams **throughout** the ETF lifecycle (pilot with a motivated guinea-pig team first). Assign post-disbandment **adoption metrics** explicitly to the Executive Sponsor. |
| **8** | **Premature or Delayed Disbandment** | Dissolving before adoption embeds, OR lingering forever until the ETF morphs into a standing Technical Committee. | Anchor closure strictly to the **measurable DoD** and hard target date; review monthly whether DoD is met or formally requires change control — then **actually delete the recurring meetings** and celebrate closure. |
