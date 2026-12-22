# Tech Radar FAQ & Common Pitfalls

## Frequently Asked Questions

### Does putting something in "Adopt" mean every team is *forced* to migrate immediately?
No. **Adopt** means *"strong default for new work and natural refactors."* Existing healthy services on older stacks do not need gratuitous rewrites unless there is a concrete security, cost, or maintainability reason (captured in a `decision-record`).

### Does "Hold" / "Deprecated" ban existing production services?
No — it means **"stop digging"**: do not start *new* services or features on this technology, and plan gradual migration when touching those systems.

### What if a team genuinely needs a technology not on the radar yet?
Autonomy is good; anarchy is bad. Write a **`decision-record`** framing the real problem, constraints, and comparison against existing *Adopt* options. The Forum can approve staying on the baseline, running a bounded **`poc`**, or placing the new option into **Trial / Incubation** on the radar.

### How does a Tech Radar help AI coding agents?
When engineers ask an AI coding agent to scaffold a new service, pick an HTTP/logging library, or propose infrastructure, an agent with access to the Tech Radar automatically defaults to *Adopt* choices and warns when code introduces a *Hold / Deprecated* dependency.

---

## Common Pitfalls & Mitigations

| Pitfall | How It Fails | Mitigation |
| --- | --- | --- |
| **Stale wall art** | Radar is built once in a big workshop, never updated again, and ignored within 6 months. | Tie updates directly to `decision-record` Action Points, track `last_reviewed` dates, and hold a light bi-annual pruning review. |
| **Hype-driven radar** | Engineers dump conference buzzwords into *Trial* with zero real problem or operational owner. | Require a real problem + linked `decision-record` + named operational owner before any blip enters *Trial / Adopt*. |
| **Perpetual Trial limbo** | 30 technologies sit in *Trial* for two years with nobody deciding whether they succeeded or failed. | Enforce a graduation check during periodic reviews: every *Trial* blip must either promote to *Adopt*, drop to *Hold*, or document concrete remaining criteria. |
| **100 blips in "Adopt" (no focus)** | Marking 6 different databases and 5 JS frameworks as *Adopt* destroys the entire point of paved roads. | Keep *Adopt* opinionated and narrow — typically 1–2 strong defaults per problem category, with clear guidance on *when* to pick each. |
| **Secret policing / "Department of No"** | An isolated committee dictates rings behind closed doors, causing teams to route around governance. | Curate openly via public `decision-record`s and cross-team workshops so decisions reflect real production experience, not ivory-tower theory. |
