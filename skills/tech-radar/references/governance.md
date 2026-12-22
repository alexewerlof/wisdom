# Tech Radar Governance, Rings & Data Schema

A Tech Radar organizes an organization's technology portfolio along two axes: **Quadrants** (what kind of thing it is) and **Rings** (our current organizational stance and maturity level).

---

## 1. Quadrants (Standard 4)

1. **Techniques:** Engineering practices, architectural patterns, and delivery methodologies *(e.g., Trunk-Based Development, Consumer-Driven Contracts, Multi-Window SLO Burn-Rate Alerting)*.
2. **Platforms:** Foundational infrastructure, cloud services, runtimes, and internal developer platforms *(e.g., Managed Kubernetes, Kafka, Snowflake, Internal CI/CD Platform)*.
3. **Tools:** Software used to build, test, secure, observe, or deploy systems *(e.g., Terraform, OpenTelemetry, GitHub Actions, Renovate)*.
4. **Languages & Frameworks:** Programming languages, core SDKs, and application frameworks *(e.g., TypeScript, Go, Java + Spring Boot, React)*.

---

## 2. Maturity Rings

Choose either the **Standard 4-Ring Model** (Thoughtworks) or the **Lean 3-Ring Model** (great for smaller/faster organizations):

| Standard 4-Ring | Lean 3-Ring Equivalent | Organizational Meaning & Rules |
| --- | --- | --- |
| **Adopt** | **Adoption** | **Paved road / safe default.** Strongly recommended where applicable. Teams can adopt freely without extra cross-org approval; supported by shared platform/PRR defaults. |
| **Trial** | **Incubation** | **Worth pursuing in a limited, real-world scope.** Ready for a team that can comfortably handle operational risk to evaluate empirically (backed by an approved `decision-record` and often a `poc`). |
| **Assess** | *(Folded into Incubation or Watchlist)* | **Worth exploring / researching.** On our radar to understand potential impact, but *not* yet approved for production workloads. |
| **Hold** | **Deprecated** | **Proceed with extreme caution / do not start new usage.** Existing usage should be sunset or migrated away when feasible (due to operational pain, cost, security risk, or better *Adopt* alternatives). |

---

## 3. Mutual Integration with Other Written Formats

A Tech Radar dies quickly if it lives as an isolated slide deck. Keep it alive by wiring three hard feedback loops:

```mermaid
flowchart TB
    DR["Decision Record (DR / ADR)<br/>Evaluates new tech vs. baseline"] -->|"Approved: Incubate / Adopt / Hold"| TR["Tech Radar<br/>(Live Governance Map)"]
    TR -->|"Checked during design"| TDD["TDD<br/>Flags non-Adopt choices"]
    TDD -->|"Needs approval for non-Adopt"| DR
    TR -->|"Defines paved-road defaults"| PRR["PRR<br/>Audits production readiness"]
    PRR -->|"Promotes proven patterns / flags pain"| TR
```

1. **Decision Record (`decision-record`) ↔ Tech Radar:** Every movement of a blip into *Trial/Incubation*, *Adopt*, or *Hold/Deprecated* should link to the `DR-XXX` that established the rationale (and if ADRs + Tech Radar live in the same Git repo, update both in the **same Pull Request**!).
2. **TDD (`tdd`) → Tech Radar:** Any technology chosen in a TDD outside the *Adopt* ring must be explicitly flagged in the TDD's *Technology Choices* table with a rationale or linked `decision-record`.
3. **PRR (`prr`) ↔ Tech Radar:** PRRs check whether a service uses *Hold* or experimental tech without on-call maturity, while recurring PRR lessons help promote proven tools into *Adopt* (or demote painful tools into *Hold*).

---

## 4. Machine- & Human-Readable Blip Schema

Store radar entries in a simple structured file (CSV, JSON, or Markdown table) so it renders in visualizers (e.g., Thoughtworks BYOR) **and** is directly readable by AI coding agents:

| Field | Required? | Description |
| --- | --- | --- |
| `name` | Yes | Concise blip name (e.g., `OpenTelemetry`, `GraphQL Federation`). |
| `quadrant` | Yes | `Techniques` \| `Platforms` \| `Tools` \| `Languages & Frameworks` |
| `ring` | Yes | `Adopt` \| `Trial` \| `Assess` \| `Hold` *(or `Adoption` \| `Incubation` \| `Deprecated`)* |
| `isNew` / `moved` | Yes | `new` \| `moved_in` \| `moved_out` \| `no_change` (tracks trajectory over time). |
| `owner` | Yes | Team, guild, or community of practice maintaining operational expertise. |
| `decision_record` | Recommended | Link to `DR-XXX` / `ADR-XXX` explaining *why* it sits in this ring. |
| `last_reviewed` | Yes | `YYYY-MM-DD` (enables automated staleness alerts!). |
| `description` | Yes | 2–4 concrete sentences: *when to use it, known operational gotchas, and recommended alternative if `Hold`.* |
