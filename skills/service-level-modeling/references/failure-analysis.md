# Failure Analysis & Risk Sorting

Failure is central to [service modeling](./service-modeling.md) because it is what we are trying to prevent or bound in order to improve performance and reliability.

### The 2D Failure Matrix (Grid / Mesh)

Model failures on a 2D intersection grid:
- **Axis 1 (Consumers / Tasks):** Goal-oriented tasks grouped by consumer type (e.g., paying a bill, tapping a mobile button to open a car boot/trunk, a doctor transcribing a medical session, verifying a piece of text, or an internal dev team deploying via an Internal Developer Portal).
- **Axis 2 (Providers / Services):** Logical services and their concrete providers (people, systems, technology).

**Failures occur at the intersections** of these edges. Capture all five properties below for every candidate failure intersection:

1. **Symptom:** How the consumer knows that something is broken.
2. **Consequence:** How that symptom affects the consumer in achieving their goal (their task).
3. **Business Impact:** How the consequences hurt the business.
4. **Impact Level (0–100):** Quantified business severity (`100` = most severe, `0` = not important).
5. **Likelihood:** The possibility of the failure occurring.

---

## 1. Failure Symptom (Symptom vs. Root Cause)

How would the consumer know that something is broken? Always distinguish **symptoms** from **root causes**:

1. The **symptom** is *what* the consumer sees.
2. The **root causes** or contributing factors happen inside the service providers.

> **Boundary Principle:** In the context of Service Levels, we are only interested in **symptoms**, because that is how the consumer perceives failure. Service Levels are set at the boundaries between teams — what goes on inside the team is not the consumer's business.

### Linking Symptoms to Metrics

Link every candidate metric explicitly to the failure symptom(s) it measures. This establishes traceability between what you instrument and what the consumer actually experiences.

---

## 2. Failure Consequence

What are the consequences of the failure for the consumer?

1. The **symptom** is *what* tells the consumer that something is wrong.
2. The **consequence** is *how* that symptom affects the consumer in achieving their goal (their [Task](./service-modeling.md#task-job-to-be-done)).

Even when a task technically finishes, capture the full consequence spectrum:
- **Complete task failure:** User cannot complete the goal (e.g., boot stays locked, bill unpaid).
- **Manual fallback:** User switches to an alternate or manual workflow (higher friction and cost).
- **Downstream friction:** Delays or complicates subsequent tasks in the journey.
- **Emotional / reputational hit:** User gets frustrated, loses trust, or curses the company.

---

## 3. Failure Business Impact, Impact Level & Likelihood

- **Business Impact:** How does this failure affect the ability of the business to make or save money? Think about the **money, time, and resources** lost when this failure occurs.
- **Impact Level (`0–100`):** A quantified measure of negative business impact where `100` is the most severe and `0` means not important at all. Use this score to prioritize metrics (and in turn SLIs) based on the risks they monitor.
- **Likelihood:** Captures how likely the failure is to occur, helping prioritize which risks deserve the most attention alongside their business impact.

---

## 4. Risk Sorting

Not all failures are created equal — some carry a far greater business impact than others.

Sort the identified failure risks in descending order of **business impact** (most impactful risk at the top), weighing **likelihood** alongside severity. Focus your initial SLI modeling on the highest-impact risks rather than trying to measure everything at once.

---

## 5. Service Degradation vs. Service Disruption

Distinguish two distinct failure states when analyzing consumer symptoms and blast radius:

### Service Degradation

**Service Degradation** is a state where a service's **core capabilities remain available**, but operate with poor quality (such as high latency or inconsistent/wrong data). Formally in the service level model, it occurs when Service Level Status (`SLS`) drops below the `SLO`, initiating error budget burn.

**Key Nuances:**
- **Can be worse than disruption:** In specific business contexts, degradation is more damaging than a total outage — for example, an e-commerce site showing incorrect lower prices can incur higher financial loss than a site that is completely unreachable.
- **Blast radius:** Degradation often affects only a **subgroup of consumers** (e.g., users in one region, on an older software version, or on the free tier) rather than the entire user base.
- **Mitigation via fallback:** Service degradation is the intentional outcome of a **fallback** strategy, prioritizing business continuity by providing reduced functionality or lower performance when the primary system fails.
- **Cascading effect:** One service's total disruption or outage can manifest as a service degradation for its upstream consumers if they implement graceful degradation.

### Service Disruption

**Service Disruption** occurs when a service's **core capabilities stop completely**. Formally in the service level model, it is distinguished from degradation as rapid, sustained error budget burnout.

**Key Nuances:**
- **Disruption vs. Outage:** Often used interchangeably, but an **outage** specifically refers to a disruption long or serious enough to carry **dire consequences**, such as legal issues or SLA penalties.
- **Blast radius:** A disruption typically affects **all users** and creates impact levels beyond "business as usual."
- **Contextual severity:** While a disruption is a total stop, a **degradation** (e.g., displaying incorrect lower prices) can sometimes be **more financially damaging** than a total disruption where the site is simply unreachable.
- **Upstream translation:** A total disruption in one service should ideally manifest only as a **service degradation** for its consumers when they have implemented graceful degradation or fallback patterns.
