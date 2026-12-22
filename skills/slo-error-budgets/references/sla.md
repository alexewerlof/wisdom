# Service Level Agreements (SLAs) vs. SLOs

A **[Service Level Agreement (SLA)](https://blog.alexewerlof.com/p/sla)** is a **legal layer on top of an SLO** that ties reliability commitments to contractual guarantees and consequences (such as refunds, service credits, or legal remedies).

- **External customers:** Common for third-party service providers offering paid services to external consumers.
- **Internal teams:** Inside a company, teams have **SLOs** toward each other — **not SLAs**.

Unlike SLOs, which are **internal engineering goals**, SLAs are **external promises** written into contracts. SLAs are **business and legal decisions**, not engineering ones.

---

## SLO vs. SLA Comparison

| Dimension | SLO | SLA |
| --- | --- | --- |
| **Audience** | Internal (team, organization) | External (paying customers) |
| **Nature** | Engineering target | Business / legal contract |
| **Stringency** | Typically more stringent | Often simpler, less strict (leaves headroom) |
| **Consequence** | Drives engineering & product prioritization | May trigger refunds, credits, or legal action |
| **Flexibility** | Iterated and adjusted freely | Hard to change once signed |

SLAs are often fueled by the same — or similar — SLIs as SLOs. However, SLAs are typically **much simpler** than SLOs: they rarely use percentiles or nuanced response classifications, and they do not always include complex thresholds.

---

## Headroom & SRE's Role in SLAs

Never let an external SLA be stricter than what internal SLOs can reliably defend — build conservative headroom between the internal SLO and the contractual SLA so internal alerts trigger well before any customer claim.

SRE does not typically author SLAs directly, because SLAs are business and legal commitments. Instead, SRE:

1. **Defines objective SLIs** that measure both internal SLOs and external SLAs unambiguously.
2. **Operates to prevent SLO breaches**, ensuring the organization stays safely clear of SLA penalties.
3. **Supplies empirical SLO data** (historical SLIs and error budgets) so legal and business leaders can quantify risk accurately and alert ahead of potential SLA claims.

---

## Practical Nuances

- **Watch sloppy terminology:** Many people say *"SLA"* when they actually mean *"SLO."* A genuine SLA violation can trigger refunds or even a court case for breach of contract — use the right term deliberately.
- **Be conservative in what you advertise:** Once written into a customer contract, an SLA is very difficult to relax.
- **Regulated industries:** Even where formal SLAs differ, documented SLOs and error budget governance demonstrate structured risk understanding and management to regulators, serving as evidence of due diligence.
