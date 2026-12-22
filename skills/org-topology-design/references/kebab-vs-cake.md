# Organization Architecture: Consumer Journeys & Kebab vs. Cake

## 1. Why Org Shape Dictates Reliability (Macro-Optimization)

- *Software architecture is a graph; the org chart is a tree.* Hidden, indirect dependencies cross org lines until production breaks.
- Every team boundary adds a **handover crack** for misunderstanding, delay, territorialism, and blame.
- **8 Incident & Delivery Vitals That Diagnose Broken Org Architecture:**
  1. Falling delivery velocity (reverse-engineering across silos)
  2. Lower Time Between Failures (TBF)
  3. Higher Lead Time (LT)
  4. Higher Change Failure Rate (CFR)
  5. Higher Time to Resolution (TTR — hunting for the owning team)
  6. Wider incident blast radius
  7. Higher ratio of **manual vs. automatic** incident detection
  8. Higher **false pages** from central ops guessing who owns a broken flow

> *There is always a good reason for a new process — and it is never about empowering human ingenuity; it is about protecting against human stupidity.* Adding headcount or gatekeeping processes to fix org-shape cracks accelerates communication overhead (Brooks's Law) without fixing the root cause.

---

## 2. Consumer Journeys (The Organizing Lens)

A **Consumer Journey** (generalized from UX *user journey* to cover both external end-users and internal developer consumers) is the high-level sequence of steps a consumer takes across channels to accomplish a goal. Notice that journeys are **non-linear** and **cross interfaces** (web ↔ mobile, docs ↔ CLI).

---

## 3. Kebab Org (Capability / Functional Silos)

Teams own narrow **capabilities or technical components** (*Front Page, Article, Search, Identity, Payment, CMS* — or *Frontend, Backend, Android*). Every consumer journey pierces multiple teams like a kebab skewer.

### The 4 Central Band-Aid Anti-Patterns Kebab Breeds
1. **Keb-UX:** Detached central UI team hired to paper over fragmented user experiences across silos.
2. **QA-bab:** Central black-box testing gatekeeper created because isolated components break on integration — becomes a release bottleneck.
3. **KebOps:** Central operations/incident team hired to chase handoff failures across feature teams — treats services as black boxes, creates false pages, and entrenches *Teenager / Baby Parent* broken ownership.
4. **Kebab "PM" (Program/Project Chasing):** Waterfall coordination chasing 6 competing backlogs with fake deadlines, rank-pulling, and late-night crunches for any new consumer journey.

### Kebab Trade-Offs
- **Pros:** Deep specialization; easier to slot junior/specialist or consultant talent; locally clean component interfaces; easier per-component headcount accounting (though misleading in isolation).
- **Cons:** Fragile consumer journeys; slow multi-team changes; Continuous Delivery degrades into *Continuous Orchestration*; fixed-headcount teams invent **fake work** (unneeded frameworks, tech bets) during lulls; tall political hierarchies; fragmented tech stacks and low engineer mobility.

---

## 4. Cake Org (Consumer-Journey Ownership + Abstraction Layers)

Teams are organized **outward** around classes of consumers (e.g., *Reader Experience Team* owns front-page → login → checkout; *CMS Team* owns editorial workflows).

### Managing Cognitive Load Without Breaking Journeys
1. **Add Horizontal Abstraction Layers Underneath (Max 2–3 Layers!):** Lower layers expose clean self-service platforms/APIs/SDKs (e.g., Web Platform, Payment/Identity SDK, Content API, Infra Platform) with clear internal consumer journeys and SLOs. *Never stack >3 internal layers* — lower teams lose sight of end users and leaky abstractions multiply.
2. **Invest in Education, Tooling (Managed SaaS / AI), and Senior Generalists.**
3. **Respect NFR Seams:** Keep wildly different security/compliance regimes cleanly decoupled (e.g., payment/auth core vs. high-velocity editorial frontend).
4. **Staff Strategically:** Put your strongest talent on (1) highest business-impact consumer-facing teams and (2) foundational lower-layer teams that many consumer teams depend on.

---

## 5. Side-by-Side Comparison & Reorg Discipline

| Dimension | Kebab (Inward-Organized) | Cake (Outward-Organized) |
| --- | --- | --- |
| **Unit of Ownership** | Features, components, or tech slices | End-to-end consumer journeys (business outcomes) |
| **Primary Optimization** | Specialization & local component autonomy | Journey reliability, speed & minimal handovers |
| **Scaling Mechanism** | Horizontal compartmentalization (smaller teams, taller hierarchy, lower eng:mgr ratio e.g. ~4.5:1) | Vertical abstraction layers (larger cross-functional teams, flatter org, higher eng:mgr ratio e.g. ~12:1) |
| **Best Talent Fit** | Specialists / SMEs / consultants | Generalists (T-, Π-, or M-shaped) |
| **Primary Risk** | Handovers, integration failures, blame games | Cognitive load & leaky abstraction layers |

*Real-world organizations are hybrids.* Before any reorg, explicitly name **what must become easier** and **what will get harder**, and commit to riding out the inevitable **J-curve productivity dip** rather than panicking into constant reorgs or layoffs.
