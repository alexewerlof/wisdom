# Documentation, Training & Knowledge Sharing

---

## 1. Documentation

Good documentation turns on-the-job experience into knowledge available to the entire organization. In SRE, documentation is critical because incident response, on-call rotations, and reliability practices depend on shared, discoverable knowledge.

### Five Types of Documentation

| Type | Purpose |
| --- | --- |
| **Reference** | Precise, complete descriptions of systems, APIs, or processes |
| **Design** | Architecture decisions, trade-offs, and rationale *(pairs with `decision-record` / `tdd`)* |
| **Tutorials** | Step-by-step guides for learning *(best written during onboarding)* |
| **Conceptual** | Broad explanations for a wide audience, prioritizing clarity over strict completeness |
| **Landing pages** | Entry points that organize and link to other documents |

> **Singular Purpose Rule:** Each document should have **one** purpose. Avoid mixing types — a tutorial that also tries to be a reference confuses both novices and experts.

### What Makes Documentation Good

Good documentation balances three parameters (though rarely maximizing all three in a single document):
- **Completeness:** Covers the full scope of the topic.
- **Accuracy:** Factually correct and up to date.
- **Clarity:** Understandable to the intended audience.

Know your audience, write for them, and keep documents short and clear.

### SLO Documentation (Service Level Documents)

SLO definition documents are particularly important (see the SLD template in **`slo-error-budgets`**) and should include:
- Ownership and definition status (with dates)
- Service overview
- SLO definitions (human-readable and technical query/math)
- Rationale for each target
- Revisit schedule
- Error budget policy
- External links to dashboards and runbooks

Use templates for consistency across teams, and store docs in a discoverable central repository (wiki or docs-as-code).

### Maintaining Documentation

- Define clear guidelines for updating and editing documents.
- **Assign explicit ownership:** Undocumented ownership guarantees staleness.
- **Outdated documentation is worse than no documentation**, especially for new team members.
- Harness onboarding: new team members updating docs combine fresh eyes with senior review.

---

## 2. Training & Knowledge Sharing

Training and knowledge sharing turn individual on-the-job experience into organizational capability, reducing reliance on tribal knowledge and single points of failure.

### Learning Pathways

Effective SRE training combines structured learning with hands-on experience:
- **Concrete, sequential learning experiences:** Structured paths (e.g., *"how a query enters the system"*) that build understanding layer by layer.
- **On-call learning checklists:** Documented lists of technologies, concepts, and procedures new on-call engineers must understand.
- **Shadowing:** Observing experienced on-call engineers before going on-call independently — a crucial rite of passage.
- **Continuous education:** Even seasoned SREs need ongoing learning as systems evolve.

### Knowledge-Sharing Practices

- **Documentation scales better than one-to-one help:** Written knowledge is discoverable and reusable.
- **[Playbooks](./incidents-and-playbooks.md#2-playbooks)** capture operational procedures so any team member can respond to incidents.
- **Postmortems** share incident lessons across the entire organization.
- **Canonical sources of information** (style guides, code review standards, testing guidelines) reduce ambiguity, though they require ongoing maintenance.

### Mentoring & Teaching

Teaching and mentoring are vital leadership skills in SRE. Organizations should recognize and reward engineers who:
- Broaden their own expertise and share it with others.
- Mentor new team members inside a [psychologically safe](./culture-and-buy-in.md#3-psychological-safety) environment.
- Write and maintain high-quality documentation.

Having new team members update playbooks and documentation during onboarding is a high-leverage pattern — pairing fresh eyes with senior review.
