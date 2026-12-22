# The Ownership Trio (Knowledge · Mandate · Responsibility)

Amazon CTO Werner Vogels popularized *"You build it, you run it."* Running software is necessary, **but incomplete** — teams that run code without the authority to change architecture or prioritize reliability become glorified foot soldiers. Real quality, speed, and motivation require full ownership:

> **You build it, you OWN it.**

---

## 1. The Three Interlocking Pillars

1. **Responsibility requires Mandate:** You cannot fairly hold someone responsible for something they do not control.
2. **Mandate requires Knowledge:** You cannot wield authority effectively over a problem, system, or metric you do not understand.
3. **Knowledge requires Responsibility:** You only gain deep operational knowledge when you personally feel the consequences of your decisions (including on-call incidents).

| Element | Concrete Requirements |
| --- | --- |
| **Knowledge** | Deep grasp of (a) the **consumer problem**, (b) the **technical solution** and its failure modes, and (c) **measurement** (meaningful consumer-visible SLIs). |
| **Mandate** | Genuine **autonomy** (no gatekeeping permission slips for normal work) and **localized decision-making** decoupled from slow, high-VOD central bottlenecks. |
| **Responsibility** | Accountable for **SLOs**, **on-call incident response** (never offloaded to a black-box ops team), and operating inside a **blameless culture** where failures drive learning instead of finger-pointing. |

*Responsibility vs. Accountability:* **Responsibility** is doing the operational/engineering work to keep the service healthy; **Accountability** is owning the ultimate business, financial, or contractual consequences when it fails.

---

## 2. The Three "Bugs" of Extreme Ownership (and Their Remedies)

Full team ownership creates high autonomy — which introduces three known side effects you must actively balance:
1. **How do extremely autonomous teams stay aligned?** → Written **`tech-strategy`** and transparent **`decision-record`** processes.
2. **How is responsibility enforced objectively without micromanagement?** → Consumer-visible SLIs, Lagom SLOs, and burn-rate alerts (**`service-level-modeling`**, **`slo-error-budgets`**).
3. **How do teams survive the cognitive load of owning everything end-to-end?** → Abstraction layers, product-minded internal platforms (**`platform-strategy`**), education, generalist habits (**`org-topology-design`**), and enabling SRE (**`sre-practices`**).
