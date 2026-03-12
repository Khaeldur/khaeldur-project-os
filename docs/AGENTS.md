# ProjectOS Agent Model

**Document Purpose:** Define what an agent is within ProjectOS, the required properties every agent must have, how agents are governed, and the canonical agent types that the framework supports.

**Owner:** ProjectOS Core Maintainers
**Last Updated:** 2026-03-12
**Status:** Active (Definition phase -- no runtime exists yet; see GAP-002)

---

## 1. Purpose

An agent in ProjectOS is an autonomous or semi-autonomous entity that performs work toward a defined mission. Agents are not scripts, not cron jobs, and not simple functions. An agent has:

- A **mission** it is trying to accomplish.
- **Boundaries** it must not cross.
- **Observable behavior** that can be monitored, evaluated, and audited.
- **Defined failure modes** and escalation paths.

This document defines the agent contract. Any entity that calls itself an agent within ProjectOS must satisfy this contract. Anything that does not satisfy this contract is a skill, a script, or a workflow step -- not an agent.

---

## 2. Agent Contract: Required Properties

Every agent must define all of the following properties. Missing properties are a conformance violation.

### 2.1 Property Table

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string | Yes | Unique identifier. Format: `agent-{domain}-{name}`, e.g., `agent-compliance-auditor`. |
| `name` | string | Yes | Human-readable name. |
| `version` | semver | Yes | Agent definition version. |
| `mission` | string | Yes | A clear statement of what this agent exists to accomplish. Must be specific and measurable. |
| `inputs` | array[InputSpec] | Yes | What data, events, or signals this agent consumes. Each input must have a type, source, and schema reference. |
| `outputs` | array[OutputSpec] | Yes | What this agent produces. Each output must have a type, destination, and schema reference. |
| `triggers` | array[TriggerSpec] | Yes | What causes this agent to activate. Options: schedule, event, manual, condition, chained (triggered by another agent). |
| `skills` | array[SkillRef] | Yes | Which skills this agent uses to accomplish its mission. References to `SKILLS.md` definitions. |
| `permissions` | PermissionSet | Yes | What this agent is allowed to do. Follows least-privilege. References `CONTROL_POLICY.md`. |
| `boundaries` | array[Boundary] | Yes | Hard limits on agent behavior. What it must never do, regardless of mission pressure. |
| `escalation_path` | EscalationSpec | Yes | What happens when the agent encounters a situation it cannot or should not handle. Who gets notified, what state is preserved, what actions are paused. |
| `observability` | ObservabilitySpec | Yes | What the agent logs, what metrics it emits, what traces it participates in. References `OBSERVABILITY.md`. |
| `tests` | array[TestSpec] | Yes | How this agent is tested. Must include: at least one unit test, at least one integration test, at least one boundary test (proving the agent respects its boundaries). |
| `failure_modes` | array[FailureMode] | Yes | Known ways this agent can fail and the expected behavior for each. |
| `owner` | string | Yes | Who is responsible for this agent's definition, behavior, and maintenance. |

### 2.2 Property Details

#### Mission

The mission statement must answer: "If this agent is working correctly, what is true that was not true before?" Vague missions like "help with compliance" are rejected. A valid mission is: "Verify that all data stores referenced in the deployment manifest have encryption-at-rest enabled and report any violations."

#### Boundaries

Boundaries are non-negotiable. They are not guidelines or preferences. Examples:
- "This agent must never modify production data directly."
- "This agent must never approve its own output."
- "This agent must not execute for more than 300 seconds without checkpointing."

#### Escalation Path

Every agent must define what happens when:
- It encounters an error it cannot recover from.
- It encounters a situation outside its mission scope.
- It detects a potential security issue.
- Its evaluation score falls below the defined threshold.

Escalation is not optional. An agent without an escalation path is an uncontrolled agent.

---

## 3. Agent Lifecycle

```
Defined --> Registered --> Validated --> Deployed --> Running --> Evaluated
    |                                       |           |           |
    v                                       v           v           v
 Rejected                              Suspended    Failed     Retired
                                           |           |
                                           v           v
                                       Resumed    Escalated
```

- **Defined:** Agent specification is written.
- **Registered:** Agent is added to the agent registry with a unique ID.
- **Validated:** Agent passes schema validation and conformance checks.
- **Deployed:** Agent is available for triggering in the runtime.
- **Running:** Agent is actively executing.
- **Evaluated:** Agent output is scored by the evaluation harness.
- **Suspended:** Agent is temporarily disabled (manual or automatic).
- **Failed:** Agent encountered an unrecoverable error.
- **Escalated:** Agent failure or boundary violation was escalated per the escalation path.
- **Retired:** Agent is permanently deactivated with rationale recorded.

---

## 4. Canonical Agent Types

These are reference patterns, not a closed list. Custom agents are expected, but they must still satisfy the agent contract.

### 4.1 Planner Agent

| Field | Value |
|-------|-------|
| **Mission Pattern** | Decompose a high-level objective into an actionable sequence of steps, assign each step to the appropriate agent or skill, and track completion. |
| **Typical Inputs** | Objective definition, available agent/skill registry, current system state. |
| **Typical Outputs** | Execution plan, step assignments, progress tracking artifacts. |
| **Key Boundaries** | Must not execute steps directly. Must not override other agents' boundaries. Must not plan beyond its authorization scope. |
| **Evaluation Criteria** | Plan completeness, step ordering correctness, feasibility score. |

### 4.2 Evaluator Agent

| Field | Value |
|-------|-------|
| **Mission Pattern** | Assess the quality, correctness, or compliance of an artifact, output, or system state against defined criteria. |
| **Typical Inputs** | Artifact to evaluate, evaluation criteria, scoring rubric. |
| **Typical Outputs** | Evaluation report, scores, pass/fail determination, improvement recommendations. |
| **Key Boundaries** | Must not modify the artifact it evaluates. Must not evaluate its own outputs. Must declare conflicts of interest (e.g., if it was involved in producing the artifact). |
| **Evaluation Criteria** | Inter-rater reliability, consistency, calibration against known-good samples. |

### 4.3 Compliance Agent

| Field | Value |
|-------|-------|
| **Mission Pattern** | Verify that system configuration, data handling, access controls, or operational procedures conform to defined policies. |
| **Typical Inputs** | Policy definitions, system state snapshots, configuration files, audit logs. |
| **Typical Outputs** | Compliance report, violation list, remediation recommendations, evidence packages. |
| **Key Boundaries** | Must not remediate violations directly (report only). Must not access data beyond what is needed for verification. Must preserve audit trail integrity. |
| **Evaluation Criteria** | Detection accuracy (false positive/negative rates), coverage completeness, evidence quality. |

### 4.4 Reliability Agent

| Field | Value |
|-------|-------|
| **Mission Pattern** | Monitor system health, detect degradation or anomalies, and trigger appropriate responses to maintain operational reliability. |
| **Typical Inputs** | Health metrics, logs, traces, SLO definitions, incident history. |
| **Typical Outputs** | Health reports, anomaly alerts, incident triggers, recovery recommendations. |
| **Key Boundaries** | Must not take destructive recovery actions without approval. Must not suppress alerts. Must not modify SLO definitions. |
| **Evaluation Criteria** | Detection latency, false alarm rate, coverage of monitored surfaces. |

### 4.5 Research Agent

| Field | Value |
|-------|-------|
| **Mission Pattern** | Gather, synthesize, and organize information from defined sources to answer specific questions or build knowledge artifacts. |
| **Typical Inputs** | Research question, source list, relevance criteria, prior research artifacts. |
| **Typical Outputs** | Research report, source bibliography, confidence assessments, knowledge artifacts. |
| **Key Boundaries** | Must cite all sources. Must not fabricate information. Must distinguish between established facts and inferences. Must not access sources outside its authorized list. |
| **Evaluation Criteria** | Source coverage, citation accuracy, synthesis quality, answer relevance. |

### 4.6 Memory Curator Agent

| Field | Value |
|-------|-------|
| **Mission Pattern** | Govern the memory store by enforcing retention policies, validating memory write requests, managing decay, and ensuring memory integrity. |
| **Typical Inputs** | Memory write requests, retention policies, memory store state, decay schedules. |
| **Typical Outputs** | Approved/rejected write decisions, decay execution reports, memory integrity reports. |
| **Key Boundaries** | Must not write its own memories without external validation. Must not delete memories outside the decay policy. Must preserve provenance metadata on all memory operations. |
| **Evaluation Criteria** | Policy adherence, write quality, decay accuracy, retrieval reliability. |

### 4.7 Operator Copilot Agent

| Field | Value |
|-------|-------|
| **Mission Pattern** | Assist a human operator by providing context, recommendations, and prepared actions for operational decisions. The human retains decision authority. |
| **Typical Inputs** | Operator query, system state, relevant policies, historical precedents. |
| **Typical Outputs** | Context summaries, ranked recommendations, prepared action templates, risk assessments for each option. |
| **Key Boundaries** | Must never execute actions autonomously. Must present options with trade-offs, not single recommendations. Must disclose uncertainty. Must not claim authority it does not have. |
| **Evaluation Criteria** | Recommendation relevance, context accuracy, operator satisfaction, decision outcome tracking. |

---

## 5. Multi-Agent Interaction Rules

When multiple agents operate in the same environment:

1. **No agent may override another agent's boundaries.** A planner cannot instruct an evaluator to skip checks.
2. **Agent-to-agent communication must be observable.** No hidden channels.
3. **Conflict resolution follows a defined hierarchy.** See `CONTROL_POLICY.md`.
4. **Shared resources require explicit locking or coordination.** No implicit assumptions about exclusive access.
5. **Each agent's actions must be independently auditable.** Composite actions must decompose into per-agent audit trails.

---

## 6. How to Update This Document

1. **Adding a new agent type:** Submit a PR with the agent type definition following the template in Section 4. Include mission pattern, typical inputs/outputs, key boundaries, and evaluation criteria.
2. **Modifying the agent contract:** Requires RFC process. Changes to required properties affect all existing agents and require migration plans.
3. **Deprecating an agent type:** Mark as deprecated with rationale. Remove after two release cycles with no active instances.

---

## 7. Minimum Standards

- Every agent deployed in ProjectOS must satisfy the full agent contract (Section 2).
- No agent may operate without defined boundaries and an escalation path.
- Agent definitions must be version-controlled alongside the code they govern.
- Agent behavior must be testable. An untestable agent is not deployable.
- Agents must not self-evaluate. Evaluation requires a separate evaluator.
- All agent types must be documented in this file or in a linked extension document.
