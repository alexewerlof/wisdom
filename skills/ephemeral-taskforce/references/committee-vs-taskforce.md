# Technical Committee Lifecycle (TCLC) vs. Ephemeral Taskforce (ETF)

## 1. The 7-Stage Technical Committee Lifecycle (TCLC)

Technical Committees (Architecture Boards, Tech Councils, Guild Steering Groups) almost always start with good intentions — *delegating decisions to a recurring expert meeting* — and almost always follow this predictable decay curve:

| Stage | What Happens | Warning Sign |
| --- | --- | --- |
| **1. Inception** | A few senior/vocal engineers notice a shared cross-org problem and team up. | Healthy spark — but zero exit criteria defined. |
| **2. Cadence** | They meet repeatedly to coordinate; each meeting schedules the next agenda. | Becomes a permanent recurring calendar fixture. |
| **3. Delivery** | Original problem is solved (or stalls). Healthy groups disband here — most don't. | Objective done, yet the calendar invite lives on. |
| **4. Inertia** | Meeting cost exceeds delivered value, kept alive by habit and social belonging. | *"What should we discuss this week?"* |
| **5. Expansion** | To justify existing, the TC widens scope, recruits more leaders, and emits vague manifestos/visions. | Repurposing an expensive recurring meeting for every problem. |
| **6. Dominance & Backlash** | TC acts as a self-appointed parliament demanding decisions go through it; engineers route around it or escalate the cabal. | Surveys to justify existence; skilled engineers bypass the board. |
| **7. Collapse** | Ends in one of 4 ways: (a) management kills the "shadow leadership," (b) harmless manifesto-emitting zombie, (c) productive members stop attending leaving FOMO/social stragglers, or (d) pivots to casual tech demo/lunch meetup. | Hundreds of senior engineering hours burned for zero shipped change. |

> *"Committees are, by nature, timid. They are based on the premise of safety in numbers; content to survive inconspicuously, rather than take risks and move independently ahead."* — Ferdinand Porsche

---

## 2. Structural Comparison: Technical Committee vs. Ephemeral Taskforce

| Ownership / Execution Axis | Standing Technical Committee (TC) | Ephemeral Taskforce (ETF) |
| --- | --- | --- |
| **Knowledge** | ❌ Recycles the same high-rank generalist brains for every unrelated topic. | ✅ Hand-picks the exact SMEs and hands-on builders required for *this* mission. |
| **Mandate** | ❌ Self-appointed parliament (often compensating for non-technical management). | ✅ Explicitly sponsored by leadership for one bounded mission; clear purpose prevents mandate abuse. |
| **Responsibility** | ❌ Echo chamber with *"us vs. them"* narratives blaming teams outside the room. | ✅ Problem owners, builders, and future receiver-team maintainers sit inside the ETF — no "others." |
| **Productivity** | ❌ Large, senior, indefinite weekly meetings emitting detached manifestos/playbooks. | ✅ Small, lean (often 2–6 people), laser-focused on shipped delivery, and disbanded at DoD. |

---

## 3. Scope Decision Tree: Single Team vs. ETF vs. Reorg

Before forming an ETF, check the boundaries:

1. **Fits inside one person or one existing team's ownership?** → **Do NOT form an ETF.** Assign to that owner/team directly.
2. **Spans multiple teams AND has a clear, finite end-state?** (e.g., GDPR/EAA compliance rollout, Notion → Backstage 400-service catalog migration, DORA/SLO instrumentation, unified observability rollout) → **Form an Ephemeral Taskforce (ETF).**
3. **Spans multiple teams with ongoing, permanent operational ownership?** → **Do NOT run an endless ETF.** Perform a deliberate organizational adjustment (**`org-topology-design`**) or establish a product-minded platform team (**`platform-strategy`**).
