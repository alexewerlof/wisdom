# Landscape Mapping & NFR Audit Rubric

Run this audit on any Wardley Map, Pace Layering portfolio, build-vs-buy case, or NFR specification before funding engineering work or writing a `tdd`.

---

## Blockers (Must Fix)

1. **Map starts with internal tech instead of Users & User Needs?**
   - *Fail if:* A "Wardley Map" lists infrastructure/microservices with no explicit user anchor or visible value chain explaining *why* invisible plumbing matters to customers.
2. **Building Commodity/Product components bespoke without extraordinary justification?**
   - *Fail if:* Team plans to build auth, logging, basic compute, or standard SaaS capabilities in-house while starving actual Custom-Built/SOD differentiators.
3. **Blanket SLO / release governance across SOI, SOD, and SOR?**
   - *Fail if:* Experimental SOI features are choked by 4-nines SLOs and quarterly CAB gates, OR critical SOR bedrock shares an uncoupled rapid-change blast radius with experimental frontends.
4. **Vague, unmeasurable, or 100× speculative NFRs?**
   - *Fail if:* NFRs use subjective adjectives (*"fast, scalable, secure"*) or design for hypothetical 100× future load without verified business-scale justification (disguised Tech Bet).
5. **Starving SOR maintenance because it lacks "new features"?**
   - *Fail if:* Portfolio budget funds only visible SOI/SOD feature velocity while leaving decaying SOR foundations unmaintained.

---

## Warnings (Execution Risks)

1. **Over-cluttered map?** Flag Wardley Maps cramming >15–20 components onto one canvas instead of focusing on the contested decision.
2. **Conflating Wardley Evolution with Pace Layering?** Verify that external market maturity (component-level) is kept distinct from internal change cadence (system-level).
3. **Tight coupling across shearing layers?** Flag direct database sharing or synchronous fragile contracts tying fast SOI layers to slow SOR systems.
4. **Legacy "IT / Cost Center" framing?** In non-tech enterprises, flag strategy language treating customer-facing software as outsourced IT or applying waterfall hardware release cycles to software.

---

## Audit Output Format

1. **Landscape Verdict:** `CLEAR & STRATEGICALLY ALIGNED` | `BLOCKED (N strategic misalignments)` | `NEEDS SHARPER SEAMS`
2. **Build / Buy / Migrate / Protect Calls:** Explicit component movements on the Wardley X-axis and Pace Layer assignments (SOI / SOD / SOR).
3. **NFR & SLO Calibration:** Measurable NFR targets and suggested Pace-Layer SLO tiers.
4. **Companion Handoffs:** Point to **`tech-strategy`** (formalizing multi-quarter direction), **`tech-investment-and-debt`** (gating migrations/rewrites), **`tech-radar`** (updating org stances), or **`slo-error-budgets`** (setting exact targets and alerts).
