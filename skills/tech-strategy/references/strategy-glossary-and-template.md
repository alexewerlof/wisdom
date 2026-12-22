# Strategy Glossary, Abstraction Levels & Document Template

## 1. Crisp Strategy Vocabulary (Stop Abusing "Strategy")

*"Vision creates a distant carrot; mission is for the rabbits; strategy is the alignment tool that gets the rabbits to the carrot."*

| Term | Abstraction Level | Typical Horizon | Crisp Definition |
| --- | --- | --- | --- |
| **Vision** | High / Abstract | 5+ years | Aspirational future world we want to help create (*"We envision a world where…"*). Rarely changes. |
| **Mission** | High / Abstract | Enduring | Our present purpose and role in building that vision (*"Everything we do aligns with our mission to…"*). |
| **Just Cause** | High / Abstract | Enduring | *(Simon Sinek lens)* Resilient to tech/market shifts, inclusive regardless of title, and service-oriented. |
| **Goals** | Intermediate | 1–5 years | Specific, measurable intermediate destinations fulfilling vision & mission. |
| **Roadmap** | Intermediate | Quarters–Years | Ordered map of **WHAT** steps/capabilities move us toward goals (intentionally light on exact resource/date locks). |
| **Milestones** | Intermediate | Per phase | Concrete observable checkpoints marking meaningful progress along the roadmap. |
| **Policies** | Intermediate | Reviewed periodically | Explicit guidelines/guardrails directing recurring day-to-day choices without re-escalating. |
| **Objectives / OKRs** | Low / Detailed | 1–4 quarters | Concrete short-term targets with measurable Key Results aligning specific teams toward a goal. |
| **Plan** | Low / Detailed | Sprints–Quarters | Concrete execution schedule adding **WHO**, **WHEN**, and **resources** to roadmap steps. |
| **Tactics** | Low / Detailed | Days–Weeks | Immediate actions solving an acute problem or executing one step of the strategy. |

### Why Abstraction Levels Matter
1. **Stakeholder fit:** Executives steer at Vision/Goals/Roadmap; teams need clear Policies, Objectives, and Coherent Actions to unblock daily decisions.
2. **Predictability:** Detailed plans collapse beyond ~2–4 quarters under market, regulatory, and tech shocks — planning too concretely too far ahead manufactures an illusion of control.
3. **Strategic pivoting:** Keep high-level Vision steady while flexibly swapping Goals/Plans when disruptive shifts invalidate old paths.

---

## 2. Compact Technical Strategy Document Template

Keep the document brutally scannable (avoid 30-page unread PDFs; link out to supporting `tdd` / `decision-record` / data appendices):

```markdown
# Technical Strategy: [Clear Title]

- **Owner / Co-Authors:** [Names — include cross-team contributors]
- **Status:** DRAFT (Gathering Diagnosis) | IN REVIEW | ACTIVE | SUPERSEDED
- **Time Horizon & Revisit Trigger:** [e.g., 18 months; revisit if X changes]
- **Scope / Impacted Org:** [Teams, clusters, or product lines]

## Executive Summary (30-Second Card)
- **Core Problem (1 sentence):**
- **Guiding Policy (1–2 sentences):**
- **Biggest Explicit Trade-Off (What We Say NO To):**
- **First Pilot & Measurable Success Signal:**

## 1. Diagnosis (WHY — Invest Most Effort Here)
- **Observed Symptoms & Business Impact:** [Data-backed metrics, incidents, cost, velocity drag]
- **Validated Root Causes (FAB-Tagged):** [Separate verified Facts from `[UNVERIFIED ASSUMPTION]`s]
- **Cultural & Operational Reality:** [Current WoW, skill gaps, friction that past attempts hit]
- **Why Now?** [Cost of inaction over next 12–24 months]

## 2. Guiding Policy (HOW — Signposts & Hard Choices)
- **Principles / Guardrails:** [3–5 crisp rules that settle recurring team-level trade-offs]
- **Explicit Non-Goals (What We Will NOT Do):** [Named tradeoffs that actually cost something]

## 3. Coherent Actions & Incremental Rollout (WHAT / WHO / WHEN)
| Step / Milestone | Coherent Action | Accountable Owner | Target Window | Definition of Done (DoD) |
| --- | --- | --- | --- | --- |
| Pilot (Small & Mature Sub-Org) | ... | ... | ... | ... |
| Scale Wave 1 | ... | ... | ... | ... |

## 4. Feedback Loops & Course-Correction Criteria
- **Leading & Lagging Metrics:** [Outcome metrics + control metrics to detect side effects]
- **Human Ground-Truth Checkpoints:** [How we listen to leaf-node engineers beyond dashboards]
```
