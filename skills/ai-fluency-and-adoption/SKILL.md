---
name: ai-fluency-and-adoption
description: >-
  AI fluency, hiring, coding-tool, and cognitive-hygiene guide. Use when
  assessing maturity across the 7 Levels of AI Fluency, designing AI engineer
  hiring interviews, fixing PM-vs-Engineering vibe-coding friction, selecting
  coding tools (IDEs/CLIs) via the Comfort × Trust matrix, or curbing AI slop
  PRs and brain atrophy.
---

# AI Fluency Leveling, Hiring, Coding Tools & Cognitive Hygiene

Framework for calibrating AI maturity, rejecting vanity adoption metrics, hiring harness builders, evaluating coding tools, and protecting human judgment.

## Core Philosophy

- **7 Levels of AI Fluency (Level 1 → Level 7, written L1–L7; logarithmic impact; inflection point at Level 4 where code replaces prompting):**
  **L1 Casual Consumer** (hype/FOMO, anthropomorphizes, slop risk) → **L2 Prompt Coder** *(not "Engineer"; prompt tricks, vibe POCs)* → **L3 Context Developer** (working memory, RAG/MCP/Skills, model ROI — **min bar for knowledge work**) → **L4 AI Component Engineer** (**inflection point**: deterministic harness, evals, sandboxing for 1 AI component) → **L5 AI System Architect** (hands-on multi-agent emergence, HIL w/o approval fatigue, consumer SLIs — **reject Ivory Tower AI Architects**) → **L6 AI Platformizer** (global inference/sovereign platforms) → **L7 AI Pioneer** (frontier architectures/alignment). *80/20 org goal:* broad L3 + strong L4 builders + hands-on L5 architects.
- **Reject "lines of AI-generated code" vanity metrics.** "100% AI coding" quotas reward bloated 900-line unreviewed slop PRs and negative productivity (reading cost $R >$ writing savings $W$). Measure fluency levels, reviewable quality, and delivery outcomes.
- **PM Vibe-Coding Boundary:** L1 PM/exec *"rub AI on everything"* mandates clash with L4–5 risk reality. **PM vibe-coded prototypes** (Lovable/Bolt) excel for **discovery & PoCs (WHY/WHAT)** — **never** production-ready as-is without engineering rigor (**HOW**: security, reliability, maintainability).
- **Comfort × Trust Matrix + 6 Coding-Tool Criteria (reject one-size IDE mandates):**
  - *Low code comfort / High AI trust* (PMs, demos) → **Vibe-coding apps** (Lovable/Bolt; throwaway only).
  - *High code comfort / High automation* (terminal batching) → **Agentic CLIs** (Claude Code, Gemini CLI, Copilot CLI — **inside VMs/sandboxes**).
  - *High code comfort / Pragmatic verification* (prod devs) → **IDE-native** (VS Code/Copilot; beware identity-crisis tools generating faster than humans verify).
  - **6 Criteria:** (1) target-user clarity & reviewable diffs, (2) model-agnosticism + **local Ollama/SLM**, (3) transparent outcome billing (vs. opaque shared credits), (4) **mechanically enforced** read-only `/ask`, `Plan`, `Agent`, (5) repo-native context (`AGENTS.md`/`SKILL.md`), (6) VM/container shell sandboxing.
- **Cognitive Hygiene & Senior Unlearning:** Authors must **understand, verify, and own every merged line** (ban unexplained AI dumps). Keep deliberate no-AI habits ("take the stairs", primary sources) against brain atrophy; reinvest saved time into deeper design/verification. Give experienced devs sandbox time & eval exercises for **senior unlearning friction**.

## Reference Library (Progressive Disclosure)

Use the core rules below directly for fast answers; open at most 1–2 references matching your exact task (check `~tok` sizes).

| Topic | Reference File | Size | When to Read |
| --- | --- | --- | --- |
| **Ecosystem** | [ai-ecosystem.md](./references/ai-ecosystem.md) | ~802 tok | Handoffs across AI, role-design, transformation, and ADR skills. |
| **Principles** | [deterministic-harness-principles.md](./references/deterministic-harness-principles.md) | ~859 tok | L4–L5 bars in IoC and *can* vs. *should*. |
| **7 Levels & Hiring** | [seven-levels-of-ai-fluency.md](./references/seven-levels-of-ai-fluency.md) | ~1,458 tok | Full 7-level matrix, hiring loops, org mismatch diagnostics. |
| **Tools & Hygiene** | [tooling-and-cognitive-hygiene.md](./references/tooling-and-cognitive-hygiene.md) | ~1,098 tok | Comfort × Trust matrix, 6 criteria, anti-brain-rot norms. |
| **Rubric** | [rubric.md](./references/rubric.md) | ~766 tok | Auditing upskilling, hiring rubrics, tool mandates, KPIs. |

## Workflow: Leveling, Hiring, Tooling & Cognitive Hygiene

Confirm scope (*using* vs. *building* AI) and symptoms (slop PRs, vanity KPIs, vibe-code friction); tag gaps `[DATA NEEDED]`.

1. **Fluency & Hiring *(Deep dive: [seven-levels-of-ai-fluency.md](./references/seven-levels-of-ai-fluency.md))*:** Replace *lines of AI code* KPIs with L1–L7 diagnostics, enforce the **PM vibe-coding boundary**, and fund **senior unlearning**. Calibrate interviews: **L1** unlearning attitude; **L3** favorite tools **+ limitations**; **L4** modified harness design; **L5** hands-on emergence/SLIs (screen out Ivory Tower Architects); **L6** peer platform trade-offs.
2. **Tools & Hygiene *(Deep dive: [tooling-and-cognitive-hygiene.md](./references/tooling-and-cognitive-hygiene.md), [rubric.md](./references/rubric.md))*:** Map profiles on **Comfort × Trust**, score all **6 criteria**, mandate author ownership per line, and enforce no-AI cognitive hygiene. Verdict: `WELL-CALIBRATED` | `BLOCKED (N capability/hiring flaws)` | `HYPE-DRIVEN (RECALIBRATE)`; hand off to **`anti-cargo-cult-transformation`**, **`staff-plus-role-design`**, or **`decision-record`**.

## Output Discipline (SLM-Friendly)
- **Budget ~500 words** unless the user explicitly asks for a full document: open with a 1–2 line verdict, then give **one compact section per part of the request, in the user's order**, so nothing is cut off. Prefer bullets; keep any table to ≤3 columns × ≤6 rows.
- **Answer directly from this file** when no deeper template/spec is needed. Never narrate opening files, emit tool-call markup, or cite these instructions or their internal numbering — name the concepts themselves.
- **Tag missing facts** `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]` instead of guessing, and close with 1–2 relevant companion skill names when another domain applies.
