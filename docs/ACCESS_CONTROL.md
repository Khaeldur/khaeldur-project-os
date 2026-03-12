# Access Control

> ProjectOS Singular Universal Core Framework -- Access Control Document

## Purpose

This document defines the access control model for the ProjectOS ecosystem. It specifies user roles, operator roles, agent roles, write boundaries, dangerous action approval requirements, and emergency lockout procedures. All access control decisions must be traceable to the authorization model defined in SECURITY_ARCHITECTURE.md.

Access control in ProjectOS must account for three distinct actor types: humans (users and operators), automated systems (CI/CD, scheduled jobs), and autonomous agents. Each has different trust characteristics and requires different permission models.

---

## Required Sections

Every revision of this document must contain:

1. Role Taxonomy
2. User Roles
3. Operator Roles
4. Agent Roles
5. Write Boundaries
6. Dangerous Action Approvals
7. Emergency Lockout Procedures
8. Role Lifecycle Management
9. Access Review Cadence

---

## How to Update This Document

1. Propose changes via pull request with the label `access-control`.
2. New roles must include: role ID, description, permission set, trust level, and assignment criteria.
3. Changes to dangerous action classifications require security-designated reviewer approval.
4. Emergency lockout procedure changes require review from at least two maintainers.
5. After merge, notify all system components that enforce role-based access.

**Last Reviewed:** 2026-03-12
**Revision:** 1.0

---

## Minimum Standards

- Every identity in the system must be assigned exactly one primary role.
- No role may combine "approve" and "execute" permissions for dangerous actions (separation of duties).
- Agent roles must be scoped per-task, not standing.
- Emergency lockout must be executable by a single authorized operator without external dependencies.
- All role assignments and changes must be logged in the audit trail.
- Access reviews must occur at least quarterly.

---

## 1. Role Taxonomy

Roles are organized into three tiers:

| Tier | Actor Type | Trust Basis | Permission Model |
|------|-----------|-------------|------------------|
| User Roles | Human end-users | Authenticated identity, assigned permissions | RBAC with ABAC refinement |
| Operator Roles | Human operators and administrators | Authenticated identity, elevated trust, audit accountability | RBAC with time-bounded escalation |
| Agent Roles | Autonomous agents and automated systems | Orchestrator-issued credential, per-task scope | Task-scoped grants with approval gates |

---

## 2. User Roles

| Role ID | Role Name | Description | Permissions | Trust Level |
|---------|-----------|-------------|-------------|-------------|
| U-01 | Viewer | Read-only access to non-sensitive resources | Read public and internal data, view dashboards, read documentation | Low |
| U-02 | Contributor | Can create and modify own resources | U-01 permissions + create/edit own resources, submit for review | Medium |
| U-03 | Reviewer | Can approve changes submitted by contributors | U-02 permissions + approve/reject submissions, comment on changes | Medium |
| U-04 | Project Lead | Can manage project-level settings and team membership | U-03 permissions + manage project config, assign roles within project | Elevated |
| U-05 | Security Reviewer | Can review and approve security-relevant changes | U-03 permissions + approve security policy changes, review access requests | Elevated |

### User Role Constraints

- Users cannot assign roles to themselves.
- Role assignment requires approval from a role at least one tier above the target role.
- Users cannot access resources in environments above their clearance (see ENVIRONMENT_MODEL.md).
- Users cannot directly execute actions classified as "dangerous" -- they must request operator execution.

---

## 3. Operator Roles

| Role ID | Role Name | Description | Permissions | Trust Level |
|---------|-----------|-------------|-------------|-------------|
| O-01 | Operator | Can manage deployments, run operational tasks, and access operational tools | Deploy to non-production, view production metrics, execute standard runbooks | Elevated |
| O-02 | Senior Operator | Can deploy to production and manage production configuration | O-01 permissions + deploy to production, modify production config (with approval) | High |
| O-03 | Security Operator | Can manage security controls, access audit logs, and respond to incidents | O-01 permissions + manage security policies, access TZ-5, execute incident response | High |
| O-04 | Platform Admin | Full administrative access with audit accountability | All operator permissions + manage identity provider, modify access policies | Critical |
| O-05 | Emergency Responder | Time-bounded elevated access for incident response | All permissions required for containment and recovery, expires after incident | Critical (time-bounded) |

### Operator Role Constraints

- O-04 (Platform Admin) actions are logged with enhanced detail and require periodic review.
- O-05 (Emergency Responder) role is automatically revoked after incident closure or after a maximum time window (default: 4 hours).
- No single operator can both approve and execute a production change (separation of duties).
- Operator sessions in production must use MFA and are time-limited.
- Operator role assignments require approval from at least two existing operators of equal or higher tier.

---

## 4. Agent Roles

Agent roles differ fundamentally from human roles. They are task-scoped, time-bounded, and granted by the orchestration layer, not by standing assignment.

| Role ID | Role Name | Description | Permissions | Grant Duration |
|---------|-----------|-------------|-------------|----------------|
| AG-01 | Read Agent | Can read data within specified scope | Read access to specified resources, no write | Per-task |
| AG-02 | Write Agent | Can read and write within specified scope | AG-01 + write access to specified resources | Per-task |
| AG-03 | Execute Agent | Can invoke tools and external services within specified scope | AG-02 + tool invocation, external API calls | Per-task |
| AG-04 | Workflow Agent | Can orchestrate multi-step workflows involving other agents | AG-03 + sub-agent delegation, workflow state management | Per-workflow |
| AG-05 | Privileged Agent | Can perform actions that normally require operator approval (with pre-approved workflow) | AG-04 + pre-approved dangerous actions | Per-task, requires pre-approval record |

### Agent Role Constraints

- Agent roles are **never standing**. They are issued per-task and expire on task completion.
- Agents cannot grant permissions to other agents. Only the orchestration layer can issue agent role grants.
- Agent write operations to production data require explicit gating (see SAFE_ACTIONS_MATRIX.md).
- Agent tool calls to external services are logged and subject to rate limits.
- AG-05 (Privileged Agent) role requires a pre-approved workflow definition signed by a Security Operator (O-03).
- Agents cannot modify their own permission scope.
- See AGENT_PERMISSION_MATRIX.md for the detailed per-resource permission matrix.

---

## 5. Write Boundaries

Write boundaries define what each role can modify and under what conditions.

### Write Boundary Matrix

| Resource Type | Viewer (U-01) | Contributor (U-02) | Operator (O-01) | Senior Operator (O-02) | Agent (AG-02+) |
|--------------|---------------|--------------------|-----------------|-----------------------|----------------|
| Own User Settings | Read | Read/Write | Read/Write | Read/Write | No Access |
| Project Resources | Read | Read/Write (own) | Read/Write | Read/Write | Per-task scope |
| Non-Prod Config | No Access | No Access | Read/Write | Read/Write | Per-task scope (gated) |
| Production Config | No Access | No Access | Read only | Read/Write (approved) | Per-task scope (pre-approved only) |
| Security Policies | Read | Read | Read | Read/Propose | No Access |
| Audit Logs | No Access | No Access | Read | Read | No Access |
| Identity / Roles | No Access | No Access | No Access | Propose changes | No Access |
| Secret Store | No Access | No Access | Read (scoped) | Read/Write (scoped) | Injected (read-only) |

### Write Boundary Rules

1. **No implicit writes.** Every write operation must be explicitly authorized by the actor's role and the resource's access policy.
2. **Production writes are gated.** All production writes require either operator approval or pre-approved workflow authorization.
3. **Agent writes are scoped.** Agents can only write to resources explicitly listed in their task grant.
4. **Cascading writes are tracked.** If a write to one resource triggers writes to other resources, the entire cascade is logged as a unit.
5. **Write conflicts are rejected.** Concurrent conflicting writes are rejected, not silently merged.

---

## 6. Dangerous Action Approvals

Dangerous actions are operations that, if performed incorrectly, could cause data loss, service disruption, security compromise, or irreversible state changes.

### Dangerous Action Classification

| Action Category | Examples | Required Approval | Approval Expiry |
|----------------|----------|-------------------|-----------------|
| **Destructive Data Operations** | Delete production data, truncate tables, purge queues | Two-operator approval (O-02+) | Single use |
| **Production Deployment** | Deploy to production, modify production config | One senior operator approval (O-02+) | Per-deployment |
| **Security Control Modification** | Modify firewall rules, change auth policies, rotate root keys | Security operator approval (O-03) | Single use |
| **Access Control Changes** | Create/modify roles, change permission policies | Platform admin approval (O-04) | Single use |
| **Emergency Access Activation** | Activate emergency responder role, bypass approval gates | Self-activation with mandatory post-review | Time-bounded (default: 4 hours) |
| **External Communication** | Agent sends emails, posts to external services | Human-in-the-loop approval per-message or pre-approved template | Per-action or per-template |
| **Bulk Operations** | Bulk data modifications, mass notifications, bulk user changes | Two-operator approval with scope confirmation | Single use |

### Approval Workflow

```
Requester --> Approval Request (with justification) --> Approver Review --> Approve/Deny --> Execute (if approved) --> Audit Log
```

### Approval Rules

1. **No self-approval.** The requester cannot approve their own request.
2. **Approval has an expiry.** Unused approvals expire after the specified window (default: 1 hour for single-use, per-task for agents).
3. **Approvals are logged.** Every approval request, decision, and execution is recorded in the audit trail.
4. **Denied requests are logged.** Denial reasons are recorded and the requester is notified.
5. **Emergency bypass is audited.** Emergency access activation bypasses approval but triggers mandatory post-incident review within 24 hours.

---

## 7. Emergency Lockout Procedures

Emergency lockout is the process of rapidly restricting or revoking access in response to a security incident.

### Lockout Levels

| Level | Name | Trigger | Actions | Authorized By |
|-------|------|---------|---------|---------------|
| L-1 | Account Lockout | Compromised user account, credential leak | Disable specific user account, revoke all sessions, rotate credentials | Any operator (O-01+) |
| L-2 | Agent Suspension | Rogue agent behavior, unsafe autonomy detected | Suspend specific agent, revoke all agent grants, halt associated workflows | Any operator (O-01+) |
| L-3 | Service Isolation | Compromised service, active exploitation | Isolate service from network, revoke service credentials, redirect traffic | Senior operator (O-02+) |
| L-4 | Environment Lockdown | Widespread compromise, active incident | Lock all write access in affected environment, enable read-only mode, activate incident response | Security operator (O-03+) |
| L-5 | Full Lockdown | Catastrophic compromise, active data exfiltration | Revoke all non-emergency credentials, isolate all environments, activate all incident response | Platform admin (O-04) or emergency responder (O-05) |

### Lockout Execution Requirements

1. **Single-operator executable.** Every lockout level must be executable by a single authorized operator without requiring external approvals or dependencies.
2. **No external dependency.** Lockout procedures must not depend on external services (email, third-party auth) that might be compromised.
3. **Documented runbook.** Each lockout level has a step-by-step runbook stored in the operational documentation.
4. **Tested regularly.** Lockout procedures are tested at least quarterly through tabletop exercises or controlled drills.
5. **Reversible with review.** Lockout can be reversed, but reversal requires a post-lockout review confirming the threat is resolved.

### Lockout Communication

| Action | Channel | Timing |
|--------|---------|--------|
| Lockout activated | Internal incident channel, operator alerts | Immediate |
| Affected users notified | Direct notification (if safe) | Within 30 minutes |
| Status update | Incident channel | Every 30 minutes during active incident |
| Lockout lifted | All channels | Upon resolution |

---

## 8. Role Lifecycle Management

### Role Assignment

1. Role request is submitted with justification.
2. Request is approved by an authorized approver (one tier above target role).
3. Role is assigned with an effective date and review date.
4. Assignment is logged in the audit trail.

### Role Modification

1. Modification request is submitted with justification and change description.
2. Security impact assessment is performed for elevated role changes.
3. Modification is approved by an authorized approver.
4. Change is implemented and logged.

### Role Revocation

1. Revocation is triggered by: departure, role change, access review finding, or security incident.
2. Revocation is executed immediately for security incidents, within 24 hours for other triggers.
3. All active sessions for the revoked role are terminated.
4. Revocation is logged in the audit trail.

---

## 9. Access Review Cadence

| Review Type | Frequency | Scope | Reviewer |
|-------------|-----------|-------|----------|
| User role review | Quarterly | All user role assignments | Project leads (U-04) |
| Operator role review | Monthly | All operator role assignments | Platform admin (O-04) |
| Agent permission review | Per-workflow change | All agent role grants and workflow definitions | Security operator (O-03) |
| Emergency access review | After every use | Every emergency responder activation | Security operator (O-03) + one additional operator |
| Standing permission audit | Quarterly | All standing permissions across all roles | Security operator (O-03) |
| Dormant account review | Monthly | Accounts with no activity in 30+ days | Any operator (O-01+) |

---

## Cross-References

| Document | Relationship |
|----------|-------------|
| SECURITY_ARCHITECTURE.md | AuthN/AuthZ model that this document implements |
| AGENT_PERMISSION_MATRIX.md | Detailed agent permissions expanding on agent roles here |
| SAFE_ACTIONS_MATRIX.md | Action classification informing dangerous action approvals |
| INCIDENT_RESPONSE.md | Incident procedures that trigger emergency lockout |
| ENVIRONMENT_MODEL.md | Environment boundaries that scope access controls |
| SECRETS_POLICY.md | Secret access permissions aligned with roles here |

---

*This document defines who can do what within ProjectOS. All access decisions must be traceable to the roles, boundaries, and approval workflows defined here.*
