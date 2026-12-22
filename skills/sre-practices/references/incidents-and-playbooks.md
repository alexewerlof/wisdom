# Incidents & Playbooks

---

## 1. Incidents

An **incident** occurs when a service fails to meet its expected level of reliability, causing user impact. While *incident* is an internal operational term, customers experience it as **unreliability**. Ultimately, user happiness is what matters — **users care about reliability, not incident counts**.

### Reliability, MTTF & MTTR

Reliability is a function of:
- **Mean Time to Failure (MTTF):** How long the service runs before failing.
- **Mean Time to Repair (MTTR):** How quickly the service recovers from a failure.

Reducing MTTR directly improves reliability. **Playbooks produce roughly a `3×` improvement in MTTR.**

### Effective Incident Response

- **Clear command structure:** Defined roles and responsibilities during the incident.
- **Record debugging and mitigation steps:** Builds an accurate timeline for the postmortem.
- **Declare incidents early and often:** Err on the side of declaring; it is easier to downgrade an incident than to recover lost time.
- **Blameless postmortems:** Crucial for organizational learning — focus on process and system improvements, never on blame.

### Relationship to Service Levels & Safety

- Incidents directly consume the **error budget allowance**. The faster an incident is resolved (lower MTTR), the less allowance is burned.
- SLO-based alerting is designed to notify responders of incidents threatening the error budget allowance *before* it is exhausted.
- [Psychological safety](./culture-and-buy-in.md#3-psychological-safety) is essential during incidents — responders must feel safe raising concerns, admitting mistakes, and suggesting improvements without fear of penalty.

---

## 2. Playbooks

**Playbooks** are pre-written, step-by-step response procedures for known incident scenarios. They capture operational knowledge so that *any* responder — not just the most experienced team member — can mitigate an issue effectively.

### Why Playbooks Matter

- **Reduce MTTR (~3×):** Eliminates guesswork during incidents.
- **Reduce cognitive load:** Stress impairs judgment during an outage; a playbook gives responders a clear path to follow.
- **Enable broader on-call participation:** Good playbooks allow more team members to participate confidently in on-call rotations.

### Writing Playbooks

- **Start simple and iterate:** A partial playbook is far better than none.
- **One playbook per paging alert:** Every alert that pages a human must have a corresponding playbook entry.
- **Cover the essentials:** Document symptoms, diagnostic steps, mitigation actions, and escalation paths.
- **Link operational context:** Include direct links to relevant dashboards, logs, and runbooks.

### Keeping Playbooks Current

- Review and update playbooks after **every incident** during the postmortem process.
- Have **new team members** update playbooks as part of [onboarding](./documentation-and-training.md#2-training--knowledge-sharing), combining fresh eyes with senior review.
- Treat playbooks as living documents with **defined ownership** (see [Ownership](./ownership-and-iteration.md)).
