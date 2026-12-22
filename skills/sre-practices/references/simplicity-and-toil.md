# Simplicity & Toil Reduction

---

## 1. Simplicity

> **The price of reliability is the pursuit of utmost simplicity.**

Simplicity is a core SRE principle. Complex systems have more failure modes, are harder to debug, and increase cognitive load on operators. Less code and fewer features often correlate with better reliability.

### Why Simplicity Matters

- **Reduces cognitive load:** Simple systems are easier to understand, monitor, and debug during [incidents](./incidents-and-playbooks.md).
- **Fewer failure modes:** Every component, dependency, and code path introduces potential failure points.
- **Easier automation:** Simple, well-understood systems are easier to automate, reducing toil.
- **Faster recovery:** When things break, simple systems are faster to diagnose and repair (lower MTTR).

### SRE's Role in Simplicity

SREs push for simplicity as part of their job:
- Incentivizing reduction in **accidental complexity** — complexity arising from implementation choices rather than the problem itself.
- Challenging unnecessary features, dependencies, and architectural layers.
- Advocating for designs that are **easy to operate**, not just easy to build.

### Resisting Complexity Creep

Systems naturally drift toward complexity over time: features accumulate, dependencies multiply, and temporary workarounds become permanent. **Continuous attention** is required to resist this drift. Regular [iteration](./ownership-and-iteration.md) on system design, coupled with SLOs that constrain unchecked feature velocity, helps preserve simplicity.

---

## 2. Toil

**Toil** is repetitive, predictable, manual work tied to maintaining a service. It is **not** the same as technical debt — toil is operational overhead that scales with service growth.

### Five Characteristics of Toil

1. **Manual:** Requires human intervention each time.
2. **Repetitive:** The same task occurs over and over.
3. **Automatable:** A machine could do it with the right tooling.
4. **Tactical:** No enduring value is created by doing the work.
5. **Scales with growth:** More services or more traffic means more toil.

### Why Toil Matters (`<50%` Target)

SRE teams should aim for **less than 50% toil** in their workload. Once toil overwhelms a team, actual engineering work — improving reliability, paying down technical debt, and iterating on SLOs — stops happening.

Automating toil is key to reliability and speed at scale. Rote, algorithmic pages should be eliminated through automation.

### Reducing Toil with SLOs

SLOs help reduce toil by providing an objective framework for prioritization:
- If an operational task **does not threaten the error budget**, it may be safe to defer or eliminate it entirely.
- Looking at toil in larger aggregates helps identify recurring patterns worth investing engineering time to automate.
