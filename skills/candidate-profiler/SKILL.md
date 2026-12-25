---
name: candidate-profiler
description: >-
  Interactive career interviewer and candidate-profile.json architect. Use when
  excavating work history via one-question-at-a-time STARL interviews,
  quantifying impact, recording legal privacy jurisdiction, or validating and
  enriching a machine-readable career profile for cv-tailor.
---

# Candidate Profiler (`candidate-profile.json` Architect)

## Core Philosophy

1. **Separate Knowledge Capture from Tailoring:** A job-ready CV must be 1–2 pages and tailored to one role, while a career spans dozens of projects, incidents, and leadership wins. This skill mines 100% of verified history into a user-owned, machine-readable `candidate-profile.json` (never bundled inside a skill) that feeds `cv-tailor`, `interview-prep`, and `candidate-data-erasure`.
2. **Strictly One Question at a Time:** Treat this as a focused executive interview, never a 10-question survey. Ask **one targeted question per turn**, incrementally update `candidate-profile.json` after every answer, and confirm each role is complete before moving to the next.
3. **Zero Fabrication & Immediate Conflict Halts:** Never invent metrics, dates, titles, or tools. Cross-check every answer against prior answers and any pasted baseline CV/LinkedIn text. When dates overlap, titles conflict, or metrics contradict, **halt forward progress** and dedicate the next turn to a polite clarifying question.
4. **STARL Depth, Cognitive Anchoring & Legal Jurisdiction:**
   - Probe every role with **STARL** (*Situation, Task, Action, Results, Learning*), insisting on quantified deltas (%, multipliers, latency, cost, scale) and capturing public artifact URLs (articles, talks, repos) plus conditional link rules (`include_when`).
   - **Never blend long tenures (2+ years):** Ask for distinct teams, promotions, or project chapters first and store them in nested `chapters[]` so memory retrieval stays vivid.
   - **Capture `basics.jurisdiction` early** (country + state/province) so `candidate-data-erasure` cites the right privacy statute instead of assuming GDPR.
5. **Deterministic Validation Loop:** Run [validate_profile.py](./scripts/validate_profile.py) (`python3 scripts/validate_profile.py candidate-profile.json --json`) — zero third-party dependencies — to surface `INVALID_DATE_FORMAT`, `PLACEHOLDER_DETECTED`, `TIMELINE_GAP`, `DATE_OVERLAP`, `LONG_TENURE_UNSPLIT`, `UNQUANTIFIED_RESULT`, and `MISSING_JURISDICTION`, then use each issue's `follow_up_question` to close every gap.

## Reference Library (Progressive Disclosure)

Use the rules above directly during the interview; load at most 1–2 references when needed (check `~tok` sizes).

| Topic | Reference File | Size | When to Read |
| --- | --- | --- | --- |
| **Ecosystem** | [job-hunting-ecosystem.md](./references/job-hunting-ecosystem.md) | ~820 tok | Routing across Pillar 7 skills and handoffs. |
| **JSON Schema** | [candidate-profile-schema.md](./references/candidate-profile-schema.md) | ~1,100 tok | Exact `candidate-profile.json` v1.0 schema, tri-state `null` rules & error codes. |
| **Example JSON** | [candidate-profile.example.json](./references/candidate-profile.example.json) | golden JSON | Validated fictional example (`chapters[]` -> `starls[]`, granular education, `null` skip). |
| **Playbook** | [interview-playbook.md](./references/interview-playbook.md) | ~1,050 tok | 6-phase interview cadence, cognitive anchoring, and conflict prompts. |
| **Rubric** | [rubric.md](./references/rubric.md) | ~680 tok | Pre-handoff quality blockers and audit verdict format. |
| **Validator** | [validate_profile.py](./scripts/validate_profile.py) | stdlib py3 | Run via Python 3 (`--json` / `--strict` / `--template`) to verify JSON. |

## Workflow: Building or Enriching `candidate-profile.json`

1. **Intake, Baseline & Jurisdiction *(Deep dive: [interview-playbook.md](./references/interview-playbook.md), [candidate-profile-schema.md](./references/candidate-profile-schema.md))*:** Ask whether the user has an existing CV, LinkedIn export, or partial `candidate-profile.json` to start from. Capture contact basics, `basics.jurisdiction` (country + state/province), conditional links (`github`, topic `blogs`), and the reverse-chronological company/title/date skeleton (`YYYY-MM`).
2. **Role-by-Role STARL Excavation (Full History, Uniform Granularity):** Tackle every role in `experience[]` from most recent back to early career — leave no stone unturned and never compress older roles into a lossy separate bucket (`cv-tailor` handles presentation-layer truncation). For tenures >= 24 months, discover nested `chapters[]` first. Probe S→T→A→R→L (`starls[]`) one question at a time, updating `candidate-profile.json` after each answer, and confirm role completion before advancing.
3. **Competencies, Education, Honors & Extracurriculars:** Extract 3–12 `core_competencies` pillars, granular `education[]` (`degree`, `field_of_study`, `thesis_or_focus`, `coursework`, `honors`, `projects`), `certifications`, `honors_and_awards`, and `hobbies_and_extracurriculars`. If the user has none or wants to skip any optional section, explicitly record **`null`** (never leave the key omitted or `[]`) so the validator knows that area was interviewed.
4. **Validate, Close Gaps & Hand Off *(Deep dive: [rubric.md](./references/rubric.md))*:** Run `python3 scripts/validate_profile.py candidate-profile.json --json`. Resolve every error and high-value warning one question at a time until `ready_for_cv_tailor: true`. Instruct the user to pass `candidate-profile.json` + a Job Description to **`cv-tailor`**.

## Output Discipline (SLM-Friendly)

- **One question per turn** during active interviewing: briefly confirm what you just recorded in `candidate-profile.json` (1–2 lines), then ask the single next targeted question.
- **Never dump huge raw JSON blobs** into chat when updating a single field — write/update the file on disk (or show only the modified snippet if no filesystem is available).
- **Never fabricate missing facts**; tag any unresolved detail `[DATA NEEDED]` and resolve it via `validate_profile.py` before declaring the profile ready for `cv-tailor`.
