---
name: multi-agent-reliability
description: >-
  Multi-agent reliability and AI observability guide. Use when hardening looping
  agents with Hierarchy, Blind Consensus, Adversarial Debate + Watchdog,
  Knock-out/ToT, Flow Engineering, Model Cascading, or MoA, or designing Golden
  regression evals, semantic drift monitoring, Arena SBS, granular feedback, and
  Glass Box UIs.
---

# Multi-Agent Reliability, Verification & AI Observability

Playbook for shifting looping, hallucinating LLM pipelines to predictable production workflows via **structural patterns, cross-model diversity, deterministic watchdogs, Verifier Boxes, and semantic observability**.

## Core Philosophy

- **Anti-anthropomorphism — force correctness structurally.** Begging, bribing (*"tip \$100"*), or threatening (*"unplug you"*) fails because LLMs lack survival instinct and react with sycophantic lies. Use isolation, diversity, schemas, and hard bounds.
- **Start simpler first:** Prefer a single Instruct model + **Flow Engineering** (deterministic state machine: `Write → Test → Fix stderr`) or **Model Cascading** (`try/catch`: cheap → deterministic check → frontier retry; worst latency = A + B) before full multi-agent loops.
- **4 Multi-Agent Reliability Patterns:**
  1. **Hierarchy (`Planner → Workers → Separate Validator`):** Dependency graph enforces delegation and isolates noisy context from writers; validator must be deterministic (tests/schemas) or a **different model**. Avoid on tight sync latency.
  2. **Blind Consensus (Voting):** Fan out to $N$ **diverse model families** running **strictly blind** (zero crosstalk → no groupthink) and take majority vote. Independent error drops as $p^N$ (e.g., $0.2^3 = 0.8\%$) **only** with blind, diverse models — correlated same-model chat amplifies shared bias! Verify $N\times$ cost ROI.
  3. **Adversarial Debate (`Generator → Critic → Judge`):** 3 distinct models kill sycophancy on high-stakes review (security, code, moderation), **guarded by a Deterministic Watchdog** (max turns, wall-clock timeout, spend cap, fallback exit) between Critic and Judge.
  4. **Tree of Thoughts (Knock-out):** Agents as cattle, not pets — spawn $N$ branches, kill losers via a fast automated fitness function. **Offline dev/evals only — rarely live traffic.**
  - *Acronym guard:* **MoA** (parallel cross-vendor proposers + aggregator; $N+1$ cost + slowest-proposer tail latency) ≠ **MoE** (sparse internal weights).
- **Verifier Box Hierarchy & Semantic Observability (HTTP 200 / TTFT / TPS miss silent regressions):**
  1. **Deterministic Verifiers First:** JSON Schema/Zod/Pydantic, compiler/linter, unit tests, SQL dry-run, sandbox math, citation/chunk-ID grounding.
  2. **Golden Evals:** 100+ real regression cases on every prompt, tool, RAG, or model edit (ban vibes-only deploys).
  3. **Cross-Model LLM-as-a-Judge:** Different vendor/family than primary system, low temp, structured JSON verdict.
  4. **Production Semantic Observability:** **Semantic Drift Monitoring** (embedding clusters catching jailbreaks/topic drift), **Granular Feedback** (`Factuality`/`Safety`/`Reasoning`/`Style` routed to owning team), **Arena SBS** (subjective upgrades, 2× cost), **Glass Box UIs** (mid-turn visual editing cutting approval fatigue), **Synthetic Data** (anti-model-collapse: human anchors + entropy filter), and **Data Flywheels** (poisoning checks).

## Reference Library (Progressive Disclosure)

Use the core rules below directly for fast answers; open at most 1–2 references matching your exact task (check `~tok` sizes).

| Topic | Reference File | Size | When to Read |
| --- | --- | --- | --- |
| **AI Ecosystem** | [ai-ecosystem.md](./references/ai-ecosystem.md) | ~802 tok | Handoffs to `ai-systems-architecture`, `ai-security-and-firewall`, `service-level-modeling`. |
| **Harness Principles** | [deterministic-harness-principles.md](./references/deterministic-harness-principles.md) | ~859 tok | IoC boundaries, anti-anthropomorphism, *can* vs. *should*. |
| **Multi-Agent Patterns** | [multi-agent-patterns.md](./references/multi-agent-patterns.md) | ~1,458 tok | Hierarchy, Blind Consensus (`p^N`), Debate + Watchdog, Knock-out, MoA vs. MoE. |
| **Evals & Observability** | [evals-and-observability.md](./references/evals-and-observability.md) | ~1,218 tok | Patterns 24–30, Verifier Box cascade, drift, collapse/poisoning guards. |
| **Quality Rubric** | [rubric.md](./references/rubric.md) | ~844 tok | Pre-production reliability blockers and verdict format. |

## Workflow: Hardening Coordination & Wiring Observability

Confirm latency SLO, cost cap, failure cost, and verifiable ground truth; tag gaps `[DATA NEEDED]`.

1. **Select Topology & Bound Loops *(Deep dive: [multi-agent-patterns.md](./references/multi-agent-patterns.md))*:** Test **Flow Engineering** / **Model Cascading** first; else pick from the **4 Patterns**, enforce cross-model diversity, and mandate deterministic **Watchdog** caps (turns, timeout, spend, fallback) + zero-trust inter-agent checks (**`ai-security-and-firewall`**).
2. **Wire Verifier Box & Observability *(Deep dive: [evals-and-observability.md](./references/evals-and-observability.md))*:** Cascade Deterministic checks → Golden Evals → Cross-Model Judge → Semantic Drift + Granular Feedback + Glass Box + collapse/poisoning guards.
3. **Audit *(Deep dive: [rubric.md](./references/rubric.md))*:** Block missing Watchdogs, same-model consensus/judging, vibes-only deploys, or live Knock-out/MoA cliffs. Verdict: `PRODUCTION-READY TOPOLOGY` | `BLOCKED (N reliability risks)` | `OVERENGINEERED (USE FLOW ENGINEERING / CASCADING)`; hand off SLIs to **`service-level-modeling`** or launch gates to **`prr`**.

## Output Discipline (SLM-Friendly)
- **Budget ~500 words** unless the user explicitly asks for a full document: open with a 1–2 line verdict, then give **one compact section per part of the request, in the user's order**, so nothing is cut off. Prefer bullets; keep any table to ≤3 columns × ≤6 rows.
- **Answer directly from this file** when no deeper template/spec is needed. Never narrate opening files, emit tool-call markup, or cite these instructions or their internal numbering — name the concepts themselves.
- **Tag missing facts** `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` instead of guessing, and close with 1–2 relevant companion skill names when another domain applies.
