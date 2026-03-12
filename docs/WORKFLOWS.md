# ProjectOS Workflow Model

**Document Purpose:** Define what a workflow is within ProjectOS, the required properties every workflow must have, how workflows are triggered and governed, and canonical workflow patterns.

**Owner:** ProjectOS Core Maintainers
**Last Updated:** 2026-03-12
**Status:** Active (Definition phase -- no workflow engine exists yet; see GAP-003)

---

## 1. Purpose

A workflow is a defined sequence of steps that transforms inputs into outputs through a governed, observable, and recoverable process. Workflows orchestrate skills and may be initiated by agents, triggers, or human operators.

The distinction between workflows and other constructs:
- An **agent** decides what to do. A **workflow** defines how to do it.
- A **skill** does one thing. A **workflow** chains multiple things together.
- A **script** runs code. A **workflow** runs code with contracts, observability, failure handling, and recovery.

---

## 2. Workflow Contract: Required Properties

Every workflow must define all of the following properties.

### 2.1 Property Table

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string | Yes | Unique identifier. Format: `workflow-{domain}-{name}`, e.g., `workflow-compliance-audit-cycle`. |
| `name` | string | Yes | Human-readable name. |
| `version` | semver | Yes | Workflow definition version. |
| `description` | string | Yes | What this workflow accomplishes end-to-end. |
| `trigger` | TriggerSpec | Yes | What causes this workflow to start. Options: schedule, event, manual, condition, agent-initiated. |
| `steps` | array[StepSpec] | Yes | Ordered sequence of steps. Each step references a skill or sub-workflow, defines its inputs, and specifies success/failure transitions. |
| `inputs` | array[InputSpec] | Yes | What the workflow requires to start. Each input has a name, type, schema reference, and required/optional flag. |
| `outputs` | array[OutputSpec] | Yes | What the workflow produces on successful completion. |
| `contracts` | ContractSet | Yes | Pre-conditions, post-conditions, and invariants. Pre-conditions must be true before the workflow starts. Post-conditions must be true when it completes. Invariants must hold throughout execution. |
| `failure_points` | array[FailurePoint] | Yes | Identified points in the workflow where failure is possible, along with the expected failure behavior. |
| `recovery_path` | RecoverySpec | Yes | How the workflow recovers from failures. Options: retry step, skip step (with justification), rollback to checkpoint, abort with cleanup, escalate. |
| `observability` | ObservabilitySpec | Yes | What the workflow logs, what metrics it emits, what traces it generates. Must include: workflow start/end events, step transition events, failure events. |
| `timeout` | duration | Yes | Maximum total execution time for the workflow. |
| `owner` | string | Yes | Who is responsible for this workflow. |

### 2.2 Property Details

#### Steps

Each step in a workflow must define:

| Field | Description |
|-------|-------------|
| `step_id` | Unique within the workflow. Format: `step-{n}-{verb}`. |
| `skill_ref` | Reference to the skill this step invokes. |
| `inputs` | How workflow inputs or previous step outputs map to this step's skill inputs. |
| `on_success` | Next step to execute on success. Can be another step ID or `complete`. |
| `on_failure` | Action on failure. Options: `retry`, `skip`, `rollback`, `abort`, `escalate`. |
| `max_retries` | Maximum retry attempts for this step (if retry is enabled). |
| `checkpoint` | Whether to save workflow state before this step (for rollback). |

#### Contracts

Contracts are the backbone of workflow reliability.

- **Pre-conditions:** Assertions that must be true before the workflow begins. If a pre-condition fails, the workflow does not start. Example: "The source data bucket must be accessible and contain at least one file matching the expected pattern."
- **Post-conditions:** Assertions that must be true when the workflow completes successfully. If a post-condition fails after all steps complete, the workflow is marked as failed despite step-level success. Example: "The output report must contain at least one evaluation result for every input artifact."
- **Invariants:** Assertions that must hold true at every step transition. If an invariant is violated mid-workflow, execution halts. Example: "The total number of records processed must equal the total number of records ingested."

#### Recovery Path

Recovery is not optional. Every workflow must define what happens when things go wrong.

| Recovery Strategy | When to Use | Requirements |
|-------------------|-------------|--------------|
| **Retry step** | Transient failures (network timeout, rate limit). | Max retries and backoff strategy defined. |
| **Skip step** | Step is non-critical and downstream steps can proceed without it. | Justification documented. Output contract adjusted. |
| **Rollback to checkpoint** | Step produced side effects that must be undone. | Checkpoint data preserved. Rollback logic implemented and tested. |
| **Abort with cleanup** | Unrecoverable failure. Workflow cannot proceed. | Cleanup logic releases resources and records failure state. |
| **Escalate** | Failure requires human judgment. | Escalation path defined. Workflow state preserved for manual review. |

---

## 3. Workflow Lifecycle

```
Defined --> Registered --> Validated --> Ready
                                          |
                                     Triggered
                                          |
                                      Running
                                      /      \
                                     /        \
                              Completed      Failed
                                               |
                                          (Recovery)
                                          /    |    \
                                     Retried  Aborted  Escalated
```

---

## 4. Canonical Workflow Patterns

### 4.1 Ingest-Process-Validate

| Field | Value |
|-------|-------|
| **Purpose** | Bring external data into ProjectOS, transform it, and verify it meets quality standards before making it available. |
| **Steps** | 1. Ingest from source (skill: ingest). 2. Transform to canonical format (skill: transform). 3. Validate against schema and quality rules (skill: validate). 4. Archive raw and processed artifacts (skill: archive). |
| **Trigger Pattern** | Schedule (periodic), event (new data available), manual. |
| **Key Contract** | Post-condition: all validated records are archived with lineage metadata. Invariant: record count is consistent across steps. |
| **Recovery** | Retry ingest on transient source failure. Abort on schema violation (bad data must not propagate). |

### 4.2 Generate-Evaluate-Revise

| Field | Value |
|-------|-------|
| **Purpose** | Produce an artifact, evaluate its quality, and iteratively improve it until it meets standards. |
| **Steps** | 1. Generate initial artifact (skill: generate). 2. Evaluate against criteria (skill: evaluate). 3. If evaluation score below threshold, generate revision with evaluation feedback (skill: generate). 4. Re-evaluate. 5. Repeat up to max iterations or until threshold met. 6. Final output or escalate if quality not achieved. |
| **Trigger Pattern** | Agent-initiated, manual. |
| **Key Contract** | Invariant: iteration count must not exceed max_iterations. Post-condition: final artifact meets minimum evaluation threshold OR escalation was triggered. |
| **Recovery** | Retry generation on model error. Escalate if max iterations exceeded without meeting threshold. |

### 4.3 Detect-Classify-Escalate

| Field | Value |
|-------|-------|
| **Purpose** | Identify an anomaly or event, determine its severity and category, and route it to the appropriate handler. |
| **Steps** | 1. Detect event from monitoring data (skill: evaluate). 2. Classify severity and category (skill: score). 3. Generate alert payload (skill: generate). 4. Route alert to appropriate channel (skill: alert). 5. Log detection and classification for audit (skill: archive). |
| **Trigger Pattern** | Event (monitoring threshold crossed), schedule (periodic scan). |
| **Key Contract** | Pre-condition: monitoring data is available and fresh. Post-condition: every detected event has a classification and routing record. |
| **Recovery** | Retry detection on data access failure. Escalate on classification uncertainty (score confidence below threshold). Never suppress an alert on failure -- fail-open for alerting. |

### 4.4 Observe-Alert-Recover

| Field | Value |
|-------|-------|
| **Purpose** | Continuously observe system health, alert on degradation, and initiate recovery actions when appropriate. |
| **Steps** | 1. Collect health metrics (skill: retrieve). 2. Evaluate against SLO thresholds (skill: evaluate). 3. If degraded: generate alert (skill: alert). 4. If recovery action is pre-approved: execute recovery (skill: transform/generate). 5. Verify recovery (skill: validate). 6. Report outcome. |
| **Trigger Pattern** | Schedule (continuous), event (health check failure). |
| **Key Contract** | Invariant: recovery actions must be pre-approved in CONTROL_POLICY.md. Post-condition: system health status is accurately reported regardless of recovery outcome. |
| **Recovery** | Retry metric collection on transient failure. Escalate if recovery action fails or if recovery is not pre-approved. Never auto-recover without pre-approval. |

---

## 5. Workflow Composition Rules

1. **Workflows can nest.** A workflow step can invoke a sub-workflow. Nesting depth is limited to 3 levels to prevent complexity explosion.
2. **Timeouts cascade.** A sub-workflow's timeout must be less than the remaining time budget of the parent workflow.
3. **Failures propagate.** A sub-workflow failure is a step failure in the parent. The parent's recovery path handles it.
4. **Contracts compose.** A sub-workflow's post-conditions become assertions available to subsequent steps in the parent.
5. **Observability is additive.** All sub-workflow events appear in the parent workflow's trace.

---

## 6. How to Update This Document

1. **Adding a new workflow pattern:** Submit a PR with the pattern definition following the template in Section 4.
2. **Modifying the workflow contract:** Requires RFC process. Changes affect all existing workflows.
3. **Adding composition rules:** Requires maintainer review. Composition rules affect system complexity.

---

## 7. Minimum Standards

- Every workflow must satisfy the full workflow contract (Section 2).
- Workflows must define recovery for every identified failure point.
- Contracts (pre-conditions, post-conditions, invariants) are mandatory, not optional.
- Workflow execution must produce an observable trace.
- Workflows must have a defined timeout.
- Workflows without tests are not deployable.
- Workflows must be version-controlled alongside the code they orchestrate.
