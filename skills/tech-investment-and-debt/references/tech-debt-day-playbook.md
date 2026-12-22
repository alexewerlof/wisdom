# Tech Debt Day Playbook (The Pragmatic 10% Policy)

Software naturally experiences **bit rot / software entropy** from external runtime drift, internal debt/bugs, and evolving product demands. Left unaddressed, the **Broken Window Theory** kicks in: the messier a codebase becomes, the less care engineers take with every new change.

---

## 1. Five Measurable Symptoms of Software Rot

Track these before pitching a tech-debt program so leadership sees concrete business drag:
1. **Decreasing MTBF:** More frequent production failures and incidents.
2. **Increasing Lead Time (LT):** Equivalent small user features take longer to build, review, and ship.
3. **Decreasing Efficiency:** Value delivered per unit of engineering effort drops steadily.
4. **Increasing TTR:** Time to repair defects *and* remedy root causes stretches out.
5. **Increasing TTFC (Time to First Commit):** New joiners struggle for weeks to safely touch the codebase.

### Good Debt vs. Bad Debt
- **Good Tech Debt:** Deliberate, explicit trade-off to accelerate discovery/shipping — paired with an immediate plan to repay it ASAP.
- **Bad Tech Debt:** Postponing quality out of laziness, poor estimation, or gatekeeping leadership with zero repayment intent. *(If you can't pay for it, don't take it.)*

---

## 2. The 10% Tech Debt Day Policy (One-Pager Template)

Why 10% (e.g., **biweekly "Tech Debt Friday"**)? Engineers often ask for 6-month freezes (unacceptable to Product) or 20% weekly; **10% biweekly** hits a pragmatic equilibrium that pays down debt within ~10 days while protecting feature velocity:

```markdown
# Team Policy: Biweekly Tech Debt Day (10%)

1. **Protected 10% Cadence:** Every second [Friday] is dedicated exclusively to technical debt, maintainability, testing, CI/CD, and observability — NEVER planned for regular feature/bugfix sprint tickets.
2. **First Rule:** Avoid creating unnecessary tech debt in the first place.
3. **Paired Ticket Rule:** Any PR that deliberately introduces tech debt MUST open and link a labeled `tech-debt` issue at merge time.
4. **Light on Meetings, Heavy on Collaboration:** Clear meetings on Tech Debt Day; favor mob/pair programming so cleanup spreads collective architecture knowledge instead of isolating one engineer.
5. **Leave It Better:** Every tech-debt change must add/update tests and documentation (including documenting intentional "do not refactor yet" decisions).
6. **Optional Demo & Discovery Feedback:** Share tangible wins at the next team demo and feed architectural insights back to Product.
```

### Handling Multi-Day Tech Debt (Too Big for One Friday)
1. **Slice it:** Break the refactor into safe, mergeable steps executed across several Tech Debt Days.
2. **PoV + Feature Piggyback:** Spike a quick Proof of Value on Tech Debt Day, then pay down the debt incrementally inside adjacent feature work (taking 1–2 extra days to clean the path while shipping the feature).
3. **Scoped Continuation:** Explicitly authorize 1–2 engineers to finish an in-flight cleanup across regular sprint days rather than abandoning it half-done.

---

## 3. Six Keys to Making Tech Debt Day Stick

1. **Communication:** Translate code health into business impact (incidents, velocity, onboarding speed) via retros and tech talks — build shared understanding before asking for buy-in.
2. **Consistency (Never Skip!):** Skipping Tech Debt Day "just for this one deadline" trains brains not to trust the cadence, causing it to quietly die. Fight for it.
3. **Discipline:** Protect leadership trust by publishing a crisp scope policy of what counts as Tech Debt Day work (vs. random hobby experiments).
4. **Measure as an Experiment:** Tie the cadence to tangible hypotheses — e.g., *"Investing 10% in Tech Debt Day will cut Change Failure Rate (CFR) by 50% and reduce Lead Time."* (Never let an OKR rotation cancel the underlying hygiene habit.)
5. **Flexibility:** Treat the practice like a product — dial up to 20% briefly during heavy debt recovery, dial down to 5% in healthy quarters, or move the day of the week to fit team rhythms.
6. **Review & Share:** Review completed debt items to spread architectural context and surface product-discovery improvements for PMs.
