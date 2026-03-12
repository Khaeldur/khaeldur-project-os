# Environment Model

> ProjectOS Singular Universal Core Framework -- Environment Model Document

## Purpose

This document defines the environment model for the ProjectOS ecosystem. It specifies all operational environments, their purpose, boundaries, data handling rules, access restrictions, and the rules governing cross-environment interaction. Every deployment, test execution, and agent operation occurs within a defined environment, and the constraints of that environment govern what actions are permitted.

---

## Required Sections

Every revision of this document must contain:

1. Environment Definitions
2. Environment Boundaries and Isolation
3. Cross-Environment Rules
4. Data Handling by Environment
5. Access Control by Environment
6. Agent Behavior by Environment
7. Environment Lifecycle

---

## How to Update This Document

1. Propose changes via pull request with the label `environment-model`.
2. New environments must include: environment ID, purpose, trust level, data classification, access restrictions, and network boundaries.
3. Changes to production environment rules require security-designated reviewer approval.
4. Cross-environment rule changes require review from at least two maintainers.

**Last Reviewed:** 2026-03-12
**Revision:** 1.0

---

## Minimum Standards

- Every environment must have a unique identifier and a defined purpose.
- Production and non-production environments must be network-isolated.
- Production data must not appear in non-production environments without explicit anonymization and approval.
- Each environment must have its own secret store.
- Agent behavior restrictions must be defined per environment.

---

## 1. Environment Definitions

| Env ID | Name | Purpose | Trust Level | Persistence | Owner |
|--------|------|---------|-------------|-------------|-------|
| ENV-01 | Local | Developer workstation. Code editing, unit testing, local development. | Minimal | Ephemeral | Individual developer |
| ENV-02 | Dev | Shared development environment. Integration testing, feature development. | Low | Semi-persistent | Engineering team |
| ENV-03 | Staging | Pre-production environment. Production-like configuration for validation. | Medium | Persistent | Release team |
| ENV-04 | Production | Live system serving real users and processing real data. | High | Persistent (critical) | Operations team |
| ENV-05 | Sandbox | Isolated experimentation environment. Throwaway workloads, proof-of-concept. | Minimal | Ephemeral | Requesting team |
| ENV-06 | Eval | Model and workflow evaluation environment. Benchmarking, metric validation. | Low | Semi-persistent | ML/AI team |
| ENV-07 | Red-Team | Adversarial testing environment. Security testing, penetration testing, chaos engineering. | Minimal | Ephemeral | Security team |

### Environment Descriptions

**ENV-01: Local**
Developer workstations and local development environments. Code is edited and unit-tested here. No shared state, no production connectivity, no real user data. Developers control their own local environment.

**ENV-02: Dev**
Shared development environment for integration testing. Uses synthetic or sample data. Relaxed security controls to enable rapid iteration. Not accessible from outside the development network. Feature branches are deployed here for integration verification.

**ENV-03: Staging**
Production-like environment used for final validation before production deployment. Mirrors production configuration, infrastructure, and deployment procedures. Uses anonymized data or synthetic data that matches production data patterns. Access is restricted to the release and operations teams.

**ENV-04: Production**
The live environment serving real users. All security controls are fully enforced. Changes go through the full approval and deployment pipeline. Real user data is processed and stored here. This environment has the highest availability and integrity requirements.

**ENV-05: Sandbox**
Isolated, disposable environments for experimentation. No production connectivity. No persistent data guarantees. Any team member can request a sandbox, and it is destroyed after a defined TTL (default: 7 days). Used for proof-of-concept work, exploratory development, and learning.

**ENV-06: Eval**
Dedicated environment for evaluating model performance, workflow behavior, and system metrics. Evaluation datasets may contain curated subsets of anonymized production data (with approval). Results from this environment inform deployment decisions but do not directly affect production.

**ENV-07: Red-Team**
Adversarial testing environment for security assessments. Completely isolated from all other environments. May contain intentionally vulnerable configurations for testing. Access restricted to the security team. Findings from this environment feed into THREAT_MODEL.md and VULNERABILITY_MANAGEMENT.md.

---

## 2. Environment Boundaries and Isolation

### Network Isolation

| From \ To | Local | Dev | Staging | Production | Sandbox | Eval | Red-Team |
|-----------|-------|-----|---------|------------|---------|------|----------|
| **Local** | -- | VPN only | Blocked | Blocked | Blocked | Blocked | Blocked |
| **Dev** | Blocked | -- | Gated | Blocked | Blocked | Gated | Blocked |
| **Staging** | Blocked | Blocked | -- | Blocked (read-only API exceptions) | Blocked | Blocked | Blocked |
| **Production** | Blocked | Blocked | Blocked | -- | Blocked | Blocked | Blocked |
| **Sandbox** | Blocked | Blocked | Blocked | Blocked | -- | Blocked | Blocked |
| **Eval** | Blocked | Blocked | Blocked | Blocked | Blocked | -- | Blocked |
| **Red-Team** | Blocked | Blocked | Blocked | Blocked | Blocked | Blocked | -- |

### Isolation Principles

1. **Default deny.** Environments cannot communicate with each other unless explicitly allowed.
2. **Production is isolated.** No non-production environment can initiate connections to production. Read-only API exceptions (staging to production) must be explicitly configured and audited.
3. **Red-team is fully isolated.** The red-team environment has no connectivity to any other environment.
4. **Sandbox is disposable.** Sandboxes are destroyed on TTL expiry with no data recovery.
5. **Separate identity.** Each environment has its own identity provider configuration or scoped credentials. A credential valid in dev is not valid in production.

---

## 3. Cross-Environment Rules

### Data Flow Rules

| Rule ID | Rule | Enforcement |
|---------|------|-------------|
| CE-01 | Production data must not flow to non-production environments without anonymization and approval | Data pipeline controls, access logging |
| CE-02 | Non-production credentials must not have production access | Separate identity stores, credential scoping |
| CE-03 | Deployment artifacts flow one direction: dev --> staging --> production | CI/CD pipeline enforcement |
| CE-04 | Eval results may inform production deployment decisions but do not directly deploy | Eval pipeline outputs reports, not deployments |
| CE-05 | Red-team findings are documented and remediated through the standard change process, not applied directly | Red-team report --> ticket --> remediation PR |
| CE-06 | Sandbox environments must not contain any data classified above "Internal" | Sandbox provisioning controls |

### Promotion Path

```
Local --> Dev --> Staging --> Production
```

- Artifacts are built once and promoted through environments.
- Each promotion gate includes: automated tests, security scans, and environment-specific validation.
- No environment may be skipped in the promotion path for production-bound changes.

---

## 4. Data Handling by Environment

| Environment | Allowed Data Classification | Data Source | Retention |
|-------------|---------------------------|-------------|-----------|
| Local | Public, synthetic only | Developer-generated | None (developer-managed) |
| Dev | Public, Internal, synthetic | Generated test data, sample datasets | Cleared on environment reset |
| Staging | Public, Internal, anonymized Confidential | Anonymized production data, synthetic data | Retained for staging lifecycle |
| Production | All classifications | Real user data, real operational data | Per data retention policy |
| Sandbox | Public, Internal only | Synthetic, sample data | Destroyed on sandbox TTL |
| Eval | Public, Internal, anonymized Confidential (with approval) | Curated evaluation datasets | Retained for evaluation lifecycle |
| Red-Team | Public, Internal, synthetic only | Synthetic attack scenarios | Destroyed on red-team conclusion |

### Data Anonymization Requirements

When production data is used in non-production environments (staging, eval), it must be anonymized:

1. **PII removal or replacement.** All personally identifiable information is removed or replaced with synthetic equivalents.
2. **Key rotation.** Any identifiers that could be used to re-identify individuals are replaced.
3. **Approval.** Anonymized data usage requires approval from the Data Owner (see DATA_CLASSIFICATION.md).
4. **Audit.** Data anonymization and transfer is logged.

---

## 5. Access Control by Environment

| Role | Local | Dev | Staging | Production | Sandbox | Eval | Red-Team |
|------|-------|-----|---------|------------|---------|------|----------|
| Viewer (U-01) | N/A | Read | Read | Read (limited) | No access | Read | No access |
| Contributor (U-02) | Full | Read/Write | Read | No access | Request | Read | No access |
| Operator (O-01) | N/A | Read/Write | Read/Write | Read, deploy (non-prod) | Manage | Read/Write | No access |
| Senior Operator (O-02) | N/A | Full | Full | Full (with approval) | Manage | Full | No access |
| Security Operator (O-03) | N/A | Full | Full | Full (with approval) | Manage | Full | Full |
| Platform Admin (O-04) | N/A | Full | Full | Full | Full | Full | Full |

---

## 6. Agent Behavior by Environment

Agent capabilities vary by environment. Agents operating in production face the strictest constraints.

| Capability | Local | Dev | Staging | Production | Sandbox | Eval | Red-Team |
|------------|-------|-----|---------|------------|---------|------|----------|
| Read data | Per-task | Per-task | Per-task | Per-task (gated) | Per-task | Per-task | No agent access |
| Write data | Per-task | Per-task | Per-task (gated) | Pre-approved only | Per-task | Per-task (gated) | No agent access |
| Execute tools | Unrestricted | Per-task | Per-task | Pre-approved workflow only | Per-task | Per-task | No agent access |
| External API calls | Unrestricted | Rate-limited | Rate-limited | Pre-approved only | Blocked | Rate-limited | No agent access |
| Send communications | Unrestricted | Blocked (unless test) | Blocked | Human-in-the-loop | Blocked | Blocked | No agent access |
| Modify configuration | N/A | Per-task | Blocked | Blocked | Per-task | Blocked | No agent access |

### Environment-Specific Agent Rules

1. **Production agents are pre-approved.** Agents in production execute only pre-approved workflows with defined permissions.
2. **Dev agents are exploratory.** Agents in dev have broader permissions for development and testing purposes.
3. **Sandbox agents are unrestricted within sandbox.** Agents in sandbox environments can operate freely but have no external connectivity.
4. **Red-team has no agent access.** Agents do not operate in the red-team environment to prevent accidental production interaction.
5. **Eval agents are metric-focused.** Agents in eval environments can read and process evaluation data but cannot deploy or modify production systems.

---

## 7. Environment Lifecycle

### Provisioning

| Environment | Provisioning Method | Provisioning Time | Approver |
|-------------|-------------------|-------------------|----------|
| Local | Developer self-service | Minutes | None |
| Dev | Automated (IaC) | Minutes to hours | Engineering team lead |
| Staging | Automated (IaC), mirrors production | Hours | Release team |
| Production | Automated (IaC), full approval pipeline | Hours (planned) | Operations + security approval |
| Sandbox | Self-service with TTL | Minutes | Any team member |
| Eval | Automated (IaC) | Hours | ML/AI team lead |
| Red-Team | Manual or semi-automated, isolated | Hours | Security team lead |

### Decommissioning

| Environment | Decommissioning Trigger | Data Handling | Approval |
|-------------|------------------------|---------------|----------|
| Local | Developer discretion | Developer responsibility | None |
| Dev | Reset schedule or manual trigger | Data cleared | Engineering team |
| Staging | Rebuild schedule or manual trigger | Data cleared, anonymized data destroyed | Release team |
| Production | Never decommissioned under normal operations | Full data retention policy applies | Exceptional -- requires leadership approval |
| Sandbox | TTL expiry (default: 7 days) | All data destroyed | Automatic |
| Eval | Evaluation cycle completion | Evaluation data archived or destroyed | ML/AI team |
| Red-Team | Assessment completion | All data and findings archived, environment destroyed | Security team |

---

## Cross-References

| Document | Relationship |
|----------|-------------|
| SECURITY_ARCHITECTURE.md | Environment separation model defined at architecture level |
| ACCESS_CONTROL.md | Roles and permissions by environment |
| DATA_CLASSIFICATION.md | Data classification governing environment data handling |
| SIMULATION_BOUNDARIES.md | Simulation vs. real action boundaries by environment |
| AGENT_PERMISSION_MATRIX.md | Agent permission scoping by environment |
| SAFE_ACTIONS_MATRIX.md | Action safety classification by environment |
| SECRETS_POLICY.md | Separate secret stores per environment |

---

*This document defines where things run within ProjectOS. Every deployment, test, and agent action occurs within an environment governed by the rules defined here.*
