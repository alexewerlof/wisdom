---
name: prr
description: >-
  Production Readiness Reviews (PRRs) and operational launch governance modeled
  on Google's SRE engagement model. Use when auditing a service before launch
  for P0 blockers, onboarding services to on-call or SRE support, evaluating
  operational maturity, or setting up org-wide PRR governance paired with TDDs,
  ADRs, and a Tech Radar.
---

# Production Readiness Review (PRR)

A **Production Readiness Review (PRR)** evaluates whether a service can safely serve production traffic — or audits an existing system's operational maturity — evolving from pre-launch reviews to **Early Engagement (`tdd`)** and **paved platform defaults (`tech-radar`)**.

## Core Philosophy

### Operational Launch Gates

- **Clear `NO-GO / BLOCKED` verdict discipline (evidence over checkboxes).** Never rubber-stamp verbal "Yes" assurances or magic cloud claims (*"Kubernetes handles zero downtime"*). Every `Pass` requires a verifiable artifact link (dashboard, alert rule, load test, runbook, IaC). Classify every gap strictly:
  - **P0 Launch Blocker:** Holds production launch until fixed (or explicit accountable executive waiver).
  - **P1 Fast-Follow:** Named owner + hard post-launch deadline.
  - **P2 Accepted Risk:** Documented and signed off by the accountable service owner.
- **On-Call, Runbooks & Bus-Factor Check:** Flag single-person heroics (e.g., *"Bob knows how to restart it"*) as a P0 blocker. Require registered service ownership, on-call rotation/escalation, prod access + game-day walkthrough, blameless postmortems, and **tested runbooks/playbooks linked directly to every paging alert**.
- **Consumer SLIs/SLOs & Burn-Rate Alerts (reject CPU-only vanity dashboards):** A Grafana CPU/memory chart is *not* production observability. Require user-centric SLIs (availability, latency percentiles, correctness), dependency-feasible SLOs + error budget policy, golden signals + PII-free structured logs/traces, and symptom-based **multi-window SLO burn-rate alerts**.
- **Release Safety, Rollback & Overload Protection:** Require automated CI/CD progressive rollouts (**canary / blue-green**), a **fast, tested rollback** (safe for DB/config changes), **load/stress testing at ≥ 2× expected peak**, explicit timeouts/retries+jitter/circuit breakers/rate limits/load shedding, and zero unmitigated Single Points of Failure (SPoFs).
- **Multi-Tenant Security & Tested Backup Drills:** Verify least-privilege IAM & strict tenant isolation, secret store + rotation (never hardcoded), TLS/mTLS + encryption at rest + PII/compliance audit logs, RPO/RTO + **executed backup restore drills** *(untested backups do not count)*, and an approved `decision-record` for any non-*Adopt* `tech-radar` component.
- **Scale via paved roads & proportionality:** Match rigor to Tier 1–4 criticality; move recurring PRR fixes into shared platform defaults (`tech-radar` *Adopt*).

## Reference Library (Progressive Disclosure)

Use the core rules below directly for fast answers; open at most 1–2 references matching your exact task (check `~tok` sizes).

| Topic | Reference File | Size | When to Read |
| --- | --- | --- | --- |
| **Document Ecosystem** | [document-ecosystem.md](./references/document-ecosystem.md) | `~881 tok` | Connecting `prr` with `tdd`, `decision-record`, `tech-radar`, and SLDs. |
| **AI-Era Guidelines** | [ai-era-guidelines.md](./references/ai-era-guidelines.md) | `~722 tok` | Enforcing evidence-backed audits and preventing checkbox theater. |
| **PRR Checklist** | [checklist.md](./references/checklist.md) | `~1,528 tok` | Walking all 8 operational categories (30s Readiness Card + Remediation Log). |
| **Process & Engagement** | [process.md](./references/process.md) | `~779 tok` | Designing Simple PRR → Early Engagement → Platform governance and the 6 PRR phases. |
| **FAQ & Pitfalls** | [faq.md](./references/faq.md) | `~748 tok` | Handling launch pressure, risk waivers, legacy audits, and avoiding bureaucracy. |
| **Quality Rubric** | [rubric.md](./references/rubric.md) | `~557 tok` | Auditing a completed PRR for rubber-stamping and unmitigated launch blockers. |

## Workflow 1: Auditing a Service for Production Readiness

1. **Gather context & check proportionality.** Review linked `tdd`, `decision-record`s, SLD, `tech-radar` exceptions, and service Tier (1–4). Tag missing artifacts `[DATA NEEDED]`.
2. **Audit across the 5 core launch domains** *(Full 8-section checklist: [checklist.md](./references/checklist.md))*:
   - **On-call & Runbooks:** Bus factor > 1, rotation/escalation, alert-linked playbooks?
   - **SLIs, SLOs & Alerting:** Consumer SLIs + burn-rate alerts (reject CPU-only monitoring)?
   - **Resilience, Rollback & Load:** Canary/blue-green deploys, tested rollback, ≥ 2× peak load test, timeouts/circuit breakers/SPoFs?
   - **Security & Data Durability:** Multi-tenant isolation, secrets, encryption/PII, **tested backup restore drill**?
   - **Stack Alignment:** Non-*Adopt* tech backed by ADR + operational skill?
3. **Deliver decisive verdict & prioritized remediation.** Lead with `NO-GO / BLOCKED (N P0 gaps)` | `READY FOR PRODUCTION` | `INCOMPLETE EVIDENCE`, separate **P0 Launch Blockers** (must fix before launch) from **P1 Fast-Follows** and **P2 Accepted Risks**, and suggest companion skills (`service-level-modeling`, `slo-error-budgets`, `sre-practices`) where relevant.

## Workflow 2: Establishing Org-Wide PRR Governance

1. **Pick maturity stage:** Start with **Simple PRR** for Tier 1–2 launches, shift left to **Early Engagement** during `tdd` reviews, and graduate to **Frameworks & Platforms** paved roads *(Deep dive: [process.md](./references/process.md))*.
2. **Calibrate by criticality tier** and feed recurring P0 gaps back into `tech-radar` and platform backlogs so teams get readiness by default.

## Output Discipline (SLM-Friendly)
- **Budget ~500 words** unless the user explicitly asks for a full document: open with a 1–2 line verdict, then give **one compact section per part of the request, in the user's order**, so nothing is cut off. Prefer bullets; keep any table to ≤3 columns × ≤6 rows.
- **Answer directly from this file** when no deeper template/spec is needed. Never narrate opening files, emit tool-call markup, or cite these instructions or their internal numbering — name the concepts themselves.
- **Tag missing facts** `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` instead of guessing, and close with 1–2 relevant companion skill names when another domain applies.
