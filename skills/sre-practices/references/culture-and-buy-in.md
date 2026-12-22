# Culture, Buy-In & Psychological Safety

---

## 1. Generative SRE Culture

SRE requires a **generative culture** — one where people actively share information, take calculated risks, and prioritize continuous improvement over blame or rigid compliance.

### Characteristics of a Generative SRE Culture

- **Blamelessness:** [Incidents](./incidents-and-playbooks.md) are learning opportunities, not occasions for punishment. **Psychological safety** is the foundation.
- **Knowledge sharing:** Information flows freely. [Documentation](./documentation-and-training.md) is valued and maintained. Training and mentoring are recognized as leadership skills.
- **Data-driven decisions:** SLOs and error budgets provide objective data for prioritization, replacing gut feelings and political arguments.
- **Iteration over perfection:** Teams [iterate](./ownership-and-iteration.md) on processes, tools, and targets rather than waiting for perfect solutions.

### Creating a Culture of SLOs

Adopting an SLO-driven culture is a **process, not a project**. Key steps:

1. **Get buy-in** from teams, stakeholders, and leadership.
2. **Prioritize work** using SLOs and error budgets.
3. **Implement SLOs starting small** — one service, a few SLIs.
4. **Use them for decision-making**, not just reporting.
5. **Iterate** on definitions, targets, and policies.
6. **Advocate** for others to adopt the practice.

Be patient; cultural change takes time. Look for small wins that demonstrate value. Frame SLO importance in terms of what the team and individuals already care about (reducing burnout, shipping with confidence, sleeping through on-call).

---

## 2. Building Stakeholder Buy-In

**Buy-in** is the commitment and alignment of teams, stakeholders, and leadership around SLOs, error budgets, and SRE practices. Without buy-in, SLOs become just another reporting metric with no real impact on decision-making.

### Who Needs to Buy In

- **Leadership:** Must support using error budgets for prioritization (e.g., halting feature work when budget is low).
- **Product Management:** Must accept that reliability work sometimes takes priority over new features.
- **Development Teams:** Must invest in defining meaningful SLIs and responding to SLO-based alerts.
- **SRE Teams:** Must commit to using the framework consistently rather than falling back to intuition.

### How to Build Buy-In

- **Start small:** Limit initial convincing to a single service or team. Success there builds credibility.
- **Speak their language:** Frame SLOs in terms of what each stakeholder already values — **fewer pages** for engineers, **predictable velocity** for product managers, **quantified risk** for leadership.
- **Show data:** Use historical SLI data to demonstrate what current reliability looks like and what an SLO would change.
- **Look for small wins:** Early successes (e.g., eliminating a noisy alert, confidently shipping a feature) build momentum.
- **Be patient:** Cultural change doesn't happen overnight. Iterate and advocate persistently.

### Signs When Buy-In Is Missing

- SLOs become compliance metrics reported on slides but never acted upon.
- Error budgets are ignored during feature planning.
- Alert fatigue persists because no one is willing to invest in SLO-based alerting.
- The organization has SLOs on paper but not in practice.

---

## 3. Psychological Safety

**Psychological safety** is the belief that one can speak up, ask questions, admit mistakes, and propose ideas without fear of punishment or humiliation. It is the foundation of a healthy SRE culture.

### Why It Matters in SRE

- **Incident response:** During incidents, responders must feel safe raising concerns, challenging assumptions, and admitting errors. **Hesitation costs error budget.**
- **Postmortems:** Blameless postmortems depend entirely on psychological safety. The goal is to learn from failures, not to assign fault.
- **Knowledge sharing:** People only share knowledge and mentor others if they feel safe doing so. A culture of fear hoards information; a safe culture spreads it.
- **Innovation:** Teams that feel safe experiment more, which is essential for iterating on reliability practices.

### Building Psychological Safety

- **Model vulnerability from leadership:** Admit your own mistakes openly.
- **Frame failures as learning opportunities**, not career-limiting events.
- **Recognize and reward** people who raise concerns or identify problems early.
- **Explicitly forbid blame-seeking behavior** in incident response and postmortem processes.
