# ProjectOS Operational Runbook

**Document Purpose:** Define the structure and content for operational runbooks governing ProjectOS incident response, common failure modes, recovery procedures, and escalation paths.

**Owner:** ProjectOS Core Maintainers
**Last Updated:** 2026-03-12
**Status:** Active

---

## 1. Purpose

A runbook converts knowledge into action during incidents. When something goes wrong, operators should not need to reason from first principles. This document defines the standard runbook structure, incident categories, response procedures, and escalation paths for ProjectOS operations.

This document complements `INCIDENT_RESPONSE.md` (which defines the incident management framework) by providing the specific operational procedures that responders follow.

---

## 2. Incident Categories

### 2.1 Category Definitions

| Category | Code | Description | Example Scenarios |
|----------|------|-------------|-------------------|
| **Agent Failure** | AF | An agent has stopped functioning, is producing incorrect results, or has violated its boundaries. | Agent timeout, boundary violation, evaluation score collapse, unhandled exception. |
| **Workflow Failure** | WF | A workflow has stalled, failed a contract, or entered an unrecoverable state. | Step failure after max retries, contract violation, timeout exceeded, circular dependency. |
| **Data Integrity** | DI | Data has been corrupted, lost, or is inconsistent with expected state. | Schema drift, missing records, duplicate writes, failed migration. |
| **Integration Failure** | IF | An external system is unreachable, returning errors, or behaving unexpectedly. | API timeout, authentication expiry, rate limiting, breaking API change. |
| **Security Incident** | SI | A security control has been bypassed, credentials may be compromised, or unauthorized access is detected. | Secret exposure, permission escalation, unauthorized agent action, vulnerability exploitation. |
| **Performance Degradation** | PD | System performance has dropped below acceptable thresholds. | Latency spike, memory exhaustion, queue backlog, resource contention. |
| **Configuration Error** | CE | System behavior is incorrect due to misconfiguration. | Invalid schema, wrong environment variable, stale cache, version mismatch. |

### 2.2 Severity Levels

| Severity | Label | Response Time | Description |
|----------|-------|--------------|-------------|
| SEV-1 | Critical | Immediate (< 15 min) | System is down or a security incident is active. Data loss is occurring or imminent. |
| SEV-2 | High | Within 1 hour | Major functionality is impaired. Workarounds may exist but are fragile. |
| SEV-3 | Medium | Within 4 hours | Partial degradation. Most functionality works. Impact is contained. |
| SEV-4 | Low | Within 1 business day | Minor issue. No immediate impact on operations. |

---

## 3. Response Procedure Template

Every incident response follows this structure:

### 3.1 Standard Response Flow

```
Detect --> Assess --> Contain --> Diagnose --> Resolve --> Verify --> Document
```

1. **Detect:** How was the incident identified? (Alert, user report, monitoring, scheduled check.)
2. **Assess:** What is the severity? What is affected? What is the blast radius?
3. **Contain:** Stop the bleeding. Prevent further damage. Isolate the affected component.
4. **Diagnose:** Identify the root cause. Gather evidence. Check logs, metrics, traces.
5. **Resolve:** Apply the fix. Execute the recovery procedure.
6. **Verify:** Confirm the fix works. Run health checks. Validate contracts.
7. **Document:** Record what happened, what was done, what was learned.

### 3.2 Response Procedure Format

Each specific procedure in this runbook follows this format:

```
## PROC-{category}-{number}: {Title}

**Category:** {Category code}
**Severity:** {Typical severity}
**Symptoms:** What does this look like? How is it detected?
**Likely Causes:** What usually causes this?
**Immediate Actions:** What to do right now to contain the impact.
**Diagnostic Steps:** How to identify the root cause.
**Resolution Steps:** How to fix it.
**Verification Steps:** How to confirm the fix worked.
**Escalation Trigger:** When to escalate instead of continuing diagnosis.
**Post-Incident:** What to record and review after resolution.
```

---

## 4. Common Failure Modes and Recovery Procedures

### PROC-AF-001: Agent Timeout

**Category:** AF (Agent Failure)
**Severity:** SEV-3 (typically) / SEV-2 (if critical agent)

**Symptoms:**
- Agent execution exceeds its defined timeout.
- Agent status shows "Running" beyond expected duration.
- No output produced within expected timeframe.

**Likely Causes:**
- Downstream skill is blocking (waiting on external system).
- Input data is larger than expected.
- Resource contention (CPU, memory, I/O).
- Deadlock in multi-step execution.

**Immediate Actions:**
1. Check agent status and current step.
2. If the agent is blocking on an external call, check that system's health.
3. If the agent is consuming excessive resources, consider suspension.

**Diagnostic Steps:**
1. Review agent logs for the last successful step.
2. Check skill invocation logs for the blocking step.
3. Review resource metrics (CPU, memory, I/O) for the agent's execution context.
4. Check if the input data exceeds expected bounds.

**Resolution Steps:**
1. If external system is down: suspend agent, wait for system recovery, resume.
2. If input data is too large: terminate agent, adjust input constraints, re-trigger.
3. If resource contention: terminate agent, free resources, re-trigger.
4. If deadlock: terminate agent, review step ordering, fix and re-deploy.

**Verification Steps:**
1. Re-trigger the agent with the same inputs (or corrected inputs).
2. Verify completion within the defined timeout.
3. Verify output correctness.

**Escalation Trigger:** Escalate to SEV-2 if the agent is critical-path for a workflow with SLO commitments. Escalate to security if the timeout is caused by unexpected external calls.

---

### PROC-WF-001: Workflow Contract Violation

**Category:** WF (Workflow Failure)
**Severity:** SEV-2

**Symptoms:**
- Workflow reports contract violation (pre-condition, post-condition, or invariant).
- Workflow halts mid-execution with contract error.

**Likely Causes:**
- Input data does not meet pre-conditions (upstream failure).
- A step produced output that violates an invariant (step bug).
- Environmental change between workflow steps (configuration drift).

**Immediate Actions:**
1. Record the violated contract and the step where it was detected.
2. Preserve workflow state for diagnosis (do not auto-cleanup).
3. If the workflow has side effects, assess whether rollback is needed.

**Diagnostic Steps:**
1. Identify which contract was violated (pre, post, invariant).
2. Compare expected contract values with actual values.
3. Trace back to the step that produced the violating state.
4. Check if the issue is data-specific or systemic.

**Resolution Steps:**
1. If data-specific: correct input data, re-trigger workflow.
2. If step bug: fix the step implementation, re-deploy, re-trigger.
3. If environmental: fix configuration, verify environment, re-trigger.
4. If contract is wrong: update contract (requires review), re-trigger.

**Verification Steps:**
1. Re-trigger workflow with corrected state.
2. Verify all contracts pass.
3. Verify final output correctness.

**Escalation Trigger:** Escalate if the contract violation involves data integrity or security boundaries.

---

### PROC-SI-001: Potential Secret Exposure

**Category:** SI (Security Incident)
**Severity:** SEV-1

**Symptoms:**
- Secret scanning detects credentials in code, logs, or artifacts.
- Alert from secret management system.
- Unexpected authentication success from unknown source.

**Immediate Actions:**
1. **Rotate the exposed credential immediately.** Do not wait for diagnosis.
2. Revoke the old credential.
3. Check access logs for unauthorized usage during the exposure window.
4. Notify the security contact.

**Diagnostic Steps:**
1. Determine how the secret was exposed (code commit, log output, artifact generation).
2. Determine the exposure window (when was it exposed, when was it detected).
3. Review access logs for the compromised credential.
4. Assess whether any unauthorized actions were taken.

**Resolution Steps:**
1. Credential already rotated (immediate action).
2. Fix the exposure vector (remove from code, redact from logs, secure artifact generation).
3. Add prevention controls (pre-commit hooks, log redaction, secret scanning).
4. If unauthorized access occurred: follow full security incident process in `INCIDENT_RESPONSE.md`.

**Verification Steps:**
1. Verify old credential is revoked and non-functional.
2. Verify new credential works for legitimate use cases.
3. Verify exposure vector is closed.
4. Run secret scan to confirm no other exposures.

**Escalation Trigger:** Always SEV-1. Always notify security contact. If unauthorized access confirmed, escalate to external incident response.

---

### PROC-CE-001: Configuration Mismatch

**Category:** CE (Configuration Error)
**Severity:** SEV-3

**Symptoms:**
- System behavior does not match expected behavior.
- Schema validation passes but runtime behavior is wrong.
- Different environments behave differently for the same operation.

**Immediate Actions:**
1. Identify which configuration is suspect.
2. Compare configuration across environments.
3. If the misconfiguration is causing data corruption, stop affected operations.

**Diagnostic Steps:**
1. Diff current configuration against last known good configuration.
2. Check deployment logs for recent configuration changes.
3. Validate configuration against schema.
4. Test specific configuration values in isolation.

**Resolution Steps:**
1. Restore correct configuration.
2. If configuration was changed deliberately: determine if the change was correct and the system needs updating, or if the change was wrong.
3. Re-deploy affected components with correct configuration.

**Verification Steps:**
1. Run wiring audit for affected components.
2. Verify expected behavior is restored.
3. Run integration tests for affected flows.

**Escalation Trigger:** Escalate if the misconfiguration caused data processing with wrong parameters (potential data integrity issue).

---

## 5. Escalation Paths

| From | To | When | Channel |
|------|----|------|---------|
| On-call operator | Core maintainer | SEV-1 or SEV-2 not resolved within response time. | Direct page. |
| Core maintainer | Security lead | Any security incident. Any potential data breach. | Direct page + secure channel. |
| Security lead | External response | Confirmed breach. Legal or regulatory implications. | Per incident response plan. |
| Any responder | Domain expert | Incident involves a subsystem the responder is not familiar with. | Team channel. |

---

## 6. Post-Incident Requirements

Every SEV-1 and SEV-2 incident must produce:

1. **Incident report:** What happened, when, impact, resolution, timeline.
2. **Root cause analysis:** Why it happened. Proximate and contributing causes.
3. **Action items:** What will be done to prevent recurrence. Each action item must have an owner and a deadline.
4. **Risk register update:** If the incident reveals a new risk, add it to `RISK_REGISTER.md`.
5. **Runbook update:** If the incident required procedures not in this runbook, add them.

---

## 7. How to Update This Document

1. **Adding a procedure:** Submit a PR with the procedure following the format in Section 3.2. Every procedure must have all required sections.
2. **Updating a procedure:** Based on post-incident learnings or proactive review. Document what changed and why.
3. **Removing a procedure:** Only if the failure mode is no longer possible. Document rationale.
4. **Review cadence:** This runbook must be reviewed quarterly and after every SEV-1 incident.

---

## 8. Minimum Standards

- Every known failure mode must have a documented procedure.
- Procedures must be actionable by an operator with basic ProjectOS knowledge.
- Escalation paths must be defined and tested (tabletop exercises at least annually).
- Post-incident documentation is mandatory for SEV-1 and SEV-2.
- This runbook must be accessible to all operators at all times (not gated behind systems that might be down during the incident).
- Procedures must not assume access to systems that may be affected by the incident.
