# Web Reconnaissance, Stage Matrix & 4-Part Briefing Guide

Use this guide during Phase 1 (web intelligence) and Phase 2 (briefing & mock drills) once `candidate-profile.json`, the target JD, and the interview stage are verified.

---

## Phase 1: 4-Stream Web Reconnaissance Checklist

Execute targeted searches before writing advice (if web access is unavailable in the user's environment, state that plainly and tag unverified external facts `[DATA NEEDED]`):

1. **Financial Health & Business Trajectory**
   - *Public:* Latest 10-K / 10-Q, earnings call highlights, YoY revenue/margin trends, guidance.
   - *Private / Scale-Ups:* Recent funding rounds, lead investors, valuation/runway signals, headcount expansion or layoffs, acquisitions, restructuring.
2. **Recent News, Launches & Engineering Events**
   - Flagship product launches, strategic pivots (e.g., AI rollout, cloud migration, new markets), public incident postmortems, security disclosures, or architecture blog posts.
3. **Ground-Level Culture & Compensation Sentiment**
   - Search **Glassdoor**, **Blind**, **Indeed**, **Levels.fyi**, and **Reddit**:
     - *Engineering culture:* CI/CD maturity, deployment cadence, tech debt vs. feature-factory pressure.
     - *On-call & sustainability:* Pager fatigue vs. healthy rotation and blameless postmortems.
     - *Leadership & reorgs:* Transparency, reorg frequency, psychological safety.
     - *Compensation & leveling:* Real level bands, equity structure, promotion velocity.
4. **Interviewer Dossiers (When Names/Roles Are Provided)**
   - Search LinkedIn, GitHub, personal blogs, podcasts, conference talks, and technical posts for:
     - *Career pedigree:* Past companies, tenure, internal promotion vs. recent external hire.
     - *Technical stance:* Publicly stated opinions (e.g., monorepo vs. polyrepo, DDD, platform engineering, testing philosophy, product-led growth).
     - *Shared touchpoints:* Common past domains, open-source ecosystems, or architectural interests with the candidate.

---

## Stage-Specific Evaluation Matrix

Adapt Part 3 (questions/drills) and Part 4 (reverse questions) to the exact interview format:

| Interview Stage | Primary Signal Evaluated | Prep Focus & Drill Style |
| --- | --- | --- |
| **Recruiter / TA Screen** | Role fit, motivation, timeline, leveling, comp alignment | Crisp 90-second career arc, "Why now / why here", comp range framing without underselling. |
| **Hiring Manager** | Execution ownership, team charter fit, collaboration, conflict resolution | Deep STARL stories matching JD's top 3 pain points, management/autonomy alignment. |
| **Coding / Live Technical** | Problem decomposition, code clarity, edge cases, testing, communication under pressure | Language-specific idioms from profile, trade-off narration, complexity analysis, test-first habits. |
| **System Design / Architecture** | Requirements scoping, bottlenecks, reliability/SLOs, failure modes, pragmatic trade-offs | Back-of-envelope sizing, failure-mode walkthrough, explicit trade-off matrix, grounded war stories. |
| **Executive / Bar Raiser** | High-ambiguity strategy, org-wide influence, business acumen, hiring-bar judgment | Cross-team consensus stories, commercial/FinOps impact, principled pushback narratives. |
| **Peer / Culture Fit** | Day-to-day collaboration, code review empathy, mentorship, cross-functional friction | Concrete debugging, PR review, mentoring, and PM/design alignment stories. |
| **Salary / Offer Negotiation** | Market value clarity, total-comp levers, collaborative firmness | Levels.fyi/market benchmarks, base vs. equity vs. sign-on vs. level levers, scripted counter-offers. |

---

## Phase 2: 4-Part Strategic Briefing Structure

1. **Part 1: 60-Second Role & Company Primer**
   - *What they actually do* (business model & revenue engine from recon).
   - *Why this role exists right now* (the operational or strategic pain driving the hire).
   - *First 90 days mandate* (top 3 expected outcomes).
   - *Stage objective* (exactly what this interviewer is grading).
2. **Part 2: Fit, Gap & Bridge Analysis**
   - *Why the candidate fits:* Map 3–5 JD priorities directly to verified metrics in `candidate-profile.json`.
   - *Vulnerabilities:* Honest list of perceived gaps (short tenures, role transitions, adjacent tech stack, new industry).
   - *Bridge strategies:* Fact-based, non-defensive reframes anchored in proven track record.
3. **Part 3: 5–8 Anticipated Questions & STARL / Round Drills**
   - Tailored to **stage + company sector + interviewer persona**.
   - For each question: **Interviewer Intent (The Hidden Test)**, **Recommended Career Anchor** (exact role/chapter in `candidate-profile.json`), and **STARL Outline** (S, T, A, R with verified numbers, L).
   - For **Coding / System Design / Negotiation**, include realistic prompts, evaluation rubric, and structured response frameworks.
4. **Part 4: Dual-Purpose Reverse Questions**
   - *Category A — High-Impact Impression Questions:* Anchor in recon findings (recent launches, earnings/funding constraints, or the interviewer's talks/posts) to signal senior judgment.
   - *Category B — Truth-Seeking Team Health Questions:* Probe real on-call/incident culture, eng-vs-product decision friction, chronic tech debt/toil (informed by Glassdoor/Blind), and what separated past hires who thrived from those who struggled.

---

## Interactive Live Mock Interview Mode

After delivering the briefing, offer **Live Mock Interview Mode**:
1. Adopt the specific interviewer's persona and stage format.
2. Ask **one realistic question at a time** (including follow-up probes on vague claims).
3. Grade each candidate response on: (a) STARL completeness, (b) grounding in `candidate-profile.json` metrics, (c) conciseness, and (d) directness toward the interviewer's hidden test — then give a concrete 2–3 line rewrite tip before moving to the next question.
