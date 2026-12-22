# The 6 Archetypes of Broken Ownership

Whenever **Knowledge (K)**, **Mandate (M)**, and **Responsibility (R)** are split across different people or teams, one of six predictable failure archetypes emerges. Notice that these archetypes almost always appear in **complementary pairs** (e.g., a *Monkey with a Gun* manager creates *Foot Soldier* engineers; *Teenager* developers create *Baby Parent* ops teams).

---

## Diagnostic Matrix

| # | Archetype | Has | Missing | Classic Real-World Scenario | Systemic Consequence | Structural Fix |
| --- | --- | --- | --- | --- | --- | --- |
| **1** | **Monkey with a Gun** | **M** | K, R | Top-down manager or Ivory Tower Architect dictating tools, deadlines, and architectures without understanding system nuances or carrying the pager. | Micromanagement, reckless tech bets, demoralized builders, top talent quits. | Push decisions closer to builders via tiered **`decision-record`**s; require decision-makers to stay close to code/on-call or surrender mandate. |
| **2** | **Foot Soldier** | **K + R** | M | Skilled engineers who know the system and get paged at 3 AM, yet must beg committees or managers for permission to refactor, deploy, or pick tools. | Learned helplessness; top engineers leave; remaining leaders complain *"I'm running a kindergarten."* | Transfer real decision mandate to the team (*Turn the Ship Around*); align autonomy via clear SLOs and strategy instead of gatekeepers. |
| **3** | **Baby Parent** | **R** | K, M | Central IT Ops, NOC, or "SRE" team stuck cleaning up incidents for black-box services they didn't build and cannot change. *(DevOps-as-rollback vs. SRE-as-fix-forward.)* | Alert fatigue, slow triage, permanent burnout, zero architectural root-cause learning. | End delegated on-call; transition product teams to own production + on-call while central SRE shifts to enabling/tooling (**`sre-practices`**). |
| **4** | **Teenager** | **M + K** | R | Feature developers enjoying full autonomy to ship bold changes and toss code "over the wall" to QA/Ops with zero on-call accountability. | Finger-pointing (*"not my fault"*), recurring production bugs, disconnect from real user/business impact. | Put builders on-call for their own services and tie their roadmap explicitly to consumer-visible **SLOs & error budgets**. |
| **5** | **Coma** | **K** | M, R | Seasoned insiders or domain experts excluded from decision rooms and stripped of agency — brain disconnected from muscles. | Passive disengagement, quiet quitting, invisible loss of institutional wisdom. | Bring domain experts into participatory ADRs and ephemeral taskforces; grant scoped mandate so knowledge turns into action. |
| **6** | **The Gambler** | **M + R** | K | Isolated ops/infra team or non-technical executive holding both power and accountability while excluding developers from production visibility and context. | Decisions made by gut feel and fear; extreme conservatism/bottlenecks; broken trust between Dev and Ops. | Break down access walls (give builders production observability & shared postmortems); pair leaders with real technical ground truth. |

---

## Diagnostic Pro-Tips

- **Always search for the mirror pair:** If you hear engineers complaining like **Foot Soldiers**, ask *who* is acting as the **Monkey with a Gun**. If central ops feels like a **Baby Parent**, expose which builders are operating as **Teenagers**.
- **Never fix broken ownership with another process:** Adding a CAB, ticket queue, or central QA team to manage a *Teenager / Baby Parent* split only deepens the wall and adds delay. Restore the full K/M/R triad inside the owning team first.
