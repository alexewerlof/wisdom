# Workshop Facilitation, Pitches & Human Boundaries

Run Service Level Modeling as part of a **Resilient Architecture Assessment** — never as bureaucratic dashboard paperwork. Good SLIs fail in organizations not because teams lack tools, but because they skip stakeholder alignment and measure what is easy rather than what hurts consumers and the business.

---

## 1. Division of Labor: Agentic Skill vs. Human Work

Moving from lightweight ("wishy-washy") workshop drafts to real operational accountability requires human ownership that no AI skill can supply.

- **A skill SHOULD:**
  - Facilitate the workflow step-by-step and draft tailored stakeholder pitches.
  - Construct and critique the **Failure Matrix** (Consumers/Tasks × Providers/Services).
  - Push back on root-cause, vanity, or out-of-the-box vendor convenience metrics.
  - Guide metric-to-SFI/SLI conversion and translate technical metrics into business-impact questions.
  - Link high-cost failure intersections to `slo-error-budgets`, `sre-practices`, and `resilient-architecture-patterns`.
- **A skill MUST NOT:**
  - Pretend to interview real consumers on the team's behalf.
  - Fabricate business cost tolerances or invent arbitrary SLO targets (e.g., `"99.95% sounds right"`).
  - Treat generated YAML/SLI specs as "done" without human on-call ownership, Legal/Marketing SLA alignment (where applicable), and architectural follow-through.

---

## 2. Pre-Workshop Pitches (Anchor the Room First)

Before opening a grid or discussing metrics, frame *why* everyone is in the room.

### Pitch to Engineers (AI-Era Accountability)
- **Core thesis:** In an era where **AI writes most of the code, AI can never be accountable**.
- **Unique human value:** Your value as an engineer is being *in charge* of what AI produces — using it to build **technical solutions for human problems**. Understanding consumer pain, business trade-offs, and real-world accountability cannot be handed off to AI.
- **Bridge the business gap:** "Business" often feels arcane and uncomfortable to engineers. Frame the session as bringing **clarity**: connecting day-to-day technical work directly to real consumers and business purpose.

### Pitch to Leadership (Accountability & Decisions)
- **Core thesis:** Leaders are ultimately **accountable** for the services their teams provide.
- **Two concrete payoffs:** Good SLIs and SLOs (1) set explicit, shared **expectations** across consumers, teams, and executives, and (2) produce reliable **data for data-driven decisions** (reliability vs. feature delivery, staffing, vendor choices, architecture investment).
- **Set honest expectations upfront:** Measuring the *right* thing may require real development work (not just enabling vendor defaults) and ongoing operational ownership so the effort does not become shelfware.

---

## 3. Face-to-Face Consumer Contact

Whenever feasible, sit **actual consumers** across from engineers in the workshop. For many engineers, this is the first time they hear firsthand how unreliability is perceived — displacing internal assumptions with real task consequences.

Remember that **Consumer** includes **internal teams** (e.g., developers using an Internal Developer Portal or shared platform), B2B technical integrators, and domain experts (e.g., doctors), not just external retail end users.

Ask consumers directly:
- *"What were you trying to achieve when using this service?"*
- *"How do you know when it fails?"*
- *"What happens to your task — and what do you fall back to — when it breaks?"*

---

## 4. Crowdsourcing Metrics & Fighting Cognitive Avoidance

Crowdsourcing symptom-based metrics is the heaviest investigative step of the workshop. Expect and explicitly call out **cognitive avoidance**: human minds gravitate toward familiar, zero-effort defaults (CPU, memory, disk, or out-of-the-box Datadog/Grafana metrics) rather than hard-to-instrument business symptoms.

| Pitfall / Habit | Why It Breaks Modeling | Required Pushback |
| :--- | :--- | :--- |
| **Root-cause metrics** (CPU, RAM, disk, pod restarts) | You cannot enumerate all root causes in advance; real incidents combine multiple unexpected causes. | *"When that happens, what symptom does the consumer experience?"* Keep infra metrics for RCA only. |
| **Vendor-default convenience bias** (OOTB Datadog/Grafana) | Easy defaults rarely reflect business impact, creating noisy alerts engineers dismiss. | Call out convenience bias. Budget real dev effort — even dedicated instrumentation systems — for **high alert precision**. |
| **Microservice = "Service"** | Optimizes isolated internals while missing broken end-to-end tasks. | Redefine **Service** as the **logical product feature** solving a consumer problem. |
| **"We have no end users"** (platform/portal teams) | Skips consumer discovery entirely. | Map **internal dev teams** as consumers; trace blocked deploys and lost engineering hours. |
| **Leading with positive uptime math** (*"How many nines?"*) | Triggers arbitrary guessing detached from cost or risk. | Flip to **SFI & Error Budget**: ask for acceptable *failure cost* (currency, lost contracts) first. |
| **Treating specs as the finish line** | Produces wishy-washy shelfware with no behavioral change. | Name downstream owners: burn-rate alerts, on-call rotation, Legal/Marketing SLA review, architecture plan. |

---

## 5. Failure-First Conversion & `srvlvl.com` Handoff

Once symptom-based metrics are vetted, keep the room in **failure-first / cost framing** (`SFI = 1 - SLI`, `Error Budget = 1 - SLO`):

1. **Metric → SFI/SLI (Step 6):** Pick an evaluation window and define bad/good events vs. total valid events to turn a raw scalar stream into a percentage. Use **`srvlvl.com`** to structure and verify the conversion.
2. **Cost Tolerance → Error Budget / SLO (Step 7):** Ask business stakeholders and PMs: *"How much of this failure — in dollars, lost contracts, or other tangible units — can the business tolerate in this window?"* Use the **cost-tolerance slider in `srvlvl.com`** to translate that ceiling into the SLO/error budget percentage. *(Bonus: watching leaders weigh cost vs. risk builds business literacy for engineers firsthand.)*
3. **Close the Accountability Loop (Step 8):**
   - Wire **burn-rate alerts** and assign **on-call ownership** (`slo-error-budgets`, `sre-practices`).
   - Align with **Legal and Marketing** before turning internal SLOs into external **SLAs**.
   - Remediate high-cost Failure Matrix intersections with **`resilient-architecture-patterns`** rather than optimizing randomly.
