# ProjectOS Control Policy

**Document Purpose:** Define the control model for ProjectOS: permissions, approvals, kill switches, audit trails, rollback capabilities, and escalation paths.

**Owner:** ProjectOS Core Maintainers
**Last Updated:** 2026-03-12
**Status:** Active

---

## 1. Purpose

Control is the ability to govern who can do what, under what conditions, with what oversight, and with what recourse when things go wrong. Without control, autonomous agents and automated workflows become unaccountable actors.

This policy defines the control surfaces for ProjectOS. It is the authority for permission decisions, approval requirements, and the mechanisms for stopping, reversing, or escalating actions.

---

## 2. Permission Model

### 2.1 Permission Principles

1. **Least privilege.** Every component receives only the permissions necessary for its defined purpose. No default access.
2. **Explicit grant.** Permissions are explicitly granted, never implied. The absence of a deny is not a grant.
3. **Scoped.** Permissions are scoped to specific resources, actions, and time windows.
4. **Auditable.** Every permission grant, exercise, and denial is logged.
5. **Revocable.** Every permission can be revoked without system-wide impact.

### 2.2 Permission Structure

| Field | Description |
|-------|-------------|
| `principal` | Who holds the permission (agent ID, role, operator ID). |
| `action` | What action is permitted (read, write, execute, delete, approve, escalate). |
| `resource` | What resource the action applies to (memory namespace, artifact type, integration, configuration scope). |
| `conditions` | Additional conditions that must be true for the permission to be exercised (time window, source IP, trigger type). |
| `granted_by` | Who granted this permission. |
| `granted_at` | When the permission was granted. |
| `expires_at` | When the permission expires. Permanent permissions are permitted but require justification. |

### 2.3 Permission Matrix (Starter)

| Principal | Memory Read | Memory Write | Artifact Create | Artifact Delete | Integration Execute | Config Modify | Workflow Trigger |
|-----------|-----------|-------------|----------------|----------------|-------------------|--------------|-----------------|
| Planner Agent | Own namespace | Own namespace | Yes | No | No | No | Yes (approved workflows) |
| Evaluator Agent | All namespaces (read) | Own namespace | Yes (evaluations only) | No | No | No | No |
| Compliance Agent | All namespaces (read) | Own namespace | Yes (reports only) | No | Read-only integrations | No | No |
| Reliability Agent | System namespace | Own namespace | Yes (health reports) | No | Health-check integrations | No | Pre-approved recovery workflows |
| Memory Curator Agent | All namespaces | All namespaces (governed) | Yes (curator reports) | Yes (per decay policy) | No | No | No |
| Operator (Human) | All namespaces | All namespaces | Yes | Yes (with confirmation) | Yes | Yes (with review) | Yes |
| System (Automated) | System namespace | System namespace | Yes (system artifacts) | Yes (per retention policy) | Yes (system integrations) | Scheduled only | Scheduled only |

This matrix is a starter. It must be refined as the agent and integration landscape matures. See `AGENT_PERMISSION_MATRIX.md` for the detailed agent-level matrix.

---

## 3. Approval Requirements

### 3.1 Approval Levels

| Level | When Required | Approver | Mechanism |
|-------|--------------|----------|-----------|
| **None** | Low-risk, automated operations within pre-approved boundaries. | System (automated). | Permission check only. |
| **Peer** | Changes to non-critical configurations, new artifact types, skill updates. | Another maintainer or designated reviewer. | PR review. |
| **Maintainer** | Changes to policies, schemas, agent definitions, workflow definitions. | Core maintainer. | PR review + explicit approval. |
| **Governance** | Changes to control policy, security architecture, permission model, retention policy. | Two core maintainers + security reviewer. | RFC process + formal approval. |
| **Emergency** | Actions taken during active incidents that bypass normal approval. | On-call lead. | Documented within 24 hours. Retroactive review required. |

### 3.2 Approval Rules

1. **Self-approval is never permitted.** No one approves their own changes.
2. **Approval scope must match change scope.** A peer approval is not sufficient for a governance-level change.
3. **Emergency approvals are time-limited.** Emergency permissions expire after the incident is resolved. Permanent changes require normal approval process.
4. **Approval is recorded.** Every approval includes: who approved, when, what was approved, and at what level.

---

## 4. Kill Switches

### 4.1 What Kill Switches Are

A kill switch is a mechanism to immediately stop a running component without waiting for graceful shutdown. Kill switches exist because autonomous systems can behave unexpectedly, and the ability to stop them immediately is a safety requirement.

### 4.2 Kill Switch Inventory

| Kill Switch | Scope | Trigger | Effect | Recovery |
|-------------|-------|---------|--------|----------|
| **Agent Suspend** | Single agent. | Manual (operator), automatic (boundary violation detected, evaluation score collapse). | Agent execution stops immediately. State is preserved. | Manual resume after investigation. |
| **Workflow Abort** | Single workflow. | Manual (operator), automatic (timeout, contract violation). | Workflow execution stops. Cleanup runs. State is preserved. | Manual re-trigger after fix. |
| **Integration Disconnect** | Single integration. | Manual (operator), automatic (security incident, repeated auth failure). | All calls to external system stop. Circuit breaker opens. | Manual reconnect after resolution. |
| **System Halt** | Entire ProjectOS instance. | Manual (operator with governance-level permission). | All agents, workflows, and integrations stop. System enters safe mode. | Governance-level approval to resume. |
| **Memory Lock** | Memory store. | Manual (operator), automatic (integrity violation detected). | All memory writes blocked. Reads continue. | Investigation and unlock by memory curator or operator. |

### 4.3 Kill Switch Rules

1. **Kill switches must work.** Kill switches are tested regularly. A kill switch that does not work is a critical gap.
2. **Kill switches are logged.** Every activation is recorded: who, when, why, what was affected.
3. **Kill switches are not punitive.** They are safety mechanisms. Activating a kill switch is expected behavior, not an incident.
4. **Recovery from kill switches is governed.** You cannot simply restart a stopped agent without understanding why it was stopped.

---

## 5. Audit Trails

### 5.1 What Is Audited

| Action Category | Audit Requirement | Retention |
|----------------|-------------------|-----------|
| Permission grants and revocations. | Full audit: who, what, when, by whom. | Long-term (3 years). |
| Approval decisions. | Full audit: request, decision, approver, rationale. | Long-term (3 years). |
| Kill switch activations. | Full audit: trigger, scope, effect, recovery. | Long-term (3 years). |
| Configuration changes. | Full audit: before/after, who, when, approval reference. | Standard (1 year). |
| Agent boundary events (approaching or violating boundaries). | Full audit: agent, boundary, action, outcome. | Standard (1 year). |
| Memory writes and deletions. | Full audit: content reference, source, evidence, decision. | Per memory retention class. |
| Authentication events. | Full audit: principal, method, success/failure, source. | Standard (1 year). |

### 5.2 Audit Trail Rules

1. **Audit trails are append-only.** Audit entries cannot be modified or deleted.
2. **Audit trails are tamper-evident.** Changes to audit entries are detectable.
3. **Audit trails are accessible for review.** Authorized reviewers can query audit trails by time, principal, action, or resource.
4. **Audit trails are retained per policy.** See retention periods in the table above.
5. **Audit trail gaps are incidents.** If a period is missing from the audit trail, it is treated as a potential security incident.

---

## 6. Rollback

### 6.1 Rollback Capabilities

| Component | Rollback Scope | Mechanism | Limitations |
|-----------|---------------|-----------|-------------|
| Configuration | Full rollback to any previous version. | Git-based version control. | External side effects (e.g., integration re-configuration) may need manual intervention. |
| Schema | Rollback to previous version with migration. | Schema registry versioning + migration tooling. | Backward-incompatible changes may require data migration. |
| Agent definition | Full rollback to any previous version. | Git-based version control. | Running agent instances must be restarted. |
| Workflow definition | Full rollback to any previous version. | Git-based version control. | In-progress workflows complete under old definition or are aborted. |
| Memory writes | Rollback by superseding with corrected memory. | Memory supersede mechanism. | Original memory is retained in audit trail. |
| Artifact production | No rollback. New artifact produced instead. | Re-trigger production workflow. | Original artifact retained per retention policy. |

### 6.2 Rollback Rules

1. **Rollback is always available for definitions.** Configuration, schema, agent, and workflow definitions can always be rolled back.
2. **Rollback does not erase history.** Rolled-back changes remain in version history and audit trail.
3. **Rollback of data requires justification.** Rolling back data changes (memory, artifacts) requires documented justification and approval.
4. **Rollback is tested.** Rollback procedures are tested as part of the release process.

---

## 7. Escalation Paths

| From | To | Trigger | Channel | Response Time |
|------|----|---------|---------|---------------|
| Agent | On-call operator | Boundary violation, unhandled failure, evaluation collapse. | Automated alert. | Per severity (see RUNBOOK.md). |
| Operator | Core maintainer | Cannot resolve incident. Requires architectural knowledge. | Direct page. | Within 1 hour for SEV-1/2. |
| Core maintainer | Security lead | Security incident. Potential data breach. | Secure channel. | Immediate for SEV-1. |
| Any | Governance board | Policy violation. Control override request. Kill switch at system level. | Formal request. | Within 1 business day. |

---

## 8. How to Update This Document

1. **Modifying permissions:** Requires governance-level review. Permission changes are high-impact.
2. **Adding kill switches:** Requires maintainer review. Must include testing plan.
3. **Changing approval levels:** Requires governance review. Must justify the change.
4. **Updating escalation paths:** Requires maintainer review. Must be tested (tabletop exercise).

---

## 9. Minimum Standards

- Every agent, skill, and workflow must operate within explicitly defined permissions.
- No self-approval for any change.
- Kill switches must exist and be tested for all autonomous components.
- Audit trails are mandatory, append-only, and tamper-evident.
- Rollback must be available for all definition-level changes.
- Escalation paths must be defined, tested, and accessible during incidents.
- Emergency permissions expire and require retroactive review.
- The permission matrix must be reviewed at every release milestone.
