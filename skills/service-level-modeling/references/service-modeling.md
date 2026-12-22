# Service Modeling

Service modeling is the act of identifying **Service Providers**, **Services**, **Consumers**, **Stakeholders**, **Tasks**, and their relationships — establishing the exact boundary where reliability is perceived and measured.

---

## Service Provider

Before defining service levels, identify the entity providing the service.

A provider may be people, software, hardware, or a broader system boundary, depending on what actually owns and delivers the capability to the consumer. Choose the provider boundary that best matches what the consumer depends on and what the assessment can meaningfully improve.

You do not need to list every service provider up front. As a rule of thumb, start with **consumer-facing services** and work inward as you model the system, adding underlying service providers only as needed.

---

## Service

A **Service** is a capability or solution to one or more **Tasks** for one or more **Consumers**.

- It is provided by a **Service Provider** (which can be a microservice, database, API gateway, LLM engine, hardware, or similar system) and consumed by a **Service Consumer**.
- The **SLI** defines how consumers perceive the **Service Level** of the service.
- The **SLO** sets a commitment for it.
- The **Service Owner** [owns](./ownership-and-iteration.md) the service.

One of the most common types of service is a backend API. A front-end application can also be considered a service depending on the problem it solves for end users.

> **Common Confusion:** Engineers sometimes confuse *service* with *microservices* or other components/systems that merely provide a service. Focus on the consumer's perspective: **what capability or solution does the consumer receive?**

Always map **Consumed By**: which tasks depend on this service, and for which consumers?

See also: [Service](https://blog.alexewerlof.com/p/service)

---

## Consumer (Service Consumer)

A **Consumer** consumes a Service provided by a Service Provider to achieve a goal.

A consumer may be end users, another application, an internal team, an external partner, or another system that depends on the service. Describe the real user of the service clearly enough that its **Task** and failures can be assessed from that consumer's perspective:

- **Internal services:** the consumer can be a group of people, a system, or a component.
- **External services:** the consumer can be a customer, a partner, or a third-party system.

Give each consumer a clear name and description so it stays unambiguous throughout the service level definition.

See also: [Service Level Terminology](https://blog.alexewerlof.com/p/service-level-terminology)

---

## Stakeholder

A **Service Stakeholder** is an entity who has a say in the **level of the service**, **how it is quantified (SLI)**, and **the level of commitment (SLO)**.

- For services facing end users or internal consumers (e.g., other teams), the **consumer** is one stakeholder.
- Stakeholders are not limited to consumers. Often business stakeholders — such as Product Managers, Chief Product Officer, or Legal (in the case of an SLA) — also have a say in the SLI, SLO, and consequently the error budget.

---

## Task (Job To Be Done)

A **Task** defines *why* a consumer uses one or more services. Other names are **JTBD** (Job To Be Done), *Use Case*, *user need*, *user requirement*, or *user story*.

A task is typically part of a *user journey*, *customer journey*, or *consumer journey*, but in service modeling we are specifically interested in:
1. What the consumer is trying to achieve, and
2. What will happen if they fail.

**Why Task matters:** One of the biggest pitfalls in service level modeling is measuring **vanity metrics** instead of the consumer experience that ties to business objectives. An SLI should always be measured from the perspective of the consumer, and the Task formalizes that perspective.

- *Example:* If the consumer is a website using an API service, its task can be `"Get user data from API"`.
- A single service may satisfy many tasks for the same consumer or across multiple consumers.

See also: [Service Level Terminology — a visual guide to service modeling](https://blog.alexewerlof.com/p/service-level-terminology)

---

## Service Level

In the context of service modeling, the **Service Level** of a service is its reliability and performance from the **consumer's perspective** and their **tasks**.

---

## Service Owner

The **Service Owner** owns the service provided by the Service Provider. Confirming ownership ensures every modeled service and metric has an accountable actor with the required **knowledge**, **mandate**, and **responsibility** — see [Ownership](./ownership-and-iteration.md).
