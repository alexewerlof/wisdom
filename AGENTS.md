# AGENTS.md — Repository Conventions & Engineering Contract

This repository (`wisdom`) is a central **Agent Skills monorepo** maintained by **Alex Ewerlöf**, packaging battle-tested software engineering practices across **7 domain pillars** (`work-in-writing`, `reliability-engineering`, `tech-leadership`, `tech-strategy`, `org-architecture`, `ai-engineering`, `job-hunting`).

Read this file before adding, editing, or reorganizing skills, shared references, evals, or documentation.

---

## 1. Core Assumptions & Audience Split

- **Skills are built for AI execution; `README.md` is built for humans.**
  - Files under `skills/` optimize for crisp trigger routing, progressive disclosure, unambiguous workflows, and objective audit rubrics.
  - `README.md` is the public landing page for senior/staff software engineers deciding whether to adopt these skills. Keep it scannable, grounded, and accurate.
- **Voice & epistemic stance inside skills:**
  - Pragmatic, first-principles, anti-cargo-cult, and *lagom* ("just right" trade-offs over Big-Tech dogma).
  - **Sparring partner, never slop generator:** Skills should instruct agents to interview for missing constraints before drafting, tag unknowns `[DATA NEEDED]` or `[UNVERIFIED ASSUMPTION]`, and audit output against `references/rubric.md` before finishing.
  - Never fabricate company metrics, incidents, or war stories. Synthesize mental models cleanly without copying third-party copyrighted text verbatim.

---

## 2. Repository Structure

```text
wisdom/
├── AGENTS.md                         # This contract for AI agents
├── README.md                         # Human-facing landing page & skill catalog
├── LICENSE                           # Official Apache License 2.0 (verbatim)
├── NOTICE                            # Mandatory Apache-2.0 attribution notice
├── _shared/<domain>/*.md             # Canonical cross-skill references (1 folder per pillar)
├── skills/<skill-name>/              # Self-contained, independently installable skills
│   ├── SKILL.md                      # Entrypoint (frontmatter, philosophy, ref index, workflow)
│   └── references/                   # Deep progressive-disclosure docs (must include rubric.md)
├── .claude-plugin/marketplace.json   # Generated Claude Code marketplace (one plugin per pillar)
├── plugin.json                       # Generated Antigravity plugin manifest (all skills)
├── scripts/
│   ├── marketplace.py                # Generates + schema-validates Claude & Antigravity manifests
│   ├── validate-version.py           # Semver bump vs git tags
│   ├── schemas/                      # Vendored official JSON schemas
│   ├── sync-shared.sh                # Source of truth for DOMAIN_SKILLS & copy-sync
│   └── validate-skills.py            # Central deterministic static validator
├── evals/
│   ├── README.md                     # Evaluation workflow & live LLM instructions
│   ├── run_evals.py                  # Collisions, trigger routing, and A/B quality harness
│   ├── trigger_cases.yaml            # Positive, boundary, and negative routing cases
│   ├── quality_cases.yaml            # Adversarial baseline-vs-treatment scenarios
│   └── results/                      # Local JSON outputs (gitignored)
├── .githooks/
│   ├── pre-commit                    # Fast offline drift + strict static validation (< 1s)
│   └── pre-push                      # Full offline Verifier Box gate (< 1s, zero LLM calls)
└── .github/workflows/validate-skills.yml
```

### Repository Hygiene Rule

- **Never keep stray `SKILL.md` files, drafts, or raw source-import folders outside `skills/`.** Recursive skill installers (such as `npx skills`) scan the whole repository and will index stale duplicates. `scripts/validate-skills.py` flags any `SKILL.md` outside `skills/` as `STRAY_SKILL_MD`.

---

## 3. Skill Anatomy & Enforced Invariants

Every skill under `skills/<skill-name>/` is validated by `./scripts/validate-skills.py` and must satisfy all of the following rules:

### Naming & Frontmatter (Agent Skills Spec)

- **Directory & `name`:** Lowercase kebab-case (`^[a-z0-9]+(-[a-z0-9]+)*$`), ≤ 64 characters. Frontmatter `name` must match the directory name exactly.
- **Allowed frontmatter keys only:** `name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`. Standard convention in this repo is `name` and `description`.
- **`description` quality (SLM Catalog Budget):**
  - Length: **50–360 chars recommended** (hard spec limit: 1,024 chars), unique across all skills; keep the full repo `{name, description}` catalog **≤ ~3,000 est. tokens** so 4K–8K SLMs aren't starved before turn 1.
  - Omit repetitive author/essay bibliographies from frontmatter `description`; spend every token on crisp trigger phrases, acronyms, and sibling boundaries (`"Use when..."` / `"Use this skill when..."`).
  - Use clean folded YAML (`>-`) without accidental line-wrap spaces after `/` or `-` (checked as `YAML_WRAP_ARTIFACT`).
  - Keep lexical overlap with sibling skills low so catalog-only routers pick the sharpest skill (`./evals/run_evals.py collisions` flags pairs with TF-IDF cosine similarity ≥ 0.25).

### Progressive Disclosure & Lagom SLM Size Budgets

Skills treat **Small Language Models (3B–12B, tight context windows, slow decode, brittle tool loops)** as first-class consumers — never too bloated (eating context/clipping) and never too thin/fragmented (forcing 4+ sequential tool calls):

- **`SKILL.md`:**
  - **SLM sweet spot:** **~500–1,850 est. tokens** (~55–90 lines; recommended ≤ 120L, hard error limit 150L or 16,000 bytes).
  - Must contain an H1 heading, a `## Core Philosophy` section (inlining essential archetypes/formulas so SLMs can answer accurately in 0 extra tool calls), a `## Reference Library (Progressive Disclosure)` table with **`~NNN tok` size estimates** per file, concrete `## Workflow` section(s) using conditional deep-dive links (not mandatory 4-file read chains), and a closing `## Output Discipline (SLM-Friendly)` recency anchor.
  - **Zero orphan files:** Every `.md` file in `references/` must be explicitly linked from `SKILL.md`.
- **`references/*.md`:**
  - **SLM sweet spot:** **~250–2,000 est. tokens per file** (recommended ≤ 300L, hard error limit 500L). Consolidate micro-files (< 250 tok) to avoid extra round trips; compress/split coarse files (> 2,000 tok) to avoid SLM tool-output clipping.
  - **`references/rubric.md` is mandatory** for every skill. It serves both as the runtime pre-review checklist and as the grading rubric for the Cross-Model LLM Judge in `evals/run_evals.py`.
- **Markdown + optional JSON fixtures & stdlib Python scripts:** Keep only non-empty UTF-8 `.md` (and optional `.json` schema/example fixtures) inside `skills/<skill-name>/references/` plus optional zero-dependency Python 3 `.py` scripts under `skills/<skill-name>/scripts/` (no hidden files, binaries, `__pycache__`, or third-party package requirements).

### Strict Self-Containment (Zero Symlinks, Zero Escaping Links)

Every skill must work standalone when installed individually via `npx skills add alexewerlof/wisdom --skill <skill-name>` across macOS, Linux, and Windows:

- **NEVER use symlinks** anywhere under `skills/` (`SYMLINK_FORBIDDEN`).
- **NEVER use relative links that escape `skills/<skill-name>/`** (no `../other-skill/...` or `../../_shared/...` — checked as `LINK_ESCAPES_SKILL`).
- Reference companion skills by backticked skill name (e.g., `` `slo-error-budgets` ``) and document cross-skill handoffs in the pillar's shared ecosystem map.
- Every internal relative link and `#heading-anchor` must resolve cleanly under GitHub-Flavored Markdown (GFM) heading-slug rules (`BROKEN_LINK`, `BROKEN_ANCHOR`).

---

## 4. Shared References (`_shared/<domain>/`)

Canonical cross-skill files live under `_shared/<domain>/` — one directory per pillar:

- `_shared/work-in-writing/`
- `_shared/reliability-engineering/`
- `_shared/tech-leadership/`
- `_shared/tech-strategy/`
- `_shared/org-architecture/`
- `_shared/ai-engineering/`
- `_shared/job-hunting/`

**Golden rule:** Never edit synced shared files directly inside `skills/<skill-name>/references/`. Edit the canonical source in `_shared/<domain>/*.md` and propagate copies with:

```bash
./scripts/sync-shared.sh          # Copy _shared/<domain>/*.md into all registered skills
./scripts/sync-shared.sh --check  # Fail on any drift or unregistered skill
```

Every directory under `skills/` must be registered in exactly one domain inside `DOMAIN_SKILLS` in `scripts/sync-shared.sh`.

---

## 5. Checklist: Adding or Updating a Skill

When adding a new skill (or significantly changing an existing one), complete every step in order:

1. **Author the skill** under `skills/<skill-name>/`:
   - Write `SKILL.md` (within line/byte caps) and `references/` (including `references/rubric.md`).
   - Link all local and domain-shared references in `SKILL.md`'s Reference Library table.
2. **Register the skill** in `DOMAIN_SKILLS` inside `scripts/sync-shared.sh` under its pillar.
3. **Update the pillar ecosystem map** in `_shared/<domain>/*-ecosystem.md` so sibling skills know when to hand off to it.
4. **Sync shared references:** Run `./scripts/sync-shared.sh`.
5. **Update `README.md`:**
   - Add the skill row with a link matching `./skills/<skill-name>/SKILL.md` (required by `validate-skills.py`).
   - Keep any `(N skills across M pillars)` summary in exact sync with `skills/` and `_shared/` counts.
   - Update the cross-pillar Mermaid diagram if the skill adds a major handoff.
6. **Update the evaluation suite (`evals/`):**
   - Add at least **2 positive prompts** (plus boundary cases if adjacent to sibling skills) in `evals/trigger_cases.yaml`.
   - Add **1 adversarial A/B scenario** (deterministic checks + rubric judge criteria) in `evals/quality_cases.yaml`.
7. **Regenerate the plugin manifests and bump the version:** `./scripts/marketplace.py --version X.Y.Z` (new skill = minor bump, removal = major, other change = patch). Never hand-edit `.claude-plugin/marketplace.json` or `plugin.json`.
8. **Run the full verification gate** (Section 6) before considering the work done.

---

## 6. Verification Gate (Verifier Box Hierarchy)

Run all deterministic checks offline (zero API keys, < 1 second) after any change:

```bash
# 1. Shared-reference registration & zero drift
./scripts/sync-shared.sh --check

# 2. Central static validator (frontmatter, caps, links/anchors, orphans, README parity, eval schema)
./scripts/validate-skills.py
./scripts/validate-skills.py --strict   # Inspect warnings too

# 3. Skill description collision check
./evals/run_evals.py collisions --top 10

# 4. Offline lexical trigger routing smoke check
./evals/run_evals.py trigger --mode lexical --fail-under 0.85

# 5. Quality eval dataset & reference wiring dry-run
./evals/run_evals.py quality --dry-run

# 6. Claude marketplace.json & Antigravity plugin.json in sync + schema-validated
./scripts/marketplace.py --check

# 7. Semver bump vs latest release tag
./scripts/validate-version.py
```

### Git Hooks (Mandatory Local Gate)

Version-controlled hooks live in `.githooks/` and run completely offline (< 1s, zero API keys). Enable them on any clone with:

```bash
git config core.hooksPath .githooks
```

- **`.githooks/pre-commit`:** Runs `sync-shared.sh --check` and `validate-skills.py --strict`.
- **`.githooks/pre-push`:** Runs all 7 offline checks above (adds `marketplace.py --check` and `validate-version.py`).
- **Never bypass hooks** (`--no-verify`) when committing or pushing directly to the default branch.

When changing skill descriptions or workflows materially, also consider running live LLM trigger and A/B quality evals with a **different** model family as `--judge-provider` / `--judge-model` (see `evals/README.md`).

---

## 7. README Parity & Licensing Rules

- **`README.md` parser invariants:** `scripts/validate-skills.py` verifies that every directory under `skills/` is linked in `README.md` using the exact pattern `./skills/<skill-name>/SKILL.md`, flags dead skill links, and checks any `(<N> skills across <M> pillars)` phrase against the live counts of `skills/` and `_shared/`.
- **Licensing (`Apache-2.0` + `NOTICE`):**
  - Keep `LICENSE` verbatim to the official Apache License Version 2.0 text with `Copyright 2026 Alex Ewerlöf`.
  - Keep `NOTICE` accurate with attribution to Alex Ewerlöf.
  - Keep the human-readable license and attribution summary in `README.md` aligned with `LICENSE` and `NOTICE`.

---

## 8. Releases & Versioning

- `.claude-plugin/marketplace.json` `metadata.version` is the single source of truth (semver), mirrored into root `plugin.json` (`version`). Both manifests are generated by `scripts/marketplace.py` from `DOMAIN_SKILLS`.
- Work happens on `main`. After merging a change, create an annotated tag whose subject is the release title and body is the Markdown release notes (always pass `--cleanup=verbatim` so Markdown `#` headings are preserved): `git tag -a vX.Y.Z --cleanup=verbatim -F <notes-file>`, then push `git push origin main && git push origin vX.Y.Z`. The tag must equal `v<metadata.version>`.
- Pushing a `vX.Y.Z` tag triggers `.github/workflows/release.yml`, which verifies `v<metadata.version>` and automatically publishes the annotated tag's title and Markdown body to the GitHub Releases page (falling back to GitHub auto-generated notes if a lightweight/body-less tag is pushed).
- `scripts/validate-version.py` (pre-push + CI) fails if `skills/`, `_shared/`, `.claude-plugin/`, or `plugin.json` changed since the latest tag without a sufficient bump, or if `plugin.json`'s `version` drifts from `metadata.version`. Also run `./scripts/marketplace.py --check`.
- Both generated manifests are validated against their official JSON schemas:
  - Claude Code marketplace: SchemaStore `https://json.schemastore.org/claude-code-marketplace.json`, vendored at `scripts/schemas/claude-code-marketplace.schema.json`.
  - Antigravity plugin: `https://antigravity.google/schemas/v1/plugin.json`, vendored at `scripts/schemas/antigravity-plugin.schema.json` (plus `logo` file existence check).
  Neither `claude` nor `agy` CLI is guaranteed to be installed locally, so these schema checks are the primary validation; never skip them. Refresh vendored copies occasionally (needs network).
- Requirements: `pip install pyyaml jsonschema`.
- Other agents (OpenCode, Cursor, Codex, Gemini CLI) install via `npx skills add alexewerlof/wisdom`. Unsloth has no known skills marketplace.

---

## 9. Working Conventions & Chores (for every AI model working here)

The maintainer works through different AI models and mostly delegates work to them, so this file is the shared memory. Keep it current: when the maintainer states a new convention or chore, record it here in the same change.

- **Audience split:** `README.md` stays short, simple and approachable (what it is, how to install, skill catalog, license). All maintenance, process and AI-facing instructions go in this file, never in the README.
- **Branching:** work directly on `main`; no PR ceremony required.
- **Versioning:** every change to `skills/`, `_shared/`, or the plugin manifests (`.claude-plugin/marketplace.json`, `plugin.json`) needs a semver bump via `./scripts/marketplace.py --version X.Y.Z` (new skill = minor, removed skill = major, anything else = patch). `metadata.version` == `plugin.json` `version` == latest git tag `vX.Y.Z`.
- **Release chore:** after a bump, commit (hooks run), then create an annotated tag on that commit with a release title (subject) and Markdown release notes (body): `git tag -a vX.Y.Z --cleanup=verbatim -F <notes-file>` (and push `main` + tag when the maintainer asks to deploy/push; `.github/workflows/release.yml` publishes the GitHub Release from the tag). When the maintainer asks to "release" or "tag", do the bump, commit and tag yourself.
- **Never bypass hooks** and never hand-edit generated files.
- **Unverifiable things:** when something can't be tested locally (e.g. Claude Code is not installed), validate against official schemas, keep the risk low and say plainly what was not verified.
- **Network:** sandboxed commands have no network; fetching needs explicit approval.
