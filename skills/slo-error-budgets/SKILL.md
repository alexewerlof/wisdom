---
name: slo-error-budgets
description: >-
  Define Service Level Objectives (SLOs), error budgets, SLA boundaries,
  multi-window burn-rate alerts, and Service Level Documents (SLDs). Use when
  picking SLO targets (10x/9 cost), rolling vs. fixed compliance windows,
  separating internal SLOs from legal SLAs, or replacing noisy static threshold
  alerts.
---

# SLOs, SLAs, Error Budgets & Burn-Rate Alerting

Turn consumer-boundary SLIs into **realistic SLO targets**, **safe legal SLA buffers**, **concrete error budget allowances**, and **multi-window burn-rate alerts**.

## Core Philosophy & Formula Card

- **Never 100% — ~10× cost per nine:** Change is the #1 enemy of reliability, yet teams must ship. Each extra `9` cuts allowed downtime 10× and raises reliability cost ~**10×**: `99%` = 7h15m/mo, `99.9%` = 43m/mo, `99.99%` = 4m21s/mo, `99.999%` = **26s/mo (~5m/yr)** — shorter than monitoring lag or human paging. Reject arbitrary 5-nines; anchor in consumer pain, baseline SLS, and dependency limits.
- **Internal SLO strictly tighter than External Legal SLA:** Internal teams use **SLOs**, never SLAs. An **SLA** is a simpler external legal/business contract (credits/refunds) aligned with **Legal and Marketing** and derived from the SLO with conservative **buffer/headroom** so internal alerts fire well ahead of contractual breach.
- **Error Budget % vs. Allowance:** `EB% = 100 − SLO` (relative) · `Allowance = valid_events_or_timeslices × (EB% / 100)` (concrete units watched by alerts). Anchor error budgets in **tangible failure cost** (currency/dollars, lost contracts) before inverting to SLO % — use the cost-tolerance slider at **`srvlvl.com`** to calibrate interactively. Evaluate `SLS >= SLO` (met) vs. `SLS < SLO` (breached), backed by an agreed **Error Budget Policy** (e.g., pause features, prioritize reliability).
- **Compliance Window & `noData`:** Pick **Rolling `28d`** (4 weekends + 4 work-weeks for weekly seasonality), **Rolling `30d`** (subscriptions), or **Fixed `Monthly`/`Quarterly`** (billing/finance); shorter windows stop huge single-chunk outage dumps. Set `noData: true` (assume success on scrape gaps, pragmatic default) or `noData: false` (silence = failure).
- **Multi-Window Burn-Rate Alerting:** Unalerted SLOs are OKRs; alerting only at `100%` exhaustion is too late. Replace noisy static thresholds (`>1% over 1m`) with paired **Long + Short (~1/12th)** windows so burn is sustained AND active now: **Fast Page** `1h/5m`, **Slow Ticket** `6h/30m` (`1×` = full window; `2×` = half). Pair every paging alert with a playbook (`sre-practices`).
- **Living SLD:** Start small (1 service, 1–3 SLOs), name the **Service Owner** (Knowledge, Mandate, Responsibility), and set a **revisit schedule**.

## Reference Library (Progressive Disclosure)

Use the core rules below directly for fast answers; open at most 1–2 references matching your exact task (check `~tok` sizes).

| Topic | Reference File | Size | When to Read |
| --- | --- | --- | --- |
| **Reliability Ecosystem** | [reliability-ecosystem.md](./references/reliability-ecosystem.md) | `~626 tok` | Handoffs to `service-level-modeling`, `sre-practices`, `tdd`, `prr`. |
| **SLOs, Windows & `noData`** | [slo-and-targets.md](./references/slo-and-targets.md) | `~1,477 tok` | Nines, Rolling vs. Fixed windows, forgiveness, SLS, `noData`. |
| **SLAs vs. SLOs** | [sla.md](./references/sla.md) | `~682 tok` | Internal SLO vs. legal SLA headroom, SRE/Legal roles. |
| **Error Budgets & Burn** | [error-budgets-and-burn-rate.md](./references/error-budgets-and-burn-rate.md) | `~836 tok` | EB% vs. Allowance math, `1×`/`2×` burn, event vs. time sensitivity. |
| **Burn-Rate Alerting** | [alerting.md](./references/alerting.md) | `~915 tok` | Multi-window (Long + 1/12th Short) alert policy pseudo-code. |
| **Multi-Tier & Tooling** | [advanced-slos-and-tooling.md](./references/advanced-slos-and-tooling.md) | `~1,849 tok` | Multi-Tiered SLOs (`1d`/`7d`/`30d`), cross-team splits, vendor traps. |
| **SLD Template** | [sld-template.md](./references/sld-template.md) | `~1,022 tok` | Full Service Level Document with owner, math, alerts, revisit date. |
| **Ownership & Iteration** | [ownership-and-iteration.md](./references/ownership-and-iteration.md) | `~523 tok` | Ownership Trio (K/M/R), start-small scope, revisit cadence. |
| **Quality Rubric** | [rubric.md](./references/rubric.md) | `~888 tok` | Auditing proposed SLOs, SLAs, error budgets, alerts, or SLDs. |

## Workflow: From Meaningful SLIs to Actionable SLOs & Alerts

Verify the input SLI measures a **consumer-visible symptom** over **valid events** first (else run **`service-level-modeling`**).

1. **Set Target, Window & `noData`:** Sanity-check target against baseline SLS, **10×/9 cost**, and serial dependencies (`resilient-architecture-patterns`). Use **Multi-Tiered SLOs** (threshold cliffs, segmented reads/writes, or `1d`/`7d`/`30d` windows) where a blanket target hides risk; split cross-team journeys by **Responsible for Control**. Pick Rolling vs. Fixed window and `noData`.
2. **Separate SLA Buffer & Size Allowance:** Keep any external **SLA** looser and simpler than the internal SLO. Compute concrete **Allowance** (`requests` or `minutes`/window) and agree on the **Error Budget Policy** with Product/Leadership.
3. **Wire Multi-Window Burn-Rate Alerts:** Draft Long + Short (`1/12th`) fast/slow burn policies (event-based SLIs detect spikes faster than time-based). Audit vendor SLO quirks (hidden short windows, `100%` defaults, missing `28d`, accepting `100%` SLOs) and link every paging alert to a playbook. *(Deep dive: [alerting.md](./references/alerting.md))*
4. **Publish SLD & Revisit Schedule:** Record owner, math, rationale, SLA headroom, allowance/policy, alert/playbook links, and revisit cadence. *(Template: [sld-template.md](./references/sld-template.md))* Hand off to **`sre-practices`** or **`prr`**.

## Output Discipline (SLM-Friendly)
- **Budget ~500 words** unless the user explicitly asks for a full document: open with a 1–2 line verdict, then give **one compact section per part of the request, in the user's order**, so nothing is cut off. Prefer bullets; keep any table to ≤3 columns × ≤6 rows.
- **Answer directly from this file** when no deeper template/spec is needed. Never narrate opening files, emit tool-call markup, or cite these instructions or their internal numbering — name the concepts themselves.
- **Tag missing facts** `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` instead of guessing, and close with 1–2 relevant companion skill names when another domain applies.
