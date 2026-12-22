# VOD/HOD/DTT, Team Sizing & Diagnosing Org Bloat

## 1. Organizational Distance Metrics

- **VOD (Vertical Organizational Distance):** Number of people between two individuals along the same vertical reporting line.
- **DTT (Distance To Top):** VOD from an individual to the top executive (CEO / Dept Head). **MAX DTT** measures how far leaf-node builders sit from decision-makers.
- **HOD (Horizontal Organizational Distance):** Number of hops through the org hierarchy between two peers across silos. High HOD stalls cross-team alignment when local OKRs conflict.

### The 80% Glass Model (Delay · Distortion · Reduction)
Treat every management layer as an 80% transparent sheet of glass (20% signal loss per hop). Stack 4–5 middle-management layers and visibility drops near zero in **both** directions:
- **Bubble-Up Loss:** Leaf-node engineers hold ground truth, but executive summaries strip nuance and power asymmetry suppresses bad news — leaving executives flying blind on gut feelings or McKinsey decks.
- **Trickle-Down Loss:** Clear C-suite strategy blurs into buzzword slides at the bottom — leaf nodes shrug and ignore leadership until crisis hits.
- **Delay (The Flexible Screwdriver):** Long chains between *executives* and *executors* destroy agility during fast market/AI shifts.
- **Warning:** *"Alignment"* alone is not the goal — perfect top-down alignment without bottom-up truth simply **scales bad decisions faster**. And remember: *most "politics" is just reasonable conversations held in rooms you were not in.*

### Four Non-Reorg Ways to Shrink VOD Today
1. **Tiered Async Decision Records (`decision-record`):** Push decisions down to execution owners; escalate only high-blast-radius tiers.
2. **Skip-Levels (5–10% bandwidth):** Direct 1:1s with `VOD ≥ 1` (`focus-and-async-communication`).
3. **Weekly Async Brief Report-Down:** Concise Friday Slack/Teams broadcast directly from leadership to all builders.
4. **Stay-Interviews:** Proactive listening sessions with real key builders (not yes-people).

---

## 2. When a Team Is Too Big (Specialists vs. Generalists)

A 14-person (11-engineer) team often isn't broken by raw headcount — **boring standups and phantom side-favor work are symptoms of missing shared goals and specialist silos.**

### Why Halfway Fixes Usually Fail
- **Async Slack standups:** Turn dialogue into unread status reports nobody reads because teammates don't share context.
- **Concern-based sub-teams (Frontend vs. Backend):** Reintroduce handovers and unfair on-call splits within hours.
- **Fluid dual-standups / ad-hoc feature taskforces:** Double meeting load, lock people into slices, and leave orphan features with zero maintenance owners.

### The Generalist + Mob Programming Remedy (and Honest Side Effects)
Dropping narrow specialist hats (*"Good engineers are problem solvers, not meat wrapped around a tool"*) and pairing via **Mob Programming** (plus modern AI copilots) eliminates internal handovers, eliminates specialist idle-time **fake work** (bikeshedding, premature tooling), and unlocks Autonomy + Mastery + Purpose.

**Plan proactively for two real side effects:**
1. **High Utilization & Burnout Risk:** Removing specialist slack pushes everyone "hot" — protect sustainable WIP intake, vacation, and dedicated learning time (and expect some rigid specialists to leave).
2. **Shallower Deep-Tech Mastery:** Generalists context-switch across frontend, backend, CI/CD, and cloud — invest in focused learning needs (*narrow what's needed for THIS product*, not every tool on Earth) and targeted SME coaching when genuine deep bottlenecks appear.

---

## 3. Diagnosing Org Bloat & "Fake Work" (Pre-Layoff Warning Signs)

Headcount obeys diminishing returns (Mythical Man-Month): past organizational thresholds, overhead multiplies faster than market-monetizable value. Audit for these bloat symptoms early:
- People dedicated to **"work around the work"** (coordinating coordinators, endless decks, ceremonial roles).
- **Fragmented narrow titles** blocking each other.
- **Fake products & poster pieces** built for executive career resumes rather than customers.
- **Premature celebration & show-off culture** hiding unresolved systemic failures.
- **Broken ownership** across tall, opaque silos.
