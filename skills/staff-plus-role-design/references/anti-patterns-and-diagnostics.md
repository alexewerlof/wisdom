# Technical Leadership Anti-Patterns & Diagnostics

## 1. The Non-Technical EM & "Staff-as-Surrogate" Anti-Pattern

Hiring a Staff Engineer to cover a non-technical EM's technical blind spots is one of the most destructive organizational anti-patterns. It creates **broken ownership** (mandate separated from knowledge) and shields leaders from engineers behind a lossy "tech translator."

### Why Non-Technical EMs Hurt Teams
- Default to generic "conflict resolution" when an engineering disagreement is purely logical and solvable via a `poc`, `decision-record`, or data.
- Depend on one "favorite developer" to chew and feed technical context — alienating peers and skewing promotions.
- Get in the way during production incidents and fail to defend their team against unrealistic executive expectations.
- Hire on "chemistry / culture fit" rather than technical substance — biasing against neurodivergent or quieter strong engineers.
- When they hire a single Staff Engineer as their technical arm, the Staff becomes an unaccountable **techno-king** while burning their technical edge attending manager meetings.

*(Pat Kua's 5 EM Archetypes — Tech Lead, Team Lead, Delivery, Product, Lead of Leads — vary in emphasis, but **every** EM level requires active technical literacy. Higher-level leaders need **more**, not less, technical judgment because stakes are higher.)*

### The 9-Point EM Technical Literacy Diagnostic
1. Do you understand what your engineers do day-to-day beyond high-level abstractions?
2. When engineers hit a gnarly technical problem, do they come to you for ideation — or treat you as outdated?
3. Do you spot technical disagreements firsthand (reading repos, PRs, TDDs), or only via one favorite translator?
4. Can you weigh architectural trade-offs yourself without dragging engineers into every leadership meeting?
5. Is most of your week eaten by admin? *(Fix HR tooling or get admin support — never use Staff as an engineering admin.)*
6. Can you draw your team's architecture diagram and explain its testing and CI/CD pipeline from memory?
7. Do you actively **sponsor** engineers (opening doors), not merely delegate or coach from afar?
8. Can you push back on executives when a "small feature" hides massive technical complexity?
9. If the EM title vanished tomorrow, could you still contribute as a software engineer?

---

## 2. Why Will Larson's 4 Staff Archetypes Become Anti-Patterns

Will Larson's four archetypes (*Architect, Tech Lead, Solver, Right Hand*) are useful descriptive lenses — **never job titles**. The best Staff+ engineers fluidly switch hats as situations demand. Locking someone into one archetype causes predictable failure:

| Archetype Treated as Title | Failure Mode | Remedy |
| --- | --- | --- |
| **1. Architect** | Architecture is ONE concern of software engineering (alongside QA, Ops, Security, Data). Full-time architects lose hands-on fluency, avoid on-call, become bottlenecks, and morph into **Ivory Tower Architects**. | Keep Staff+ hands-on in code and on-call; consult on architecture case-by-case instead of gatekeeping every decision. |
| **2. Tech Lead (Single Team)** | Overkill for one team where a technical EM should already cover technical leadership; splits tech accountability across two titles. | Restrict single-team Staff placement to **temporary** scenarios (new Staff onboarding, new EM on legacy tech, acute debt rescue). |
| **3. Solver (Coding Machine)** | Super-skilled solo coder without soft skills or horizontal leverage. Calling them Staff confuses the ladder and signals soft skills don't matter. | Decouple pay from title (`Senior Engineer 1 / 2 / 3`) to reward deep solo mastery without diluting Staff leadership expectations. |
| **4. Right Hand (Borrowed Authority)** | Tempts Staff to pull borrowed executive rank instead of earning alignment through logic, trust, and follow-me leadership — losing raw peer feedback from engineers. | Embrace the **lack of mandate** as a feature: it keeps engineers honest with you and forces durable influence skills. |

---

## 3. Ivory Tower Architect (ITA) Diagnostic

An **Ivory Tower Architect** (*Monkey with a Gun*: mandate without up-to-date knowledge or on-call responsibility) often rebrands as *Staff, Principal, or Distinguished Engineer* without changing behavior.

### 14 Concrete ITA Symptoms
1. Pretty boxes-and-arrows diagrams divorced from how production actually behaves.
2. Claims to speak for "the engineers" in exec rooms while rarely pairing, coding, or living devs' daily pain.
3. Answers `2 + 2` with an algebra lecture — drags simple problems into abstract comfort zones.
4. Hides behind expensive, recurring Technical Committees (see the `ephemeral-taskforce` skill).
5. Acts like a retired developer preaching context-free "best practices" while avoiding implementation.
6. Claims credit for wins; blames "execution / immature engineers" for failures.
7. Never on-call for the systems they claim to own.
8. Name-drops *"At Google/Amazon we did…"* (cargo culting rituals without context).
9. Demands gatekeeping approval over decisions, creating queues and bad context-free calls.
10. Focuses on high-visibility, low-impact **preening** (mandating tech radars, handbooks, premature standards without helping migrate).
11. Calls peers "immature" instead of investing in upskilling or org architecture.
12. Designs paper-perfect systems that are flaky in production.
13. Treats lower-level engineers as interchangeable spreadsheet rows.
14. Skilled engineers actively route around them (downplaying changes, shipping before asking, or skipping improvements).

*(Note: **Benign ITAs** — helpful historians/presenters who don't gatekeep — don't cause active harm, though they should still be evaluated against their salary band.)*

### The 3L Audit for Spotting an ITA
- **Look:** More time in executive meetings and preening than touching code/systems; relies on politics as technical shelf life expires.
- **Listen:** Refers to *"engineers"* in the third person (*"engineers implement my designs"*); eloquent in exec rooms while leaf-node devs have never worked with them.
- **Learn:** Pull them into a concrete technical/incident drill-down — illusions of knowledge collapse under follow-up questions.

### How Not to Become an ITA
1. **Stay on-call (or in the incident loop)** for systems you influence so pain reaches your calendar.
2. **Stay available to leaf-node engineers** — dismantle title walls; work shoulder-to-shoulder.
3. **Keep your axe sharp selectively** — build PoCs, review PRs, teach what you learn (teaching exposes gaps), and focus vertical depth using a Tech Radar rather than pretending to know everything.
4. **Never claim mandate where you hold no responsibility** — limit vertical scope intentionally.
