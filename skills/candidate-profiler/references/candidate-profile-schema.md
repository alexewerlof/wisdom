# Canonical `candidate-profile.json` Schema (v1.0)

All four `job-hunting` skills share one machine-readable candidate record: **`candidate-profile.json`**. Separating this file from the skills keeps personal data private, lets deterministic Python validation catch gaps before tailoring, and guarantees every downstream skill (`cv-tailor`, `interview-prep`, `candidate-data-erasure`) works from 100% factual ground truth.

For a complete, validated fictional example, see **[candidate-profile.example.json](./candidate-profile.example.json)** (the same golden fixture used by the validator's unit test suite).

---

## Top-Level Structure & Tri-State Interview Convention

To distinguish **"not yet interviewed"** from **"the user explicitly has none / wants to skip"**, every optional/interviewable section uses a strict tri-state contract:

- **Key omitted (absent):** Not yet interviewed → validator emits `SECTION_NOT_INTERVIEWED` with a follow-up question so `candidate-profiler` covers it.
- **Explicit `null`:** Interviewed and the user confirmed they have none or want to skip → validator accepts cleanly (0 warnings).
- **Empty array `[]`:** Unconfirmed empty list → validator emits `SECTION_EMPTY_UNCONFIRMED` asking whether to add entries or set `null`.
- **Non-empty array `[...]`:** Populated → validator checks dates, fields, and quantification.

| Key | Type | Purpose & Required Granularity |
| --- | --- | --- |
| `schema_version` | `"1.0"` (required) | Schema version identifier. |
| `basics` | `object` (required) | `full_name`, `email`, `phone`, `location` (`city`, `country`), `jurisdiction` (`country_code`, optional `region`, `privacy_regime`), and conditional `links` (`linkedin`, `website`, `github` & `blogs[]` with `include_when`). |
| `core_competencies` | `array` (required) | 3–12 pillars (`pillar`, `details`, `keywords[]`). |
| `experience` | `array` (required) | **All** work history in reverse-chronological order with uniform granularity (`company`, `title`, `location`, `start_date`, `end_date`, `employment_type`). Multi-year roles with promotions/team shifts use nested `chapters[]`. Every chapter (or flat role) holds a **1:N `starls[]` array**. Do not split older roles into a lossy `earlier_experience` bucket — `cv-tailor` decides how to condense older/less-relevant roles at presentation time. |
| `education` | `array \| null` | Granular entries (`degree`, `field_of_study`, `institution`, `location`, `start_date`, `end_date`, `thesis_or_focus`, `coursework[]`, `honors[]`, `projects[]`), or `null` if self-taught/skipped. |
| `certifications` | `array \| null` | Verified credentials (`name`, `issuer`, `issue_date`, optional `expiry_date`, `credential_id`, `url`), or `null` if skipped/none. |
| `honors_and_awards` | `array \| null` | Awards, competitions, peer-reviewed papers, patents, books (`title`, `issuer`, `date`, `category`, `details`, `url`), or `null` if skipped/none. |
| `hobbies_and_extracurriculars` | `array \| null` | Open-source communities, meetups, volunteering, sports, maker projects (`activity`, `role_or_context`, `details`, `highlights[]`, `url`), or `null` if skipped/none. |

---

## Core Field Rules

- **1:N `chapters[]` → `starls[]`:** Each chapter (representing a distinct title, team, or scope at a company) contains an array of `starls[]` (1:N relationship). Each STARL entry includes `title`, `category`, `situation`, `task`, `action`, `results`, `learning`, `metrics[]`, `technologies[]`, and `artifacts[]` (`title`, `url`).
- **Dates (`YYYY-MM` or `"Present"`):** Never use bare years (`2022`) or seasons (`Fall 2022`). `start_date` must be `<= end_date` and not in the future. Chapter dates must stay within parent role dates.
- **Zero Placeholders:** Values like `TBD`, `TODO`, `[Insert Date]`, `<Company>`, or `example.com` are hard validation errors.
- **Jurisdiction (`basics.jurisdiction`):** Capture `country_code` (ISO 3166-1 alpha-2, e.g., `"SE"`, `"GB"`, `"US"`, `"BR"`, `"IN"`, `"CA"`), optional `region` (e.g., `"CA"` for California, `"QC"` for Quebec), and optional `privacy_regime`.

---

## Validator Error Codes & Agent Recovery

| Code | Severity | Meaning & Required Agent Action |
| --- | --- | --- |
| `INVALID_JSON` / `MISSING_REQUIRED_FIELD` | Error | File unreadable or missing required core fields (`basics`, `core_competencies`, `experience`). Route to `candidate-profiler`. |
| `INVALID_DATE_FORMAT` / `INVERTED_DATE_RANGE` | Error | Bare year, season, invalid month, or `start_date > end_date`. Ask for exact `YYYY-MM` dates. |
| `CHAPTER_OUTSIDE_ROLE_DATES` | Error | A chapter's dates extend outside its parent company tenure. Ask to reconcile dates. |
| `PLACEHOLDER_DETECTED` | Error | Found `TBD`, `TODO`, `[Insert...]`, or dummy domain. Ask for verified value or remove/set `null`. |
| `SECTION_NOT_INTERVIEWED` | Warning | Optional section key (`education`, `certifications`, `honors_and_awards`, `hobbies_and_extracurriculars`) is missing. Ask the user about it; set to `null` if they skip. |
| `SECTION_EMPTY_UNCONFIRMED` | Warning | Section is `[]` instead of populated or `null`. Confirm whether to add entries or set `null`. |
| `MISSING_JURISDICTION` | Warning | `basics.jurisdiction` absent. Ask for country/region so `candidate-data-erasure` cites the right law. |
| `TIMELINE_GAP` / `DATE_OVERLAP` | Warning | Unexplained >3-month gap or overlapping full-time roles. Ask a single clarifying question. |
| `LONG_TENURE_UNSPLIT` | Warning | Role spans >=24 months without nested `chapters[]`. Ask if scope evolved across teams/promotions. |
| `MISSING_STARLS` / `INCOMPLETE_STARL` | Warning | Role/chapter has no `starls[]` or a STARL entry is missing S/T/A/R/L fields. Probe the missing letter. |
| `UNQUANTIFIED_RESULT` | Warning | STARL entry lacks concrete numbers/scale in `results` or `metrics[]`. Ask for measurable delta. |
| `INCOMPLETE_EDUCATION` | Warning | Education entry lacks `field_of_study` or `thesis_or_focus` / detail. Ask for degree focus or honors. |
