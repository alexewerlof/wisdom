# Job Hunting Ecosystem Map

The Job Hunting pillar (`job-hunting`) separates **career knowledge capture** from **application execution** so candidates maintain one verified, machine-readable source of truth (`candidate-profile.json`) across every job search — without ever bundling personal data inside reusable skills.

> **Routing Rule for AI Agents:** Never hallucinate career history, job requirements, or privacy statutes. Every downstream skill enforces a strict input gate: if `candidate-profile.json`, the Job Description (JD), or jurisdiction is missing, malformed, or severely mismatched, **refuse to fabricate output** and route the user to the appropriate upstream skill or ask for the missing inputs.

---

## Job Hunting Skills

| Skill | Primary Purpose | Required Inputs | Companion Handoff |
| --- | --- | --- | --- |
| **Candidate Profiler (`candidate-profiler`)** | Conducts a one-question-at-a-time STARL career interview, incrementally builds `candidate-profile.json`, and validates it with a zero-dependency Python 3 validator until all gaps are resolved. | User's career history (optional starter CV/LinkedIn export) + interactive answers, including legal **jurisdiction**. | Hands off validated `candidate-profile.json` to **`cv-tailor`**, **`interview-prep`**, and **`candidate-data-erasure`**. |
| **CV Tailor (`cv-tailor`)** | Generates a factual, ATS/Workday-safe 1–2 page CV tailored to a specific JD. Refuses to proceed without both inputs, flags malformed JSON (routing to `candidate-profiler`), and halts on severe profile-to-JD mismatch. | Valid `candidate-profile.json` + complete Job Description (URL, PDF, Markdown, or pasted text). | Keep the same chat open and continue with **`interview-prep`** (if shortlisted) or **`candidate-data-erasure`** (if rejected). |
| **Interview Prep (`interview-prep`)** | Runs deep web reconnaissance (company financials, news, culture reviews, interviewer dossiers) and produces a 4-part briefing + live mock drills for any interview stage (screening, coding, system design, executive, salary negotiation). | `candidate-profile.json` + target JD (ideally from the same `cv-tailor` conversation) + interview stage (and optional interviewer names). | Route back to **`candidate-profiler`** if new stories/metrics surface, or **`candidate-data-erasure`** if rejected. |
| **Candidate Data Erasure (`candidate-data-erasure`)** | Drafts jurisdiction-accurate statutory erasure requests (GDPR/UK GDPR, CCPA/CPRA, LGPD, India DPDP Act, PIPEDA/Law 25, etc.) targeting employers and recruitment sub-processors after rejection. | Rejection context (company, role, sender, date) + candidate identity & **jurisdiction** (from `candidate-profile.json` or asked explicitly). | Uses `basics.jurisdiction` captured in **`candidate-profiler`**. |

---

## Strict Input & Conversation Continuity Contract

1. **Zero Bundled Personal Data:** Skills never store a candidate's resume. The user provides their own `candidate-profile.json` in the conversation or workspace.
2. **Hard Refusal on Missing Inputs:**
   - `cv-tailor` **must refuse** until both `candidate-profile.json` and a readable JD are present. If `candidate-profile.json` is missing or malformed, instruct the user to run **`candidate-profiler`** to create, format, or enrich it.
   - `cv-tailor` **must halt on severe mismatch** (e.g., an engineer with zero sales background applying for a role requiring 10 years of enterprise sales) and ask the user whether to enrich `candidate-profile.json` via **`candidate-profiler`** or skip applying.
   - `interview-prep` is designed to run **in the same conversation as `cv-tailor`** so the JD and profile remain in context. If either is missing, **do not proceed** — instruct the user to return to their `cv-tailor` conversation or paste the missing JD and `candidate-profile.json`.
   - `candidate-data-erasure` **must not assume GDPR** when the candidate's jurisdiction is outside the EU/UK. Read `basics.jurisdiction` from `candidate-profile.json` or ask the user directly before drafting.

---

## How the Skills Connect

```mermaid
flowchart LR
    CP["candidate-profiler<br/>(STARL Interview + Validator)"] -->|"Produces candidate-profile.json"| CVT["cv-tailor<br/>(ATS-Safe Tailored CV)"]
    CVT -.->|"Missing/malformed profile<br/>or severe JD gap"| CP
    CVT -->|"Shortlisted (same chat:<br/>JD + profile in context)"| IP["interview-prep<br/>(Recon, Briefing & Mock Drills)"]
    CVT -->|"Rejected at screening"| CDE["candidate-data-erasure<br/>(Jurisdiction-Aware Erasure)"]
    IP -->|"Rejected at any round"| CDE
    CP -.->|"Supplies basics.jurisdiction"| CDE
```
