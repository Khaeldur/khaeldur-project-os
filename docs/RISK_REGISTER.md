# ProjectOS Risk Register

**Document Purpose:** Identify, assess, and track risks that could prevent ProjectOS from achieving its goals. This is a living risk management artifact, not a one-time assessment.

**Owner:** ProjectOS Core Maintainers
**Last Updated:** 2026-03-12
**Status:** Active

---

## 1. Purpose

Every project carries risk. Projects that do not track their risks carry more. This register ensures that ProjectOS acknowledges threats to its success and defines treatment strategies before those threats materialize.

This register covers:
- **Project risks** -- threats to delivery, adoption, and sustainability.
- **Technical risks** -- threats to system integrity, security, and reliability.
- **Governance risks** -- threats to decision-making quality and organizational alignment.

It does not cover:
- **Operational incident risks** -- those belong in `RUNBOOK.md` and `INCIDENT_RESPONSE.md`.
- **Security threat modeling** -- that belongs in `THREAT_MODEL.md`.

---

## 2. Risk Assessment Framework

### 2.1 Likelihood Scale

| Level | Label | Definition |
|-------|-------|-----------|
| 1 | Rare | Unlikely to occur within the next 12 months. |
| 2 | Unlikely | Could occur but not expected. Less than 25% probability. |
| 3 | Possible | Reasonable chance of occurrence. 25-50% probability. |
| 4 | Likely | More probable than not. 50-75% probability. |
| 5 | Almost Certain | Expected to occur without intervention. Greater than 75% probability. |

### 2.2 Impact Scale

| Level | Label | Definition |
|-------|-------|-----------|
| 1 | Negligible | Minor inconvenience. No material effect on goals. |
| 2 | Minor | Some rework required. Goals achievable with minor delays. |
| 3 | Moderate | Significant rework or delay. One or more goals at risk. |
| 4 | Major | Fundamental threat to a project phase. Multiple goals at risk. |
| 5 | Severe | Existential threat to the project. Core viability questioned. |

### 2.3 Risk Rating

Risk Rating = Likelihood x Impact

| Rating | Classification | Required Action |
|--------|---------------|----------------|
| 1-4 | Low | Monitor. Review quarterly. |
| 5-9 | Medium | Active treatment plan required. Review monthly. |
| 10-15 | High | Immediate treatment plan. Review bi-weekly. Escalate to maintainers. |
| 16-25 | Critical | Requires immediate action. Blocks release until mitigated. |

---

## 3. Active Risk Register

### RISK-001: Adoption Risk

| Field | Value |
|-------|-------|
| **Description** | ProjectOS may fail to attract adopters because the value proposition is unclear, the learning curve is too steep, or existing tools are perceived as sufficient. |
| **Category** | Project |
| **Likelihood** | 4 (Likely) |
| **Impact** | 4 (Major) |
| **Rating** | 16 (Critical) |
| **Current Status** | Open |
| **Treatment Strategy** | Reduce. (1) Deliver the brownfield adapter early so adoption does not require greenfield projects. (2) Produce clear getting-started documentation with real examples. (3) Ensure `projectos init` delivers immediate visible value (gap reports, truth verification). (4) Target early adopters who already feel the pain of ungoverned AI operations. |
| **Residual Risk** | Medium. Even with treatment, adoption depends on external perception and market timing. |
| **Owner** | Core Maintainers |
| **Review Frequency** | Bi-weekly |

### RISK-002: Fragmentation Risk

| Field | Value |
|-------|-------|
| **Description** | Contributors and adopters fork the conceptual model, creating incompatible variations. The "singular universal core" fragments into multiple competing interpretations. |
| **Category** | Governance |
| **Likelihood** | 3 (Possible) |
| **Impact** | 5 (Severe) |
| **Rating** | 15 (High) |
| **Current Status** | Open |
| **Treatment Strategy** | Prevent. (1) The Singularity document is the authoritative source; all contributions must trace to it. (2) Pack submission requires conformance testing. (3) Schema enforcement prevents structural drift. (4) Regular governance reviews ensure alignment. |
| **Residual Risk** | Low-Medium. Strong governance can prevent fragmentation but may slow contribution velocity. |
| **Owner** | Core Maintainers |
| **Review Frequency** | Monthly |

### RISK-003: Scope Creep

| Field | Value |
|-------|-------|
| **Description** | ProjectOS attempts to solve too many problems simultaneously, resulting in broad but shallow capabilities that do not meet minimum quality standards for any use case. |
| **Category** | Project |
| **Likelihood** | 4 (Likely) |
| **Impact** | 3 (Moderate) |
| **Rating** | 12 (High) |
| **Current Status** | Open |
| **Treatment Strategy** | Reduce. (1) The roadmap defines explicit phases with exit criteria. (2) New features require traceability to the core framework. (3) The Known Gaps register distinguishes between "planned" and "in scope for this phase." (4) Ruthless prioritization: if it is not on the roadmap for this phase, it waits. |
| **Residual Risk** | Medium. Scope creep pressure increases as the contributor base grows. |
| **Owner** | Core Maintainers |
| **Review Frequency** | Monthly |

### RISK-004: Security Gaps in Early Versions

| Field | Value |
|-------|-------|
| **Description** | Early versions of ProjectOS may contain security vulnerabilities because security controls are not yet fully implemented or tested. Adopters may deploy these versions in sensitive environments. |
| **Category** | Technical |
| **Likelihood** | 4 (Likely) |
| **Impact** | 4 (Major) |
| **Rating** | 16 (Critical) |
| **Current Status** | Open |
| **Treatment Strategy** | Reduce and Accept. (1) Security policies are defined early (already done: `SECURITY_ARCHITECTURE.md`, `THREAT_MODEL.md`). (2) Early versions carry explicit warnings about security maturity. (3) Security-sensitive features (agent permissions, memory access, integration auth) receive priority review. (4) No security claims are made until verified. |
| **Residual Risk** | Medium. Residual risk is accepted with transparency -- adopters are informed of the security maturity level. |
| **Owner** | Core Maintainers + Security Reviewers |
| **Review Frequency** | Bi-weekly |

### RISK-005: Dependency on Community Contributions

| Field | Value |
|-------|-------|
| **Description** | Key roadmap items (extended packs, ecosystem integrations, advanced agent patterns) depend on community contributions that may not materialize at the needed quality or pace. |
| **Category** | Project |
| **Likelihood** | 3 (Possible) |
| **Impact** | 3 (Moderate) |
| **Rating** | 9 (Medium) |
| **Current Status** | Open |
| **Treatment Strategy** | Reduce. (1) Core capabilities (CLI, runtime, engine) are built by maintainers, not dependent on community. (2) Community contributions are additive (packs, integrations), not foundational. (3) Contribution guides and templates lower the barrier. (4) Maintain a backlog of community-appropriate tasks. |
| **Residual Risk** | Low-Medium. Core delivery is not blocked, but ecosystem richness may lag. |
| **Owner** | Core Maintainers |
| **Review Frequency** | Monthly |

### RISK-006: Governance Overhead

| Field | Value |
|-------|-------|
| **Description** | The governance framework (policies, reviews, truth verification, approval processes) becomes so heavy that it slows development to an impractical pace or discourages contributors. |
| **Category** | Governance |
| **Likelihood** | 3 (Possible) |
| **Impact** | 3 (Moderate) |
| **Rating** | 9 (Medium) |
| **Current Status** | Open |
| **Treatment Strategy** | Reduce. (1) Governance scales with risk: low-risk changes require light review. (2) Automate governance checks where possible (schema validation, truth verification). (3) Regularly review governance processes for unnecessary friction. (4) Measure governance cycle time and set upper bounds. |
| **Residual Risk** | Low. Governance overhead is manageable if actively monitored and pruned. |
| **Owner** | Core Maintainers |
| **Review Frequency** | Quarterly |

### RISK-007: Key Person Dependency

| Field | Value |
|-------|-------|
| **Description** | Critical knowledge or decision-making authority is concentrated in too few individuals. Loss of a key contributor could stall the project. |
| **Category** | Project |
| **Likelihood** | 3 (Possible) |
| **Impact** | 4 (Major) |
| **Rating** | 12 (High) |
| **Current Status** | Open |
| **Treatment Strategy** | Reduce. (1) All architectural decisions are documented (ADRs). (2) No single person is the sole authority on any subsystem. (3) Knowledge sharing sessions for core components. (4) Code review ensures at least two people understand every change. |
| **Residual Risk** | Medium. Fully eliminating key person dependency requires a mature contributor base. |
| **Owner** | Core Maintainers |
| **Review Frequency** | Monthly |

### RISK-008: Integration Complexity

| Field | Value |
|-------|-------|
| **Description** | Integrating with diverse external systems (CI/CD, cloud providers, monitoring tools, identity providers) introduces unpredictable complexity, versioning conflicts, and maintenance burden. |
| **Category** | Technical |
| **Likelihood** | 4 (Likely) |
| **Impact** | 2 (Minor) |
| **Rating** | 8 (Medium) |
| **Current Status** | Open |
| **Treatment Strategy** | Reduce. (1) Define clear integration contracts (see `INTEGRATIONS.md`). (2) Isolate integration logic behind stable interfaces. (3) Require health checks and failure handling for all integrations. (4) Limit the number of supported integrations per release cycle. |
| **Residual Risk** | Low. With proper isolation, integration issues do not propagate to core. |
| **Owner** | Core Maintainers |
| **Review Frequency** | Monthly |

---

## 4. Closed Risks

_No risks have been closed yet._

| ID | Risk | Closed Date | Resolution | Verified By |
|----|------|-------------|-----------|-------------|
| -- | -- | -- | -- | -- |

---

## 5. How to Update This Document

1. **Adding a risk:** Submit a PR with a new risk section using the standard template. Assign the next sequential ID.
2. **Updating assessment:** Likelihood, impact, or treatment changes require justification in the PR description.
3. **Closing a risk:** Move to the Closed Risks table with resolution evidence. A risk is closed when it is no longer applicable or has been fully mitigated.
4. **Escalating a risk:** If a risk rating increases to Critical (16+), notify maintainers immediately via the project's escalation channel.

---

## 6. Minimum Standards

- Every risk must have a unique ID, description, category, likelihood, impact, rating, treatment strategy, owner, and review frequency.
- Critical and High risks must be reviewed at the frequency specified.
- Treatment strategies must be actionable, not aspirational.
- Residual risk must be honestly assessed after treatment.
- This register must be reviewed in its entirety at every major release milestone.
- Risks identified during incident post-mortems must be added within 5 business days.
