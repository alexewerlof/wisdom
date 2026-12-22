# RFC FAQ & Common Pitfalls

## Frequently Asked Questions

### Why does `work-in-writing` discourage RFCs?
Because the acronym "RFC" (*Request for Comments*) is too generic to convey intent. When every document in an organization is called an RFC, teams cram multiple independent decisions, exploratory thoughts, and detailed specs into sprawling linear docs — which then stall or get abandoned without clear ownership or formal sign-off. Purpose-built formats (`decision-record`, `poc`, `tdd`, `prd`, `six-pager`, `prr`) make expectations immediately obvious to both authors and reviewers.

### When *is* an RFC actually the right choice?
When your primary goal truly is **open-ended community feedback** on something outside specialized product/engineering templates — for instance: drafting engineering values, proposing a new career ladder, updating an incident-response handbook, or floating an early exploratory theme before you even know what concrete decisions exist.

### How do I rescue an existing bloated RFC?
1. Identify each distinct choice hidden inside the RFC and extract them into separate **`decision-record`**s (one decision per DR).
2. If there is an empirical unknown blocking progress, extract a time-boxed **`poc`**.
3. If there is a concrete service architecture buried inside, move it into a **`tdd`**.
4. Close the original RFC with a **Closing Summary** linking to the new focused documents.

---

## Common Pitfalls & Mitigations

| Pitfall | How It Fails | Mitigation |
| --- | --- | --- |
| **"Everything is an RFC"** | Architecture decisions, feature specs, and HR policies all share one fuzzy label, killing review quality. | Enforce the **Mandatory Routing Gate** ([Document Ecosystem](./document-ecosystem.md)) before drafting. |
| **"Thoughts?" syndrome** | Author shares a 6-page doc asking *"Any feedback?"* — reviewers skim and stay silent. | Require 3–5 concrete **Specific Feedback Requested** questions at the top of the RFC. |
| **Zombie RFCs (never concluded)** | Comments trickle in for 2 months, then everyone forgets what happened; people feel their review effort was wasted. | Set a hard **Comment Due Date** and require a **Closing Summary** announced publicly. |
| **Decision smuggling** | Using an informal RFC to quietly push through a major architectural or organizational decision without accountable Tier approval. | Any binding trade-off decision must go through a formal **`decision-record`** with named Approver(s). |
| **AI-padded essays** | Open-ended RFCs are magnets for verbose AI-generated essays with zero concrete stakes. | Enforce [AI-Era Guidelines](./ai-era-guidelines.md) and cut any paragraph that doesn't inform one of the stated feedback questions. |
