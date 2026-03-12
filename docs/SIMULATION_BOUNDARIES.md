# Simulation Boundaries

> ProjectOS Singular Universal Core Framework -- Simulation Boundaries Document

## Purpose

This document defines the boundaries between simulated and real actions within the ProjectOS ecosystem. In systems that include autonomous agents, workflow automation, and multi-environment execution, the distinction between "simulated" (dry-run, preview, test) and "real" (live, committed, production-affecting) actions must be explicit, enforced, and auditable.

The core principle is: **no simulated action may produce real-world side effects, and no real action may be executed without explicit acknowledgment that it is real.**

---

## Required Sections

Every revision of this document must contain:

1. Simulated vs. Real Action Labels
2. No Production Bleed-Through Rule
3. Action Gating on Boundary Crossing
4. Simulation Environment Requirements
5. Agent Simulation Rules
6. Boundary Violation Detection and Response

---

## How to Update This Document

1. Propose changes via pull request with the label `simulation-boundaries`.
2. New action types must be classified as simulated or real with explicit labels.
3. Changes to bleed-through rules or action gating require security-designated reviewer approval.
4. After merge, verify that all agent runtimes and workflow engines enforce updated labels.

**Last Reviewed:** 2026-03-12
**Revision:** 1.0

---

## Minimum Standards

- Every action in the system must carry an explicit simulation/real label.
- Simulated actions must never produce persistent state changes in production.
- Crossing from simulated to real execution requires an explicit gate.
- Agents must not be able to override their simulation label.
- Boundary violations must be detectable and must generate alerts.

---

## 1. Simulated vs. Real Action Labels

Every action executed within ProjectOS carries an execution mode label.

### Action Labels

| Label | Code | Description | Side Effects |
|-------|------|-------------|-------------|
| **Simulated** | `SIM` | Action is previewed, dry-run, or executed against synthetic targets. No persistent real-world side effects. | None. All outputs are marked as simulated. |
| **Real** | `REAL` | Action produces persistent, real-world side effects. Changes are committed. | Full. Changes are committed, messages are sent, data is modified. |
| **Gated** | `GATED` | Action is prepared but held at an approval gate before execution. Neither simulated nor real until the gate resolves. | None until approved. Full after approval. |

### Label Assignment Rules

1. **Labels are assigned at action creation.** When an action is instantiated, it receives a label based on the executing environment and workflow context.
2. **Labels are immutable after assignment.** An action's label cannot be changed after creation. To execute a real version of a simulated action, a new action with the `REAL` label must be created.
3. **Labels propagate to sub-actions.** If a workflow action spawns sub-actions, the sub-actions inherit the parent's label unless explicitly gated.
4. **Labels are included in audit logs.** Every audit log entry includes the action's execution mode label.

### Label Visibility

| Context | Label Visibility |
|---------|-----------------|
| Agent runtime | Label is available in the action context. Agents can read but not modify the label. |
| Workflow engine | Label is enforced by the engine. Workflows cannot override the label. |
| API responses | Label is included in action response metadata. |
| UI | Simulated actions are visually distinct from real actions (e.g., banner, color, icon). |
| Audit log | Label is a required field in every audit entry. |

---

## 2. No Production Bleed-Through Rule

**Core Rule: Simulated actions must never produce real-world side effects in production.**

### Bleed-Through Prohibited Scenarios

| Scenario | Risk | Prevention |
|----------|------|------------|
| Simulated agent sends a real email | Reputation damage, user confusion | Outbound communication gating by action label |
| Simulated workflow writes to production database | Data corruption, integrity violation | Database write protection for `SIM`-labeled actions |
| Simulated deployment pushes to production | Service disruption, unauthorized change | Deployment pipeline rejects `SIM`-labeled artifacts for production |
| Simulated API call hits a real external service | Data leakage, billing charges, rate limit consumption | External API gateway blocks `SIM`-labeled outbound requests |
| Simulated test uses real user credentials | Privacy violation, unauthorized access | Credential injection blocked for `SIM`-labeled contexts |

### Bleed-Through Prevention Controls

| Control | Enforcement Point | Mechanism |
|---------|-------------------|-----------|
| Label-aware database proxy | Data layer | Database proxy inspects action label; rejects writes from `SIM` actions to production tables |
| Label-aware API gateway | Edge / outbound | API gateway inspects action label; blocks external calls from `SIM` actions |
| Label-aware message queue | Communication layer | Message queue filters `SIM`-labeled messages from production queues |
| Label-aware deployment pipeline | CI/CD | Pipeline rejects `SIM`-labeled artifacts from production deployment targets |
| Label-aware notification service | Communication layer | Notification service blocks real sends from `SIM`-labeled actions; routes to simulation sink |

### Simulation Sinks

For simulated actions that need to "send" or "write", simulation sinks provide safe targets:

| Real Target | Simulation Sink | Behavior |
|-------------|----------------|----------|
| Production database | Simulation database (ephemeral) | Writes succeed but are discarded on simulation end |
| External email service | Log-only email sink | Email is logged but not sent |
| External API | Mock API or request log | Request is logged; response is synthetic |
| Message queue | Simulation queue | Message is queued but not processed by real consumers |
| File system (production) | Temporary simulation directory | Files written to temp directory, cleaned on simulation end |

---

## 3. Action Gating on Boundary Crossing

When execution transitions from simulated to real, or from a lower-trust environment to a higher-trust environment, an action gate is required.

### Boundary Crossings That Require Gates

| Crossing | Gate Type | Approval Required |
|----------|-----------|-------------------|
| SIM to REAL within same environment | Execution mode gate | Human confirmation or pre-approved workflow |
| Any action from dev/staging targeting production | Environment promotion gate | Senior operator (O-02+) approval |
| Agent action transitioning from read to write in production | Agent write gate | Pre-approved workflow or human-in-the-loop |
| Agent action transitioning from internal to external (API call, email, etc.) | External action gate | Human-in-the-loop or pre-approved template |
| Bulk operation (any label) | Volume gate | Approval with scope confirmation |
| Irreversible action (any label) | Irreversibility gate | Explicit confirmation with rollback assessment |

### Gate Resolution Process

```
Action reaches gate --> Gate context displayed (action details, target, label, impact) --> Approval requested --> Approver reviews --> Approve / Deny --> Action proceeds or is rejected --> Decision logged
```

### Gate Properties

| Property | Requirement |
|----------|-------------|
| Timeout | Gates expire if not resolved within a defined window (default: 1 hour) |
| Non-bypassable | Gates cannot be bypassed by the action initiator or the agent |
| Logged | Gate creation, resolution, and expiry are logged in the audit trail |
| Contextual | Gate displays full action context to the approver (what, where, who, why) |
| Atomic | Gate resolution is atomic -- partial approval is not possible |

---

## 4. Simulation Environment Requirements

Simulation environments must be structured to prevent bleed-through while providing realistic execution feedback.

### Simulation Environment Properties

| Property | Requirement |
|----------|-------------|
| Isolation | Simulation environments have no network path to production services |
| Data | Simulation environments use synthetic data only (or anonymized data with approval) |
| Credentials | Simulation environments use simulation-only credentials with no production access |
| State | Simulation state is ephemeral and discarded at simulation end |
| Monitoring | Simulation actions are logged but routed to simulation-specific log streams |
| External Services | External service calls are intercepted and routed to mocks or simulation sinks |

### Simulation Fidelity

| Fidelity Level | Description | Use Case |
|----------------|-------------|----------|
| Low | Mocked responses, no real computation | Quick validation, smoke testing |
| Medium | Real computation against synthetic data, mocked external services | Integration testing, workflow validation |
| High | Real computation against anonymized data, sandboxed external services | Pre-production validation, performance testing |

---

## 5. Agent Simulation Rules

Agents have additional simulation constraints due to their autonomous nature.

### Agent-Specific Rules

| Rule ID | Rule | Enforcement |
|---------|------|-------------|
| ASR-01 | Agents must respect the action label of their execution context | Agent runtime enforces; agents cannot read or modify the label assignment mechanism |
| ASR-02 | Agents in SIM mode cannot request REAL mode transitions | Mode transition requests from agents in SIM mode are rejected |
| ASR-03 | Agent tool calls carry the agent's action label | Tool invocation layer propagates the label to all tool calls |
| ASR-04 | Agent outputs in SIM mode are labeled as simulated | All outputs carry the `SIM` label for downstream consumers |
| ASR-05 | Agents cannot detect whether they are in SIM or REAL mode (when appropriate) | Optional: for evaluation fidelity, agents may be unaware of their mode |
| ASR-06 | Agent SIM sessions have resource limits | SIM sessions have tighter resource quotas to prevent runaway simulation |

### Agent Simulation Workflow

```
Agent Task Created (SIM mode)
  --> Agent receives SIM-scoped permissions
    --> Agent executes actions (all labeled SIM)
      --> Tool calls routed to simulation sinks
        --> Results returned (marked SIM)
          --> Agent produces output (marked SIM)
            --> Simulation session ends, state discarded
```

---

## 6. Boundary Violation Detection and Response

### What Constitutes a Boundary Violation

| Violation Type | Description | Severity |
|---------------|-------------|----------|
| SIM action producing real side effect | Simulated action writes to production database, sends real email, etc. | Critical |
| Missing action label | Action executed without a SIM/REAL/GATED label | High |
| Label tampering | Action label modified after assignment | Critical |
| Gate bypass | Action executed without resolving a required gate | Critical |
| Environment escape | SIM action network traffic reaching production services | Critical |
| Agent mode override | Agent overriding or ignoring its assigned simulation mode | High |

### Detection Methods

| Detection | Method | Frequency |
|-----------|--------|-----------|
| Production write audit | All production writes cross-referenced against action labels | Continuous |
| Network boundary monitoring | Network flow analysis for simulation-to-production traffic | Continuous |
| Label integrity verification | Audit log analysis for missing or tampered labels | Hourly |
| Gate resolution audit | All gate-requiring actions verified for gate resolution records | Hourly |
| Simulation sink overflow | Monitor simulation sinks for unexpected volume or content | Continuous |

### Response to Boundary Violations

| Violation Severity | Response |
|-------------------|----------|
| Critical | Immediate: halt affected workflow, revoke agent permissions, trigger P1 incident response. Investigate root cause. |
| High | Alert security team, investigate within 4 hours, remediate within 24 hours. |

---

## Cross-References

| Document | Relationship |
|----------|-------------|
| ENVIRONMENT_MODEL.md | Environment definitions that scope simulation boundaries |
| SAFE_ACTIONS_MATRIX.md | Action safety classification intersecting with simulation labels |
| AGENT_PERMISSION_MATRIX.md | Agent permissions constrained by simulation mode |
| SECURITY_ARCHITECTURE.md | Control boundaries enforcing simulation isolation |
| ACCESS_CONTROL.md | Approval gates for boundary crossings |
| INCIDENT_RESPONSE.md | Incident process for boundary violations |

---

*This document defines the boundary between simulated and real within ProjectOS. No simulated action may produce real-world side effects, and every boundary crossing requires an explicit gate.*
