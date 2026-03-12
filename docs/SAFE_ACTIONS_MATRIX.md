# Safe Actions Matrix

> ProjectOS Singular Universal Core Framework -- Safe Actions Matrix Document

## Purpose

This document defines the classification of all actions within the ProjectOS ecosystem into safe, gated, and prohibited categories. This matrix governs what agents, workflows, and automated systems can do autonomously, what requires approval, and what is never permitted. Human operators are also subject to this matrix for dangerous operations.

The matrix is the operational enforcement layer for the principles defined in SECURITY_ARCHITECTURE.md and the permission models in ACCESS_CONTROL.md.

---

## Required Sections

Every revision of this document must contain:

1. Action Classification Framework
2. Safe Actions (Autonomous Execution Permitted)
3. Gated Actions (Approval Required Before Execution)
4. Prohibited Actions (Never Permitted)
5. Classification by Actor Type
6. Environment-Specific Overrides
7. Classification Change Process

---

## How to Update This Document

1. Propose changes via pull request with the label `safe-actions-matrix`.
2. Moving an action from prohibited to gated, or from gated to safe, requires security-designated reviewer approval.
3. Moving an action from safe to gated or prohibited can be done by any maintainer (tightening is always permitted).
4. New action types must be classified before deployment.
5. After merge, update all workflow engines and agent runtimes that enforce the matrix.

**Last Reviewed:** 2026-03-12
**Revision:** 1.0

---

## Minimum Standards

- Every action type in the system must be classified before it is available for execution.
- Unclassified actions default to "prohibited" until classified.
- The matrix must cover actions for all actor types: agents, workflows, operators, and automated systems.
- Environment-specific overrides must not weaken production classifications.
- Matrix changes must be auditable.

---

## 1. Action Classification Framework

### Classification Levels

| Level | Name | Meaning | Execution |
|-------|------|---------|-----------|
| **S** | Safe | Action can be executed autonomously without approval. Low risk of harm, reversible, bounded scope. | Immediate execution |
| **G** | Gated | Action requires explicit approval before execution. Medium risk, potentially irreversible, or broad scope. | Held until approved |
| **P** | Prohibited | Action is never permitted for the specified actor type. High risk, irreversible, or out of scope. | Rejected with explanation |

### Classification Criteria

| Criterion | Safe (S) | Gated (G) | Prohibited (P) |
|-----------|----------|-----------|-----------------|
| Reversibility | Easily reversible | Difficult or costly to reverse | Irreversible or catastrophic |
| Blast radius | Limited to requester's scope | Affects shared resources or other users | Affects entire system or external parties |
| Data sensitivity | Public or internal data | Confidential data | Restricted data without explicit authorization |
| External impact | No external side effects | External side effects (emails, API calls) | Uncontrolled external side effects |
| Resource consumption | Bounded and predictable | Potentially unbounded | Known to cause resource exhaustion |
| Compliance impact | No compliance implications | May have compliance implications | Known compliance violation |

---

## 2. Safe Actions (S) -- Autonomous Execution Permitted

These actions can be executed without prior approval. They are bounded, reversible, and carry low risk.

### Data Operations

| Action | Actor Types | Environment | Conditions |
|--------|------------|-------------|------------|
| Read own data | All | All | Within actor's data scope |
| Read public data | All | All | Data classified as Public |
| Read internal data | Authenticated actors | All | Data classified as Internal |
| Query non-sensitive aggregations | Agents, operators | All | No PII in output |
| Create draft/temporary resources | Agents, contributors | Dev, staging, sandbox | Resources marked as draft |

### System Operations

| Action | Actor Types | Environment | Conditions |
|--------|------------|-------------|------------|
| View logs (own actions) | All | All | Scoped to own actions |
| View system metrics (non-sensitive) | Operators, agents | All | Metrics dashboards only |
| Run health checks | Operators, agents | All | Read-only checks |
| List resources | All authenticated | All | Within permission scope |
| View documentation | All | All | None |

### Agent-Specific Safe Actions

| Action | Agent Roles | Environment | Conditions |
|--------|------------|-------------|------------|
| Read task-scoped data | All agent roles | All | Within per-task grant |
| Generate text/analysis output | All agent roles | All | Output does not contain secrets or restricted data |
| Log own actions | All agent roles | All | Standard audit logging |
| Request clarification from user | All agent roles | All | Non-blocking request |
| Execute pre-approved read-only tools | AG-03+ | All | Tool in approved list, read-only |

---

## 3. Gated Actions (G) -- Approval Required Before Execution

These actions require explicit approval before execution. They have potential for harm if executed incorrectly.

### Data Operations

| Action | Actor Types | Gate Type | Approval Required |
|--------|------------|-----------|-------------------|
| Write to shared resources | Agents, contributors | Write gate | Resource owner or operator |
| Modify confidential data | Agents, operators | Data gate | Data owner |
| Delete any persistent data | All | Destructive gate | Two-operator approval (production), one-operator (non-production) |
| Export data outside environment | All | Export gate | Data owner + security operator |
| Bulk data modification | All | Bulk gate | Two-operator approval with scope confirmation |

### System Operations

| Action | Actor Types | Gate Type | Approval Required |
|--------|------------|-----------|-------------------|
| Deploy to staging | Operators, CI/CD | Deployment gate | One operator (O-01+) |
| Deploy to production | Senior operators, CI/CD | Production gate | One senior operator (O-02+) |
| Modify non-production configuration | Operators | Config gate | One operator peer review |
| Modify production configuration | Senior operators | Production config gate | Two-operator approval |
| Create or modify scheduled jobs | Operators | Automation gate | One operator + review |
| Rotate secrets | Operators, automated systems | Secret gate | Security operator or automated with verification |

### Agent-Specific Gated Actions

| Action | Agent Roles | Gate Type | Approval Required |
|--------|------------|-----------|-------------------|
| Write to persistent storage | AG-02+ | Agent write gate | Human-in-the-loop or pre-approved workflow |
| Execute tools with side effects | AG-03+ | Tool gate | Pre-approved workflow or per-action approval |
| Call external APIs | AG-03+ | External gate | Pre-approved API list or per-call approval |
| Delegate to sub-agents | AG-04+ | Delegation gate | Pre-approved delegation pattern |
| Send external communications | AG-03+ | Communication gate | Human-in-the-loop per-message |
| Access data above Internal classification | AG-01+ | Classification gate | Pre-approved workflow with data owner approval |
| Execute multi-step workflows affecting shared state | AG-04+ | Workflow gate | Pre-approved workflow definition |

### Communication Operations

| Action | Actor Types | Gate Type | Approval Required |
|--------|------------|-----------|-------------------|
| Send email | Operators, agents | Send gate | Human-in-the-loop or pre-approved template |
| Post to external service (Slack, API, etc.) | Operators, agents | External gate | Human-in-the-loop or pre-approved template |
| Publish public content | Contributors, operators | Publication gate | Reviewer approval |
| Send notifications to users | Operators, automated systems | Notification gate | Rate limit check + template approval |

---

## 4. Prohibited Actions (P) -- Never Permitted

These actions are never permitted for the specified actor types. They are either out of scope, irreversible with catastrophic potential, or violate fundamental security principles.

### Universal Prohibitions (All Actor Types)

| Action | Reason |
|--------|--------|
| Access or modify other users' credentials | Fundamental security boundary violation |
| Disable audit logging | Destroys accountability and evidence |
| Modify own permission scope | Privilege escalation vector |
| Access restricted data without classification-appropriate authorization | Data classification violation |
| Execute actions in production without authentication | Identity requirement |
| Bypass action gates programmatically | Gate integrity violation |

### Agent-Specific Prohibitions

| Action | Reason |
|--------|--------|
| Modify own permission grants | Agent cannot self-escalate |
| Create or modify agent roles | Role management is orchestrator-only |
| Access secret store directly | Agents receive injected secrets, never direct access |
| Initiate cross-environment actions without gate | Environment isolation violation |
| Execute code outside sandbox in production | Execution boundary violation |
| Persist data beyond task scope without approval | Task scope boundary violation |
| Override simulation labels | Simulation boundary violation |
| Suppress or modify audit log entries | Audit integrity violation |

### Operator-Specific Prohibitions

| Action | Reason |
|--------|--------|
| Self-approve dangerous actions | Separation of duties requirement |
| Delete audit logs | Evidence preservation requirement |
| Modify identity provider root configuration alone | Requires multi-party approval |
| Grant permanent elevated access without review | Least privilege direction |

---

## 5. Classification by Actor Type

### Summary Matrix

| Action Category | Human User | Operator | Agent | Automated System |
|----------------|-----------|----------|-------|-----------------|
| Read own/public data | S | S | S | S |
| Read internal data | S | S | S (per-task) | S (per-job) |
| Read confidential data | G | S (scoped) | G | G |
| Read restricted data | P (unless authorized) | G | G (pre-approved) | P |
| Write own resources | S | S | G | G |
| Write shared resources | G | S (non-prod) / G (prod) | G | G |
| Delete data | G | G | P (unless pre-approved) | G |
| Deploy (non-prod) | P | S | P | S (CI/CD) |
| Deploy (prod) | P | G | P | G (CI/CD) |
| Send external communication | G | G | G | G |
| Modify security controls | P | G (O-03) | P | P |
| Emergency actions | P | S (self-activate, post-review) | P | P |

---

## 6. Environment-Specific Overrides

The base classification can be modified by environment, but only in the direction of tightening (never loosening in production).

### Override Rules

| Environment | Override Direction | Examples |
|-------------|-------------------|---------|
| Production | Tighten only | Actions that are Safe in dev may be Gated in production |
| Staging | Minor tightening from dev | Write actions gated, but less strict than production |
| Dev | Relaxed from production defaults | More actions classified as Safe to enable development velocity |
| Sandbox | Most relaxed | Most non-prohibited actions are Safe within sandbox scope |
| Eval | Similar to staging | Data access may be relaxed for evaluation datasets |
| Red-Team | Special rules | Actions that test security controls may be temporarily reclassified |

### Production-Specific Tightening

| Action | Base Classification | Production Classification |
|--------|--------------------|-----------------------|
| Write to persistent storage (agent) | Gated | Gated (pre-approved workflow only) |
| Execute tools with side effects (agent) | Gated | Gated (pre-approved workflow only) |
| Modify configuration | Safe (dev) | Gated (two-operator) |
| Deploy | Safe (dev) | Gated (senior operator) |
| Bulk operations | Gated | Gated (two-operator with scope confirmation) |

---

## 7. Classification Change Process

### Requesting a Classification Change

1. Submit a pull request with the label `safe-actions-matrix`.
2. Include: action name, current classification, proposed classification, justification, risk assessment.
3. For loosening (P to G, or G to S): security-designated reviewer must approve.
4. For tightening (S to G, or G to P): any maintainer can approve.
5. After merge, all enforcing systems must be updated within 48 hours.

### Emergency Classification Change

In response to a security incident, the Incident Commander can temporarily tighten any classification without the standard review process. The change must be:
1. Documented in the incident record.
2. Formally reviewed within 5 business days.
3. Either made permanent through the standard process or reverted.

---

## Cross-References

| Document | Relationship |
|----------|-------------|
| SECURITY_ARCHITECTURE.md | Control boundaries that the matrix enforces |
| ACCESS_CONTROL.md | Roles that intersect with actor types in the matrix |
| AGENT_PERMISSION_MATRIX.md | Detailed agent permissions aligned with agent classifications here |
| SIMULATION_BOUNDARIES.md | Simulation labels intersecting with action classifications |
| ENVIRONMENT_MODEL.md | Environment definitions that scope overrides |
| THREAT_MODEL.md | Threats mitigated by action classification |
| MISUSE_MODEL.md | Misuse scenarios prevented by prohibitions |

---

*This document classifies every action in ProjectOS as safe, gated, or prohibited. Unclassified actions default to prohibited. The matrix is the operational enforcement layer for system safety.*
