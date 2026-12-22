# FAB Discipline, Trade-Offs & Concern Priority

Every strategic bet, optimization, or transformation fails for the same root cause: **mistaking subjective beliefs and hype for verified facts**. Apply these shared ground rules across all `tech-strategy` skills.

---

## 1. Separate Facts, Assumptions, and Beliefs (FAB)

*(Adapted from John Cutler's FAB framework)*

Before committing budget, headcount, or architectural change, label every key claim explicitly:
- **Fact:** Directly verified via telemetry, production logs, user research, revenue/cost reports, or reproducible experiments.
- **Assumption:** A testable hypothesis we currently treat as true without empirical verification — always tag `[UNVERIFIED ASSUMPTION]` and test cheaply before going big-bang.
- **Belief:** A value judgment, past-employer habit, or philosophical opinion (*"microservices scale better"*, *"Rust is safer"*). Valid as an input to discussion, **never** as proof.

---

## 2. Perception vs. Perspective

- **Perception** is subjective — shaped by one person's limited career trajectory, employer history, or the last book they read.
- **Perspective** is holistic observation built by deliberately soliciting **multiple opposing views** without premature judgment.

Never validate a big strategy or rewrite solely inside an echo chamber of fans. Actively recruit and protect **organizational truth-tellers** (the canaries in the coal mine who call out BS early before it becomes expensive to clean up).

---

## 3. Default Concern Priority Stack

Trade-offs are multi-dimensional. Before optimizing or designing a system, explicitly agree on your product's ranked **Concern Priority** (adjust per domain — e.g., a mobile game engine may rank performance above maintainability):

1. **Security**
2. **Reliability**
3. **Usability** *(Accessibility & UX)*
4. **Maintainability** *(Developer Experience / DX)*
5. **Cheaper Runtime Cost**
6. **Higher Performance**

*How to use it:* A change that hurts Maintainability (#4) to safeguard Reliability (#2) is defensible; a change that increases Security risk (#1) or Maintenance cost (#4) solely for marginal Performance (#6) requires extraordinary data-backed justification.

---

## 4. Universal Strategic Heuristics

- **Ask the Cost of Postponing:** Whenever someone pitches an upfront investment, ask *"How long can we postpone this, and what is the concrete cost of doing it later?"* If the problem is hypothetical or far away, it is likely a **Tech Bet**.
- **Know *can* vs. *should*:** Just because an engineering team *can* build, rewrite, or optimize something does not mean the business *should* pay for it.
- **Fit Practice over Best Practice:** Every "best practice" worked in a specific context, budget, talent bar, and era. Demand explicit fit to *your* environment.
