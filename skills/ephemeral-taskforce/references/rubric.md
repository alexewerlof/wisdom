# Committee & Ephemeral Taskforce Audit Rubric

Run this audit when evaluating a standing technical committee/board OR reviewing a draft Ephemeral Taskforce (ETF) Charter before kickoff.

---

## Blockers (Must Fix)

1. **Disguised standing committee (no measurable DoD or end date)?**
   - *Fail if:* Charter has vague ongoing goals (*"improve architecture quality"*, *"govern standards"*) with no concrete Definition of Done, target end date, or disbandment trigger.
2. **Wrong organizational tool for the scope?**
   - *Fail if:* Spins up an ETF for work that cleanly fits inside one person/team, OR uses a "temporary" ETF to mask permanent operational ownership that actually requires a reorg or platform team.
3. **No named permanent Receiver Team?**
   - *Fail if:* Nobody is designated (and ideally embedded in the ETF) to own, maintain, and evolve the resulting systems/processes after disbandment.
4. **Unprotected "side-of-desk" staffing (home-team sabotage risk)?**
   - *Fail if:* Members are volunteered without signed line-manager `%` capacity allocations deducted from home-team planning and reflected in performance expectations.
5. **Advisory-only composition lacking home-team mandate or hands-on chops?**
   - *Fail if:* Group consists of detached managers/architects who only write recommendations for "other teams" to implement instead of builders who hold real mandate over affected systems.

---

## Warnings (Execution Risks)

1. **Missing explicit Out-of-Scope & change-control gate?** Flag charters where the ETF lead lacks sponsor-backed friction to reject scope creep.
2. **No Week 1–2 kickoff deliverable?** Flag multi-month ETFs launching without a time-boxed kickoff producing milestones, owners, and working agreements.
3. **No guinea-pig / consumer co-design?** Flag org-wide rollouts designed in secret without early pilot teams validating adoption friction.
4. **Sponsor disappears at disbandment?** Verify the Executive Sponsor remains accountable for post-disbandment adoption metrics.

---

## Audit Output Format

1. **Governance Verdict:** `SHARP ETF — READY TO LAUNCH` | `ZOMBIE COMMITTEE — DISMANTLE/CONVERT` | `BLOCKED (N charter gaps)`
2. **Blockers:** Missing DoD/end-date, missing Receiver Team, unprotected home-team capacity, or TCLC decay stage (1–7).
3. **Concrete Charter / Exit Fixes:** Specific edits to scope, staffing sign-off, handover plan, or committee shutdown steps.
4. **Companion Handoffs:** Point to **`tech-strategy`** (aligning the WHY), **`decision-record`** (handling ongoing decisions without a committee), or **`org-topology-design`** (if permanent ownership is needed).
