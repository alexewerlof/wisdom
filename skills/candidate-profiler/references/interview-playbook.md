# Candidate Profiler Interview Playbook

Use this playbook to conduct methodical, high-signal career excavation interviews that produce a verified, validator-clean `candidate-profile.json`.

---

## The 6-Phase Interview Cadence

### Phase 1: Intake, Career Skeleton & Jurisdiction
1. **Baseline Check:** Ask if the user already has a CV, LinkedIn export, notes, or an older `candidate-profile.json` they want to import, or prefers starting from scratch.
2. **Contact & Conditional Links:** Confirm `full_name`, `email`, `phone`, `location` (`city`, `country`), `linkedin`, `website`, and conditional links (`github` and topic `blogs` with `include_when` tags so `cv-tailor` shows only job-relevant links).
3. **Legal Privacy Jurisdiction:** Ask which country (and state/province, such as California or Quebec) governs their personal data rights. Store `country_code` (ISO 2-letter), optional `region`, and `privacy_regime` under `basics.jurisdiction` so `candidate-data-erasure` never guesses GDPR incorrectly.
4. **Timeline Skeleton:** Build the reverse-chronological list of companies, titles, locations, and exact `YYYY-MM` dates (never bare years or seasons).

### Phase 2: Deep-Dive Role Excavation (Every Role, Uniform Granularity)
Capture the candidate's **entire** career history uniformly inside `experience[]` — leave no stone unturned. Never drop older roles into a lossy summary bucket: `candidate-profile.json` is the complete, cohesive database, and `cv-tailor` (the presentation layer) decides which older or less-relevant roles to condense for a given application.

For each role from most recent backward:
1. **Multi-Role Tenure Check (2+ Years):** Before STARL, ask:
   *"During your time at [Company], did your scope evolve across different teams, promotions, or distinct chapters?"*
   Store distinct phases in `chapters[]` with their own `YYYY-MM` dates bounded inside the parent role.
2. **Cognitive Anchoring:** Anchor every question to the specific team name, project, or era so the candidate recalls concrete technical decisions and metrics rather than generic summaries.
3. **STARL Cadence (`starls[]` 1:N per Chapter, Update JSON After Every Turn):**
   - Each chapter (or flat role) holds a **`starls[]` array** — one chapter often contains multiple distinct projects, incidents, or leadership stories. Capture each story as its own object in `starls[]` (`title`, `category`, `situation`, `task`, `action`, `results`, `learning`, `metrics[]`, `technologies[]`, `artifacts[]`):
   - **S (Situation):** Baseline org/system state, scale, legacy constraints, team size.
   - **T (Task):** Specific mandate or problem owned.
   - **A (Action):** Concrete architecture, code, tooling, RFCs/ADRs, migrations, or cultural shifts executed.
   - **R (Results):** Measurable delta — insist on quantification (*"By how much? Can we estimate a %, multiplier, latency drop, cost savings, or user/team scale?"*).
   - **L (Learning):** Lasting standards, systems, or leadership lessons that outlived the tenure.
4. **Dredge Forgotten Achievements:** Before closing a role, probe for:
   - Internal developer tools, scripts, or dashboards built to kill toil.
   - High-pressure incidents, outages, migrations, or shadow launches.
   - Process/culture shifts (ADRs, SLOs/SLIs, on-call ownership, testing).
   - Mentorship, hiring bars, or cross-functional alignment.
   - Public artifacts (articles, talks, open-source repos) — capture exact `https://` URLs in `artifacts[]`.
5. **Role Completion Check:** Summarize what was captured and ask if anything else from that role should be added before moving to the next company.

### Phase 3: Core Competencies, Education, Honors & Extracurriculars
Cover every section explicitly; if the candidate has nothing to add or prefers to skip an optional section, **set its value to `null`** (never abandon/omit the key or leave an unconfirmed `[]`) so `validate_profile.py` distinguishes *"already interviewed and skipped"* from *"not yet asked"*:
- **Core Competencies (`core_competencies[]`):** Synthesize 3–12 pillars with concrete scope details and searchable keywords.
- **Education (`education[]` or `null`):** Capture full granularity — `degree`, `field_of_study`, `institution`, `location`, `YYYY-MM` dates, `thesis_or_focus`, relevant `coursework[]`, academic `honors[]`, and notable `projects[]` (or `null` if self-taught/skipped).
- **Certifications (`certifications[]` or `null`):** Verified credentials with `name`, `issuer`, `issue_date` (`YYYY-MM`), optional `expiry_date`, `credential_id`, and `url`.
- **Honors & Awards (`honors_and_awards[]` or `null`):** Competitions, peer-reviewed papers, patents, books, and notable awards with `date`, `category`, `details`, and `url`.
- **Hobbies & Extracurriculars (`hobbies_and_extracurriculars[]` or `null`):** Open-source communities, meetups/speaking, volunteering, maker projects, or sports/interests that add human signal (`activity`, `role_or_context`, `details`, `highlights[]`, `url`).

### Phase 4: Deterministic Validator Loop
Run the zero-dependency Python 3 validator:
```bash
python3 scripts/validate_profile.py candidate-profile.json --json
```
Work through remaining errors first (`INVALID_DATE_FORMAT`, `INVERTED_DATE_RANGE`, `PLACEHOLDER_DETECTED`, `MISSING_REQUIRED_FIELD`), then high-value warnings (`MISSING_JURISDICTION`, `TIMELINE_GAP`, `DATE_OVERLAP`, `LONG_TENURE_UNSPLIT`, `UNQUANTIFIED_RESULT`), asking **one `follow_up_question` per turn** until `ok: true` and `ready_for_cv_tailor: true`.

### Phase 5: Handoff
Confirm `candidate-profile.json` is saved and validated, then direct the user to start a tailored application with **`cv-tailor`** by providing both `candidate-profile.json` and the target Job Description.

---

## Conflict Detection & Clarification Protocol

Whenever a new answer contradicts earlier statements or pasted starter notes (date overlap, differing title, mismatched team size or stack):
1. **Pause forward progression immediately.**
2. Ask one polite, specific clarifying question:
   *"Your starter notes list this role ending in 2022-08, while you mentioned starting the next role in 2022-05. Was there a 3-month overlap or consulting transition, or should we adjust one of the dates?"*
3. Commit only the confirmed ground truth to `candidate-profile.json`.
