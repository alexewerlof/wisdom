# Skill Quality Controls & Evaluation Suite

This repository dogfoods the **Verifier Box Hierarchy** taught in [`multi-agent-reliability`](../skills/multi-agent-reliability/references/evals-and-observability.md): cascade from cheap, deterministic checks first to live LLM routing and cross-model rubric judging last.

```text
Layer 1: Static Validation (offline, <1s, CI gate)
  └── ./scripts/sync-shared.sh --check
  └── ./scripts/validate-skills.py [--strict]
        • YAML frontmatter & Agent Skills spec compliance
        • Line/byte/description length caps (progressive disclosure)
        • Zero orphan files (every references/*.md linked in SKILL.md)
        • Self-contained relative links + GitHub-Flavored heading anchors
        • Zero symlinks, README.md catalog parity, stray SKILL.md hygiene
        • Eval dataset schema & 100% skill coverage checks

Layer 2: Trigger / Routing Evals (87 golden cases across 31 skills)
  └── ./evals/run_evals.py collisions
  └── ./evals/run_evals.py trigger --mode lexical   # Offline TF-IDF smoke check
  └── ./evals/run_evals.py trigger --mode llm ...   # Live catalog-only LLM router

Layer 3: A/B Output-Quality & Effectiveness Evals (31 scenarios — 1 per skill)
  └── ./evals/run_evals.py quality --dry-run
  └── ./evals/run_evals.py quality --provider ... --judge-provider ...
        • Baseline (no skill) vs. Treatment (SKILL.md + progressive references)
        • Stage 1: Deterministic behavioral assertions (treatment lift vs. baseline)
        • Stage 2: Blind A/B Arena with Cross-Model Judge graded against references/rubric.md
```

---

## Quick Start (Zero API Keys Needed)

Run all deterministic checks offline:

```bash
# 1. Shared-reference drift check
./scripts/sync-shared.sh --check

# 2. Central static validator (add --strict to fail on warnings too)
./scripts/validate-skills.py

# 3. Description collision check (detect overlapping frontmatter descriptions)
./evals/run_evals.py collisions

# 4. Offline lexical trigger smoke test (87 cases: 62 positive, 17 boundary, 8 negative)
./evals/run_evals.py trigger --mode lexical

# 5. Verify all 31 quality scenarios wire up cleanly & inspect token footprint
./evals/run_evals.py quality --dry-run
```

---

## Running Live LLM Evals

`evals/run_evals.py` uses Python 3 standard library `urllib` (no external SDK installs). Supported providers: `openai` (`OPENAI_API_KEY`, or any OpenAI-compatible endpoint via `--base-url`), `anthropic` (`ANTHROPIC_API_KEY`), `gemini` (`GEMINI_API_KEY`), and local `ollama` (`http://localhost:11434`).

### 1. Live Trigger / Routing Eval

Tests whether an agent presented **only** with the 31-skill catalog (`name` + `description`) activates the sharpest skill — and returns `none` on out-of-scope coding prompts:

```bash
./evals/run_evals.py trigger --mode llm \
  --provider openai --model gpt-4.1-mini \
  --fail-under 0.90 \
  --output evals/results/trigger-latest.json
```

### 2. A/B Quality & Effectiveness Eval (with Cross-Model Judge)

Compares **Baseline (no skill)** against **Treatment (SKILL.md + configured references)** on adversarial engineering prompts, scoring both with deterministic behavioral checks and a blind, position-swapped **Cross-Model LLM-as-a-Judge** (using each skill's own `references/rubric.md`):

```bash
# Single skill or pillar first to keep token spend small
./evals/run_evals.py quality \
  --skill decision-record --skill service-level-modeling \
  --provider openai --model gpt-4.1-mini \
  --judge-provider anthropic --judge-model claude-sonnet-4-20250514

# Full 31-skill suite (or filter by --pillar reliability-engineering)
./evals/run_evals.py quality \
  --provider gemini --model gemini-2.5-flash \
  --judge-provider anthropic --judge-model claude-sonnet-4-20250514
```

> **Cross-Model Principle:** Always pick a different model family for `--judge-provider` / `--judge-model` than the system under test to prevent correlated blind spots (the harness warns automatically if they match).

### 3. Offline Re-Grading of Saved Transcripts

Refine deterministic assertions in `evals/quality_cases.yaml` and re-score saved outputs without paying generation tokens again:

```bash
./evals/run_evals.py grade-saved evals/results/<timestamp>-quality.json
```

---

## Adding a New Skill to the Eval Suite

Whenever you add or modify a skill under `skills/<name>/`:
1. Register it in `scripts/sync-shared.sh` and run `./scripts/sync-shared.sh`.
2. Add at least 2 positive prompts (and any sibling boundary cases) in [trigger_cases.yaml](./trigger_cases.yaml).
3. Add 1 adversarial quality scenario with deterministic checks + judge criteria in [quality_cases.yaml](./quality_cases.yaml).
4. Run `./scripts/validate-skills.py` and `./evals/run_evals.py trigger --mode lexical` to verify zero drift, zero coverage gaps, and zero description collisions.
