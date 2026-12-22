# Quality & Anti-Slop Rubric (AI Fluency & Adoption)

Run this audit on any AI upskilling program, engineering hiring rubric, coding-tool procurement decision, or org-wide AI adoption mandate.

---

## Blockers (Must Fix)

1. **Hiring Level 2 "Prompt Engineers" for Level 4–5 production engineering roles?**
   - *Fail if:* Job descriptions or interview loops test only chat prompting tricks without a **modified system-design harness exercise** (L4) or multi-component NFR/emergent-property/SLI trade-offs (L5).
2. **Promoting or hiring an Ivory Tower "AI Architect"?**
   - *Fail if:* A senior L5 AI role relies on slide decks, governance committees, and confidence rather than hands-on reasoning, Evals, consumer SLIs, and measurable system iteration.
3. **Unaddressed PM/Leadership vs. Engineering fluency chasm?**
   - *Fail if:* Level 1 leadership issues top-down *"add AI to every feature"* mandates without grounding PMs/leaders in Level 3 ROI, model limits, and *can* vs. *should* trade-offs.
4. **Standardizing an AI coding tool with blind spots on billing, lock-in, or safety?**
   - *Fail if:* Tool procurement ignores opaque shared credit pools, single-vendor lock-in (no local Ollama/SLM option for sensitive code), missing mechanically read-only `/ask` mode, hidden off-repo context files, or unsandboxed shell execution.
5. **Shipping unverified vibe code or synthetic slop as production/org work?**
   - *Fail if:* Teams generate code or documents faster than humans can read, verify, and own them — creating negative productivity ($R > W$) and unmaintainable systems.

---

## Warnings (Execution Risks)

1. **Ignoring senior unlearning friction:** Flag upskilling plans that treat adoption as tool training alone without giving experienced engineers safe sandbox time to unlearn code-centric habits.
2. **Missing "limitations" probe in Level 3 interviews:** Verify interviewers ask candidates not just which AI tools they love, but **where those tools fail and should NOT be used**.
3. **Zero cognitive-hygiene guardrails:** Check whether junior/mid engineers are encouraged to keep deliberate unassisted thinking/debugging habits so core engineering intuition doesn't atrophy.
4. **Over-hiring Level 6–7 profiles for Level 4–5 needs:** Flag product companies chasing frontier researchers or platformizers when solid L4 harness builders and L3 org literacy deliver 10× higher immediate ROI.

---

## Audit Output Format

1. **Fluency & Adoption Verdict:** `WELL-CALIBRATED` | `BLOCKED (N capability/hiring flaws)` | `HYPE-DRIVEN (RECALIBRATE)`
2. **Level Diagnosis (1–7):** Current vs. target fluency across Leadership/PM, Engineers, and Architects, highlighting any cross-role friction.
3. **Concrete Fixes:** Interview rubric adjustments, 6-criteria tool scoring, and cognitive-hygiene norms.
4. **Companion Handoffs:** Point to `ai-systems-architecture` (L4–L5 harness patterns), `staff-plus-role-design` (preventing Ivory Tower Architects), `anti-cargo-cult-transformation` (killing hype mandates), or `decision-record` (tool standardization).
