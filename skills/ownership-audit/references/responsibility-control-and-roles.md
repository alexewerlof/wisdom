# Responsibility vs. Control & Fixing Role-to-Title Splits

## 1. Never Be Responsible for What You Don't Control

Most real-world metrics aggregate multiple variables — only some of which a single team controls. Holding a team responsible for uncontrollable variables manufactures cynicism and gaming:
- Holding a **frontend team** responsible for e-commerce sales volume (depends on pricing, demand, inventory, backend).
- Holding a **GraphQL / BFF team** responsible for end-to-end latency when downstream APIs belong to 5 other teams.
- Holding a **central incident triage team** responsible for Time to Resolution when they lack code access or mandate to fix root causes.

### Allocating Shared Budgets Across Dependent Teams (Example: Mobile + Backend)
Suppose UX research sets an end-to-end user latency budget of **500 ms**, and actual telemetry shows:
- End-to-end user latency: `602 ms`
- Mobile app processing/render: `285 ms`
- Backend API + DB: `186 ms`
- **Uncontrolled network latency:** `602 − 285 − 186 = 131 ms`

**Step 1 — Subtract what nobody controls:** Available internal org budget = `500 − 131 = 369 ms` (vs. `471 ms` currently spent across Mobile + Backend).

**Step 2 — Evaluate explicit allocation strategies transparently with BOTH teams** (never via political muscle):
1. *Keep Backend unchanged (`186 ms`):* Mobile must shrink to `183 ms` (~36% cut).
2. *Keep Mobile unchanged (`285 ms`):* Backend must shrink to `84 ms` (~55% cut).
3. *Proportional split (`369 / 471 = 78%` each):* Mobile → `222 ms`; Backend → `145 ms`.
4. *Pragmatic / Architecture-informed (often best):* Inspect where waste actually sits (here Mobile spends `285 ms` locally while Backend is already lean at `186 ms` → e.g., Backend targets `180 ms`, Mobile takes the bulk of optimization — or if upstream refuses, consumer applies **Lagom SLO: Prepare / Share / Negotiate**).

---

## 2. The Reverse Rule: Take Control of What You Are Responsible For

When an audit reveals that Team A depends on Service X owned by Team B — and **Team A is Service X's ONLY consumer** (often a relic of past reorgs or legacy language boundaries) — eliminate the cross-team ownership crack using one of three options:

| Option | Trade-Offs | When It Fits |
| --- | --- | --- |
| **1. Move Ownership** | Team A inherits Service X as-is. Risk: engineers resist adopting unfamiliar legacy spaghetti languages. | Service X is clean, modern, or written in a stack Team A is excited to own. |
| **2. Rebuild in Team A** | Higher upfront effort and bug risk, but forces deep domain understanding of what Service X actually does. | Service X is unmaintainable legacy and needs a bounded replacement anyway. |
| **3. Merge Into Team A's Service** *(often highest ROI)* | Eliminates the microservice network hop, extra deploy pipeline, and cross-team dependency altogether — turning a whole external service into a couple of clean modules inside Team A's codebase. | Service X only existed as a separate service due to historic Conway's Law rather than genuine independent scaling needs. |

---

## 3. Fixing Role-to-Title Fragmentation

As organizations grow, they often slice one **Role** (owning end-to-end **Outcome** and **Impact**) into multiple narrow **Titles** (owning isolated **Outputs**):
- **Product sliced into:** Product Owner + Business Developer + Scrum Master + Release Manager + Product Ops.
- **Engineering sliced into:** Architect + Coder + QA + DevOps/Infra + Operations.

**Diagnostic Test:** Ask for every specialized title: *"Does this narrow slice genuinely fill 40 productive hours every week without creating handovers, gatekeeping, or fake work?"* If not, re-consolidate into cross-functional generalist roles (with AI/tooling and platform abstractions cushioning cognitive load).
