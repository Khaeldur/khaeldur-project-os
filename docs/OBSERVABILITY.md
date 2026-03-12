# ProjectOS Observability Model

**Document Purpose:** Define the observability architecture for ProjectOS, covering logging, metrics, traces, alerts, workflow visibility, and agent behavior monitoring.

**Owner:** ProjectOS Core Maintainers
**Last Updated:** 2026-03-12
**Status:** Active (Definition phase -- no observability pipeline exists yet; see GAP-012)

---

## 1. Purpose

Observability is the ability to understand a system's internal state by examining its outputs. In ProjectOS, observability is not optional infrastructure -- it is a first-class requirement. Every agent, skill, workflow, and integration must be observable.

The observability model answers three questions:
1. **What happened?** (Logs)
2. **What is the current state?** (Metrics)
3. **How did we get here?** (Traces)

And enables one action:
4. **Who needs to know?** (Alerts)

---

## 2. Logging

### 2.1 Log Categories

| Category | Description | Examples |
|----------|-------------|---------|
| **Operational** | System operations: starts, stops, configuration changes. | Agent started, workflow completed, integration connected. |
| **Execution** | Step-by-step execution details: inputs, outputs, decisions. | Skill invoked with parameters, evaluation score computed, memory written. |
| **Error** | Failures, exceptions, and error conditions. | Skill timeout, schema validation failure, authentication error. |
| **Security** | Security-relevant events: access, authentication, authorization. | Login attempt, permission check, secret rotation, boundary violation. |
| **Audit** | Actions that must be recorded for governance and compliance. | Configuration change, policy modification, approval decision, artifact deletion. |

### 2.2 Log Structure

Every log entry must contain:

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `timestamp` | ISO 8601 | Yes | When the event occurred. Microsecond precision. |
| `level` | enum | Yes | `DEBUG`, `INFO`, `WARN`, `ERROR`, `CRITICAL`. |
| `category` | enum | Yes | One of the categories in Section 2.1. |
| `source` | string | Yes | What component produced this log (agent ID, skill ID, workflow ID). |
| `correlation_id` | string | Yes | Links this log to a trace or workflow execution. |
| `message` | string | Yes | Human-readable description of the event. |
| `data` | object | No | Structured data relevant to the event. |
| `error` | ErrorSpec | No | Error details if applicable (code, message, stack trace). |

### 2.3 Logging Rules

1. **Structured logging only.** No unstructured text dumps. Every log is a structured object.
2. **No secrets in logs.** Credentials, tokens, and sensitive data must never appear in logs. Use references, not values.
3. **Log at the right level.** DEBUG for development. INFO for normal operations. WARN for recoverable issues. ERROR for failures. CRITICAL for system-threatening events.
4. **Correlation is mandatory.** Every log must carry a correlation ID that links it to the broader operation context.
5. **Retention follows policy.** Log retention aligns with the artifact retention policy for the relevant category.

---

## 3. Metrics

### 3.1 Metric Types

| Type | Description | Examples |
|------|-------------|---------|
| **Counter** | Monotonically increasing value. | Total skills invoked, total errors, total workflows completed. |
| **Gauge** | Point-in-time value that can increase or decrease. | Active agents, queue depth, memory store size. |
| **Histogram** | Distribution of values over time. | Skill execution duration, evaluation scores, response latency. |
| **Summary** | Pre-calculated quantiles over a time window. | P50/P95/P99 latency, median evaluation score. |

### 3.2 Required Metrics

Every ProjectOS deployment must emit the following metrics:

| Metric | Type | Labels | Description |
|--------|------|--------|-------------|
| `projectos_agent_executions_total` | Counter | `agent_id`, `status` | Total agent executions by outcome. |
| `projectos_agent_execution_duration_seconds` | Histogram | `agent_id` | Agent execution duration. |
| `projectos_skill_invocations_total` | Counter | `skill_id`, `status` | Total skill invocations by outcome. |
| `projectos_skill_duration_seconds` | Histogram | `skill_id` | Skill execution duration. |
| `projectos_workflow_executions_total` | Counter | `workflow_id`, `status` | Total workflow executions by outcome. |
| `projectos_workflow_duration_seconds` | Histogram | `workflow_id` | Workflow execution duration. |
| `projectos_evaluation_scores` | Histogram | `evaluator_id`, `target_type` | Distribution of evaluation scores. |
| `projectos_integration_health` | Gauge | `integration_id`, `state` | Current health state of integrations. |
| `projectos_memory_operations_total` | Counter | `operation`, `status` | Total memory read/write operations. |
| `projectos_errors_total` | Counter | `source`, `category` | Total errors by source and category. |
| `projectos_active_agents` | Gauge | -- | Number of currently running agents. |
| `projectos_active_workflows` | Gauge | -- | Number of currently running workflows. |

### 3.3 Metric Rules

1. **Metrics are lightweight.** Metric collection must not materially impact system performance.
2. **Labels are bounded.** High-cardinality labels (user IDs, request IDs) must not be used as metric labels. Use logs and traces for high-cardinality data.
3. **Metrics are real.** Metrics must reflect actual system state. Synthetic or estimated metrics must be clearly labeled.
4. **Metrics are durable.** Metrics must survive component restarts. Use push-based collection or persistent local storage.

---

## 4. Traces

### 4.1 Trace Structure

A trace represents the end-to-end execution path of an operation across components.

| Field | Description |
|-------|-------------|
| `trace_id` | Unique identifier for the entire trace. |
| `span_id` | Unique identifier for a single operation within the trace. |
| `parent_span_id` | The span that initiated this span. Null for root spans. |
| `operation` | What this span represents (e.g., `agent.execute`, `skill.invoke`, `workflow.step`). |
| `start_time` | When the operation started. |
| `end_time` | When the operation completed. |
| `status` | `OK`, `ERROR`, `TIMEOUT`. |
| `attributes` | Key-value pairs with operation-specific context. |
| `events` | Timestamped events within the span (e.g., retries, checkpoints). |

### 4.2 Required Trace Points

| Component | Required Spans |
|-----------|---------------|
| **Agent** | Agent execution (root), each skill invocation, each decision point. |
| **Workflow** | Workflow execution (root), each step, each contract check. |
| **Skill** | Skill invocation (root), external calls, validation steps. |
| **Integration** | Integration call (root), authentication, request, response parsing. |

### 4.3 Trace Rules

1. **Trace context propagation.** Every inter-component call must propagate trace context. Dropped context breaks trace continuity.
2. **Traces are sampled.** In production, traces may be sampled to manage volume. Critical operations (errors, boundary violations, security events) must always be traced.
3. **Trace retention.** Traces follow the Short-term retention class (30 days) unless they contain error or security spans, which follow Standard retention (1 year).

---

## 5. Alerts

### 5.1 Alert Conditions

| Condition | Severity | Action |
|-----------|----------|--------|
| Agent boundary violation detected. | Critical | Immediate page. Suspend agent. |
| Workflow contract violation. | High | Alert operator. Preserve state. |
| Integration health transitions to Unhealthy. | High | Alert operator. Activate circuit breaker. |
| Evaluation score below critical threshold. | High | Alert operator. Block downstream consumption. |
| Error rate exceeds threshold. | Medium-High | Alert operator. Investigate root cause. |
| Memory write rejected by policy. | Medium | Log and alert. Investigate source. |
| Secret rotation overdue. | Medium | Alert security contact. |
| Skill execution time exceeds 2x expected duration. | Low-Medium | Log warning. Review if recurring. |

### 5.2 Alert Rules

1. **Alerts are actionable.** Every alert must indicate what the recipient should do. Non-actionable alerts are noise.
2. **Alerts have owners.** Every alert routes to a defined recipient or channel.
3. **Alerts are deduplicated.** The same condition does not produce repeated alerts within a suppression window.
4. **Alert fatigue is a risk.** Alert volume is monitored. If alert volume exceeds the team's capacity to respond, thresholds must be recalibrated.

---

## 6. Workflow Visibility

Workflows must provide real-time visibility into their execution state:

| Visibility Point | What Is Visible |
|-----------------|-----------------|
| **Workflow status** | Current state: pending, running, completed, failed. |
| **Step progress** | Which step is currently executing, which have completed, which are pending. |
| **Contract status** | Pre-conditions verified, invariants holding, post-conditions pending. |
| **Duration tracking** | Elapsed time, estimated time remaining, step-level duration. |
| **Failure details** | If failed: which step, what error, what recovery was attempted. |

---

## 7. Agent Behavior Monitoring

Agent behavior monitoring goes beyond standard observability to track agent decision-making patterns:

| Monitoring Aspect | What Is Tracked | Why |
|-------------------|----------------|-----|
| **Decision frequency** | How often the agent makes decisions. | Detect loops or stalls. |
| **Boundary proximity** | How close agent actions come to defined boundaries. | Early warning of potential violations. |
| **Skill utilization** | Which skills the agent invokes and how often. | Detect unexpected behavior patterns. |
| **Output quality trend** | Evaluation scores over time. | Detect degradation. |
| **Escalation frequency** | How often the agent escalates. | Detect scope or capability issues. |
| **Resource consumption** | CPU, memory, I/O used by agent execution. | Detect resource leaks or abuse. |

---

## 8. How to Update This Document

1. **Adding a metric:** Submit a PR with the metric definition following the format in Section 3.2.
2. **Adding an alert condition:** Submit a PR with the condition, severity, and action. Must be actionable.
3. **Changing log structure:** Requires RFC process. Changes affect all components.
4. **Adding trace points:** Submit a PR. Must include justification for new instrumentation.

---

## 9. Minimum Standards

- Every component (agent, skill, workflow, integration) must emit structured logs.
- Every component must participate in trace propagation.
- Required metrics (Section 3.2) must be emitted by every deployment.
- Alerts must be actionable and routed to defined owners.
- Security and audit logs must not be disableable.
- No secrets or sensitive data in logs, metrics, or traces.
- Observability infrastructure failures must not cause system failures (observability is non-blocking).
- Observability data retention must follow the defined retention policy.
