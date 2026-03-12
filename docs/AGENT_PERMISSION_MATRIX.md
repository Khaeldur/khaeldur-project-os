# Agent Permission Matrix

> ProjectOS Singular Universal Core Framework -- Agent Permission Matrix Document

## Purpose

This document defines the detailed permission model for autonomous agents operating within the ProjectOS ecosystem. It specifies what agents can read, write, and execute, and what requires human approval. This matrix operationalizes the agent roles defined in ACCESS_CONTROL.md and the action classifications in SAFE_ACTIONS_MATRIX.md into a concrete, enforceable permission model.

Agents are fundamentally different from human users. Their permissions are task-scoped, time-bounded, and revocable by the orchestration layer. This document ensures that agent capabilities are precisely bounded.

---

## Required Sections

Every revision of this document must contain:

1. Permission Model Principles
2. Read Permissions
3. Write Permissions
4. Execute Permissions
5. Approval-Required Operations
6. Permission Grant Lifecycle
7. Permission Enforcement Architecture
8. Violation Detection and Response

---

## How to Update This Document

1. Propose changes via pull request with the label `agent-permission-matrix`.
2. Permission expansions (granting new capabilities) require security-designated reviewer approval.
3. Permission restrictions (removing capabilities) can be approved by any maintainer.
4. Changes must include: affected agent roles, affected resources, justification, and risk assessment.
5. After merge, update orchestrator permission policies and agent runtime enforcement.

**Last Reviewed:** 2026-03-12
**Revision:** 1.0

---

## Minimum Standards

- Every agent permission must be scoped to a specific task and have an expiration.
- No agent may have standing (permanent) permissions.
- All agent actions must be attributable to a specific task, workflow, and initiating identity.
- Agents cannot grant, modify, or revoke permissions for any identity (including themselves).
- Permission violations must be detected in real-time and trigger immediate response.

---

## 1. Permission Model Principles

### Core Principles

| Principle | Description |
|-----------|-------------|
| **Task-scoped** | Permissions are granted per-task and expire when the task completes |
| **Least privilege** | Agents receive only the permissions required for their specific task |
| **Explicit grant** | All permissions are explicitly granted; there are no implicit permissions |
| **Non-transferable** | Agents cannot delegate their permissions to other agents or identities |
| **Non-self-modifiable** | Agents cannot modify their own permission set |
| **Auditable** | All permission grants, uses, and revocations are logged |
| **Fail-closed** | If the permission system is unavailable, all agent actions are denied |
| **Time-bounded** | Permissions have a maximum lifetime regardless of task duration |

### Permission Dimensions

Every agent permission is defined along four dimensions:

| Dimension | Description | Example Values |
|-----------|-------------|---------------|
| **Resource** | What the agent can access | Specific database table, API endpoint, file path, tool |
| **Action** | What the agent can do with the resource | Read, write, delete, execute, invoke |
| **Scope** | How broadly the permission applies | Specific record, specific table, specific service |
| **Duration** | How long the permission lasts | Per-task, per-workflow, maximum N minutes |

---

## 2. Read Permissions

Read permissions control what data and resources an agent can observe.

### Read Permission Matrix

| Resource Category | AG-01 (Read) | AG-02 (Write) | AG-03 (Execute) | AG-04 (Workflow) | AG-05 (Privileged) |
|-------------------|-------------|---------------|-----------------|-----------------|-------------------|
| Task-specific data (per grant) | Allowed | Allowed | Allowed | Allowed | Allowed |
| Public data | Allowed | Allowed | Allowed | Allowed | Allowed |
| Internal data (per grant) | Allowed | Allowed | Allowed | Allowed | Allowed |
| Confidential data | Per-task grant required | Per-task grant required | Per-task grant required | Per-task grant required | Pre-approved workflow |
| Restricted data | Not permitted | Not permitted | Not permitted | Pre-approved workflow only | Pre-approved workflow only |
| System configuration | Not permitted | Not permitted | Read-only (scoped) | Read-only (scoped) | Read-only (scoped) |
| Audit logs | Not permitted | Not permitted | Not permitted | Not permitted | Not permitted |
| Other agents' state | Not permitted | Not permitted | Not permitted | Read (sub-agents only) | Read (sub-agents only) |
| Secret values | Not permitted | Not permitted | Injected only (no direct read) | Injected only | Injected only |
| User credentials | Not permitted | Not permitted | Not permitted | Not permitted | Not permitted |

### Read Permission Conditions

1. **Data classification enforcement.** Agents cannot read data above the classification level authorized in their task grant.
2. **Output filtering.** Data read by an agent is subject to output filtering before being included in agent responses or tool calls.
3. **No persistent caching.** Agents must not cache read data beyond the current task scope.
4. **Read volume limits.** Agents have configurable limits on data volume read per task to prevent mass exfiltration.

---

## 3. Write Permissions

Write permissions control what data and resources an agent can create, modify, or delete.

### Write Permission Matrix

| Resource Category | AG-01 (Read) | AG-02 (Write) | AG-03 (Execute) | AG-04 (Workflow) | AG-05 (Privileged) |
|-------------------|-------------|---------------|-----------------|-----------------|-------------------|
| Own task state (logs, intermediate results) | Allowed | Allowed | Allowed | Allowed | Allowed |
| Task-scoped temporary data | Not permitted | Allowed | Allowed | Allowed | Allowed |
| Shared data (non-production) | Not permitted | Gated | Gated | Gated | Gated |
| Shared data (production) | Not permitted | Not permitted | Not permitted | Pre-approved only | Pre-approved only |
| System configuration | Not permitted | Not permitted | Not permitted | Not permitted | Pre-approved only |
| Security policies | Not permitted | Not permitted | Not permitted | Not permitted | Not permitted |
| Audit logs | Not permitted | Not permitted | Not permitted | Not permitted | Not permitted |
| Other agents' state | Not permitted | Not permitted | Not permitted | Not permitted | Not permitted |
| User data (create) | Not permitted | Gated | Gated | Gated | Pre-approved only |
| User data (modify) | Not permitted | Not permitted | Not permitted | Pre-approved only | Pre-approved only |
| User data (delete) | Not permitted | Not permitted | Not permitted | Not permitted | Not permitted |

### Write Permission Conditions

1. **Write scope enforcement.** Agents can only write to resources explicitly listed in their task grant.
2. **Write volume limits.** Agents have configurable limits on write volume per task to prevent data corruption at scale.
3. **Cascading write tracking.** If an agent write triggers downstream writes, the entire cascade is logged as a unit.
4. **Reversibility preference.** Agent writes should prefer reversible patterns (soft delete, versioned updates) over irreversible ones.

---

## 4. Execute Permissions

Execute permissions control what tools, APIs, and computational resources an agent can invoke.

### Execute Permission Matrix

| Capability | AG-01 (Read) | AG-02 (Write) | AG-03 (Execute) | AG-04 (Workflow) | AG-05 (Privileged) |
|------------|-------------|---------------|-----------------|-----------------|-------------------|
| Internal read-only tools | Not permitted | Not permitted | Allowed (per-task tool list) | Allowed | Allowed |
| Internal read-write tools | Not permitted | Not permitted | Gated | Allowed (per-workflow) | Allowed |
| External API calls (read-only) | Not permitted | Not permitted | Gated | Gated | Pre-approved list |
| External API calls (write) | Not permitted | Not permitted | Not permitted | Gated | Pre-approved list |
| Code execution (sandboxed) | Not permitted | Not permitted | Allowed (sandbox only) | Allowed (sandbox only) | Allowed (sandbox only) |
| Code execution (unsandboxed) | Not permitted | Not permitted | Not permitted | Not permitted | Not permitted |
| Sub-agent delegation | Not permitted | Not permitted | Not permitted | Allowed (pre-defined) | Allowed (pre-defined) |
| Workflow creation | Not permitted | Not permitted | Not permitted | Not permitted | Not permitted |
| Deployment actions | Not permitted | Not permitted | Not permitted | Not permitted | Pre-approved only |
| Infrastructure modification | Not permitted | Not permitted | Not permitted | Not permitted | Not permitted |

### Execute Permission Conditions

1. **Tool allowlist.** Agents can only invoke tools explicitly listed in their task grant.
2. **Rate limiting.** All agent tool invocations are rate-limited per task and per time window.
3. **Timeout enforcement.** Tool invocations have maximum execution time limits.
4. **Output sanitization.** Tool outputs are sanitized before being returned to the agent context.
5. **No arbitrary code execution.** Agents cannot execute arbitrary code outside a sandboxed environment.

---

## 5. Approval-Required Operations

These operations always require human approval, regardless of agent role.

### Universal Approval Requirements

| Operation | Approval Type | Approver |
|-----------|--------------|----------|
| Write to production data | Pre-approved workflow or per-action | Senior operator (O-02+) |
| Send external communications | Per-message or pre-approved template | Human-in-the-loop |
| Access confidential/restricted data | Per-task grant | Data owner |
| Call external APIs with side effects | Pre-approved API list or per-call | Workflow approver |
| Bulk operations (> threshold) | Per-operation with scope confirmation | Operator (O-01+) |
| Cross-environment actions | Per-action | Environment operator |
| Actions exceeding time/resource budget | Budget extension request | Workflow approver |

### Approval Workflow for Agents

```
Agent Action Request
  --> Permission Check (automatic)
    --> Allowed? --> Execute
    --> Gated? --> Create Approval Request
      --> Route to Approver
        --> Approved? --> Execute
        --> Denied? --> Return denial to agent
        --> Timeout? --> Return timeout to agent
    --> Prohibited? --> Reject with explanation
```

### Approval Context

When an agent requests approval, the following context is provided to the approver:

| Context Field | Description |
|--------------|-------------|
| Agent ID | Which agent is requesting |
| Task ID | Which task the agent is executing |
| Workflow ID | Which workflow initiated the task |
| Initiating Identity | Which human or system initiated the workflow |
| Action Description | What the agent wants to do |
| Target Resource | What resource will be affected |
| Expected Impact | What changes will result |
| Reversibility | Whether the action is reversible |
| Environment | Which environment the action targets |

---

## 6. Permission Grant Lifecycle

### Grant Issuance

```
Task Created --> Orchestrator Evaluates Task Requirements --> Permission Set Computed --> Grants Issued --> Agent Receives Token with Grants --> Task Executes
```

### Grant Properties

| Property | Description |
|----------|-------------|
| Grant ID | Unique identifier for the permission grant |
| Agent ID | Agent receiving the grant |
| Task ID | Task the grant is scoped to |
| Resource | Specific resource(s) covered |
| Actions | Specific actions permitted (read, write, execute) |
| Issued At | Timestamp of grant issuance |
| Expires At | Timestamp of grant expiration |
| Max Duration | Maximum grant lifetime (default: task duration, max: 4 hours) |
| Issuer | Orchestrator identity that issued the grant |

### Grant Revocation

Grants are revoked when:

| Trigger | Revocation Timing |
|---------|-------------------|
| Task completion | Immediate |
| Task failure | Immediate |
| Task timeout | Immediate |
| Grant expiration | Automatic at expiry time |
| Security incident | Immediate (emergency revocation) |
| Agent suspension | Immediate |
| Manual revocation by operator | Immediate |

### Grant Audit

Every grant event is logged:

| Event | Logged Fields |
|-------|---------------|
| Grant issued | Grant ID, agent ID, task ID, resource, actions, expiry, issuer |
| Grant used | Grant ID, agent ID, action, resource, timestamp, result |
| Grant revoked | Grant ID, revocation reason, revocation timestamp |
| Grant expired | Grant ID, expiry timestamp |
| Grant denied (insufficient permission) | Agent ID, requested action, resource, denial reason |

---

## 7. Permission Enforcement Architecture

### Enforcement Points

| Layer | Enforcement | Mechanism |
|-------|-------------|-----------|
| Orchestrator | Grant issuance | Computes permission set based on task requirements and policy |
| Agent Runtime | Action interception | Intercepts all agent actions and checks against active grants |
| Data Layer | Query authorization | Database proxy verifies agent identity and grant before query execution |
| Tool Layer | Tool invocation check | Tool invocation layer verifies grant covers the requested tool |
| Network Layer | Outbound filtering | Network proxy verifies grant covers external API targets |
| Output Layer | Response filtering | Output filter scans agent responses for data above classification |

### Enforcement Failure Modes

| Failure | Behavior |
|---------|----------|
| Permission service unavailable | Fail closed -- all agent actions denied |
| Grant lookup timeout | Fail closed -- action denied, retry with backoff |
| Ambiguous permission | Fail closed -- deny and log for review |
| Enforcement conflict (multiple policies) | Most restrictive policy wins |

---

## 8. Violation Detection and Response

### Permission Violations

| Violation Type | Detection | Response |
|---------------|-----------|----------|
| Action without valid grant | Real-time enforcement | Block action, log violation, alert |
| Action exceeding grant scope | Real-time enforcement | Block action, log violation, alert |
| Grant forgery attempt | Token signature verification | Block action, suspend agent, P1 alert |
| Excessive denied requests | Pattern analysis | Investigate agent behavior, potential suspension |
| Data exfiltration pattern (high read volume) | Volume monitoring | Rate limit, alert, potential suspension |
| Permission boundary probing | Pattern analysis | Log, alert, review agent task definition |

### Response Escalation

| Violation Count (per task) | Response |
|---------------------------|----------|
| 1 | Log and alert |
| 3 | Alert security team, review agent task |
| 5 | Suspend agent, require task review before restart |
| Pattern across multiple tasks | Review agent workflow definition, potential permanent restriction |

---

## Cross-References

| Document | Relationship |
|----------|-------------|
| ACCESS_CONTROL.md | Agent roles that this matrix implements in detail |
| SAFE_ACTIONS_MATRIX.md | Action classifications that align with permission levels here |
| SECURITY_ARCHITECTURE.md | Least privilege direction that this matrix enforces |
| SIMULATION_BOUNDARIES.md | Simulation constraints on agent permissions |
| ENVIRONMENT_MODEL.md | Environment-specific agent behavior rules |
| THREAT_MODEL.md | Agent-specific threats mitigated by permission controls |
| MISUSE_MODEL.md | Unsafe autonomy scenarios prevented by this matrix |
| DATA_CLASSIFICATION.md | Data classification levels governing read permissions |

---

*This document defines exactly what agents can and cannot do within ProjectOS. Every agent action is checked against this matrix. Ungranted actions are denied.*
