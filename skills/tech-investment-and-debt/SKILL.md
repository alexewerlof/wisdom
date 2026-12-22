---
name: tech-investment-and-debt
description: >-
  Separate Tech Debt from Tech Bets, filter premature optimization with the
  3T's (Thing, Time, Trade-offs) and 8 Rules of Mature Optimization, apply
  Fitting Parts, and design 10% Tech Debt Day paydown programs. Use when
  evaluating proposed rewrites, migrations, stack unifications, performance
  work, or neglected tech debt.
---

# Tech Investment, Mature Optimization & Tech Debt Playbook

Separate real investments from speculative Tech Bets, gate premature optimization, and pay down tech debt autonomously without halting delivery.

## Core Philosophy

- **Tech Debt vs. Tech Bet:** **Tech Debt** = *too little tech* (reactive; postponed to ship faster; tech lags product → pay down). **Tech Bet** = *too much tech upfront* (proactive; paid for hypothetical future scale/speed; product lags tech → **simplify & delete cruft**). **Speculative rewrites/migrations** (e.g., Python → Rust without profiled bottlenecks) are **Tech Bets, not Tech Debt**. Gate bets via **Cost of Postponing** (6–12 mo), **FAB** (`Fact` vs `[UNVERIFIED ASSUMPTION]` vs `Belief`), truth-tellers, and **<1-month demo / <3-month production**.
- **Premature Optimization Gate — The 3T's:** Premature if *any* T fails:
  1. **Thing:** Profiled bottleneck (`Fact`, not `Belief`) tied to an **outcome metric**, not vanity output?
  2. **Time:** Right stage (post-PMF, urgent now, absorbing **J-curve**; high Cost of Postponing)?
  3. **Trade-Offs:** Explicit **Control Metrics** (latency vs cost, velocity vs CFR) aligned with **Concern Priority** (`Security → Reliability → Usability → Maintainability/DX → Cost → Performance`)?
- **8 Mature Optimization Rules:**
  1. *First rule: don't* (5 Whys, *can* vs *should*, cheap UX/config fixes first).
  2. *Outcome over vanity metrics*.
  3. *Profile first & target Pareto 80/20 hot path* (not a full rewrite) with *"lagom / good enough"*.
  4. *Track Control Metrics*.
  5. *Small falsifiable experiments* (ignore sunk cost).
  6. *Diminishing-returns stop point*.
  7. *Concern Priority*.
  8. *Respect discovery timing*.
- **Fitting Parts (Ackoff's Rule) & Rewrite Gate:** Systems win on *how parts fit*, not best-in-isolation pieces. Forced single-stack upfront breeds golden hammers + monoculture SPOFs (Log4Shell); retroactive unification brings risky migrations without parity. Gate rewrites on: (1) realistic cost *range*, (2) real motivation (filter CV hype), (3) verifiable baseline benefit (else mandate a time-boxed **`poc`**).
- **Tech Debt Day (10% Autonomous Paydown Without Begging PMs):** Baseline **5 Rot Signals** (↓ MTBF, ↑ LT, ↓ Efficiency, ↑ TTR, ↑ TTFC); keep deliberate **Good Debt**, cut lazy **Bad Debt**. Skip 6-month freezes and per-ticket PM begging: protect a **10% biweekly Tech Debt Day** (never hijacked, **never skipped**), require PR-paired `tech-debt` issues, favor mob/pair sessions + tests/docs, slice multi-day debt across days or adjacent features, and track CFR/Lead Time impact.

---

## Reference Library (Progressive Disclosure)

Use the core rules below directly for fast answers; open at most 1–2 references matching your exact task (check `~tok` sizes).

| Topic | Reference File | Size | When to Read |
| --- | --- | --- | --- |
| **Strategy Ecosystem** | [strategy-ecosystem.md](./references/strategy-ecosystem.md) | ~918 tok | Routing across Pillar 4, `poc`, `decision-record`. |
| **FAB & Trade-Offs** | [fab-and-tradeoffs.md](./references/fab-and-tradeoffs.md) | ~703 tok | FAB tags, Cost of Postponing, Concern Priority. |
| **Tech Bets & 3T's** | [tech-bet-vs-debt-and-optimization.md](./references/tech-bet-vs-debt-and-optimization.md) | ~1,261 tok | 5-axis Tech Bet matrix, 3T's, Fitting Parts gate. |
| **Tech Debt Day** | [tech-debt-day-playbook.md](./references/tech-debt-day-playbook.md) | ~1,054 tok | 1-page Tech Debt Day charter, slicing, 6 keys. |
| **Audit Rubric** | [rubric.md](./references/rubric.md) | ~724 tok | Pass/fail audit for rewrites or paydown plans. |

---

## Workflow 1: Auditing a Rewrite, Migration, or Optimization

1. **Verdict & Classification:** Lead with `SOUND INVESTMENT / MATURE OPTIMIZATION` | `TECH BET — BLOCKED` | `NEEDS SMALLER POC FIRST`, classify **Tech Debt vs. Tech Bet**, and tag missing profiling `[DATA NEEDED]`.
2. **Apply 3T's, 8 Rules & Fitting Parts:** Audit Thing, Time, Trade-Offs, 3-Question Rewrite Gate, and `<1mo demo / <3mo prod`; prescribe profiling, Pareto 80/20 fixes, or a time-boxed **`poc`** + **`decision-record`**. *(Deep dive: [tech-bet-vs-debt-and-optimization.md](./references/tech-bet-vs-debt-and-optimization.md))*

## Workflow 2: Designing a Tech Debt Paydown Program

1. **Baseline Rot & Charter 10% Tech Debt Day:** Quantify rot (MTBF, LT, CFR, TTR, TTFC), separate Good vs. Bad Debt, and set a protected biweekly autonomous cadence (no PM begging), PR-paired `tech-debt` issues, mobbing, and a CFR/LT hypothesis. *(Template: [tech-debt-day-playbook.md](./references/tech-debt-day-playbook.md); checklist: [rubric.md](./references/rubric.md))* Hand off hype rewrites to `anti-cargo-cult-transformation` or migrations to `landscape-mapping`.

## Output Discipline (SLM-Friendly)
- **Budget ~500 words** unless the user explicitly asks for a full document: open with a 1–2 line verdict, then give **one compact section per part of the request, in the user's order**, so nothing is cut off. Prefer bullets; keep any table to ≤3 columns × ≤6 rows.
- **Answer directly from this file** when no deeper template/spec is needed. Never narrate opening files, emit tool-call markup, or cite these instructions or their internal numbering — name the concepts themselves.
- **Tag missing facts** `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` instead of guessing, and close with 1–2 relevant companion skill names when another domain applies.
