# Incident Response

> ProjectOS Singular Universal Core Framework -- Incident Response Document

## Purpose

This document defines the incident response process for the ProjectOS ecosystem. It establishes severity levels, containment procedures, rollback paths, postmortem workflows, and evidence preservation requirements. Every security event, service disruption, or integrity violation that exceeds normal operational handling follows the process defined here.

An incident is any event that compromises or threatens the confidentiality, integrity, availability, or safety of the system, its data, or its users.

---

## Required Sections

Every revision of this document must contain:

1. Severity Levels (P1-P4)
2. Incident Lifecycle
3. Containment Procedures
4. Rollback Paths
5. Postmortem Workflow
6. Evidence Preservation
7. Communication Plan
8. Incident Response Roles

---

## How to Update This Document

1. Propose changes via pull request with the label `incident-response`.
2. Changes to severity definitions or containment procedures require security-designated reviewer approval.
3. Every postmortem should evaluate whether this document needs updating.
4. Incident response procedure changes must be tested through tabletop exercise within 30 days of merge.

**Last Reviewed:** 2026-03-12
**Revision:** 1.0

---

## Minimum Standards

- Every incident must be classified with a severity level (P1-P4).
- Every P1 and P2 incident must have a postmortem completed within 5 business days.
- Evidence must be preserved before any containment or remediation action.
- Containment procedures must be executable by a single authorized operator.
- Rollback paths must be tested at least quarterly.

---

## 1. Severity Levels

| Severity | Name | Definition | Examples | Response Time | Update Cadence |
|----------|------|------------|----------|---------------|----------------|
| P1 | Critical | Active exploitation, data breach in progress, complete service outage, safety-critical failure | Active data exfiltration, production database compromised, all services down, rogue agent with production access | < 15 minutes to engage | Every 30 minutes |
| P2 | High | Significant security vulnerability being actively exploited, major service degradation, integrity violation detected | Leaked production secret, partial service outage, audit log tampering detected, critical CVE in production | < 1 hour to engage | Every 2 hours |
| P3 | Medium | Security vulnerability identified but not yet exploited, minor service degradation, policy violation detected | High-severity CVE identified, non-critical config drift, unauthorized access attempt blocked, agent permission violation | < 4 hours to engage | Daily |
| P4 | Low | Minor security finding, informational event, process deviation | Low-severity vulnerability, scanning gap detected, documentation out of date, minor policy deviation | < 24 hours to engage | As needed |

### Severity Escalation

| Condition | Action |
|-----------|--------|
| P2 not contained within 4 hours | Escalate to P1 |
| P3 with confirmed exploitation | Escalate to P1 or P2 |
| P4 with expanding scope | Escalate to P3 |
| Any incident with data exfiltration evidence | Escalate to P1 |
| Any incident affecting multiple environments | Escalate by one level |

---

## 2. Incident Lifecycle

Every incident follows this lifecycle:

```
Detection --> Triage --> Containment --> Investigation --> Remediation --> Recovery --> Postmortem --> Closure
```

### Lifecycle Phase Details

| Phase | Description | Owner | Output |
|-------|-------------|-------|--------|
| Detection | Incident identified through monitoring, alert, report, or scanning | Any team member, monitoring system | Incident ticket created |
| Triage | Severity assigned, incident commander designated, response team assembled | Incident Commander | Severity classification, initial assessment |
| Containment | Immediate actions to limit damage and prevent spread | Incident Commander + Response Team | Containment actions logged, damage limited |
| Investigation | Root cause analysis, scope determination, impact assessment | Response Team | Investigation findings, timeline |
| Remediation | Fix the root cause, close the vulnerability, patch the system | Engineering Team | Remediation deployed and verified |
| Recovery | Restore normal operations, verify system integrity | Operations Team | System restored, integrity verified |
| Postmortem | Analyze what happened, what worked, what failed, and what to improve | Incident Commander + Response Team | Postmortem document |
| Closure | Incident formally closed, all action items tracked | Incident Commander | Incident closed, action items in backlog |

---

## 3. Containment Procedures

Containment stops the bleeding. It limits the impact of the incident without necessarily fixing the root cause.

### Containment Actions by Incident Type

| Incident Type | Containment Actions | Authorization Required |
|--------------|--------------------|-----------------------|
| **Active Data Breach** | Isolate affected systems, revoke compromised credentials, block exfiltration paths, enable enhanced logging | Any operator (O-01+), notify security operator |
| **Compromised Credentials** | Rotate affected secrets, revoke all sessions for affected identity, enable enhanced monitoring | Any operator (O-01+) |
| **Rogue Agent** | Suspend agent, revoke all agent grants, halt associated workflows, isolate agent runtime | Any operator (O-01+) |
| **Service Outage** | Activate failover, redirect traffic, scale alternative capacity | Operator (O-01+) |
| **Supply Chain Compromise** | Freeze affected dependency, rollback to last known-good version, block pipeline | Any operator (O-01+), notify security operator |
| **Configuration Tampering** | Revert to last known-good configuration, restrict config change access | Senior operator (O-02+) |
| **Audit Log Integrity Violation** | Preserve current logs, switch to backup log pipeline, restrict log access | Security operator (O-03) |

### Containment Principles

1. **Contain first, investigate second.** Stop the damage before understanding the full scope.
2. **Preserve evidence before containment.** Capture system state (snapshots, logs, memory dumps) before taking containment actions where feasible without delaying critical containment.
3. **Containment actions are reversible where possible.** Prefer isolation over destruction.
4. **Document every containment action.** Every action taken is logged with timestamp, actor, and justification.
5. **Containment does not require full understanding.** Act on partial information to limit damage.

### Emergency Containment (P1)

For P1 incidents, the following emergency containment actions are pre-authorized:

| Action | Pre-Authorized | Post-Action Requirement |
|--------|---------------|------------------------|
| Revoke specific credentials | Yes | Log and notify within 30 minutes |
| Isolate specific service from network | Yes | Log and notify within 30 minutes |
| Suspend specific agent | Yes | Log and notify within 30 minutes |
| Activate emergency responder role | Yes (self-activation) | Mandatory post-incident review |
| Full environment lockdown | Yes for security operators (O-03+) | Log, notify, and review within 4 hours |

---

## 4. Rollback Paths

Rollback paths define how to revert the system to a known-good state when remediation through forward-fixing is not immediately feasible.

### Rollback Capabilities

| Component | Rollback Method | RTO Target | Verification |
|-----------|----------------|------------|--------------|
| Application deployment | Revert to previous container image version | < 15 minutes | Health checks, smoke tests |
| Configuration change | Revert to previous config version in VCS | < 30 minutes | Config diff verification, service health |
| Database migration | Reverse migration script (where available) | < 1 hour | Data integrity checks |
| Infrastructure change | Terraform/IaC revert to previous state | < 1 hour | Infrastructure diff, service health |
| Secret rotation (accidental) | Restore from secret manager version history | < 30 minutes | Service connectivity verification |
| Model deployment | Revert to previous model version | < 30 minutes | Model manifest verification, prediction validation |

### Rollback Testing

| Test Type | Frequency | Scope |
|-----------|-----------|-------|
| Application rollback drill | Monthly | Roll back latest deployment, verify service recovery |
| Database migration rollback test | Per migration | Test reverse migration in staging before production migration |
| Infrastructure rollback test | Quarterly | Revert infrastructure change in staging, verify state |
| Full environment recovery | Semi-annually | Full environment rebuild from backup/IaC |

### Rollback Decision Tree

```
Incident Detected
  |
  +--> Is forward-fix available within containment SLA?
  |      |
  |      +--> Yes --> Apply forward-fix
  |      |
  |      +--> No --> Is rollback safe (no data loss, no schema conflict)?
  |               |
  |               +--> Yes --> Execute rollback
  |               |
  |               +--> No --> Implement workaround + plan forward-fix
```

---

## 5. Postmortem Workflow

Every P1 and P2 incident requires a postmortem. P3 incidents require a postmortem if they reveal systemic issues.

### Postmortem Template

| Section | Content |
|---------|---------|
| **Incident Summary** | One-paragraph description of what happened |
| **Severity** | P1/P2/P3/P4 |
| **Impact** | Users affected, data exposed, service downtime, financial impact |
| **Timeline** | Chronological sequence of events from detection to closure |
| **Root Cause** | Technical root cause analysis |
| **Contributing Factors** | Process, tooling, or human factors that contributed |
| **What Went Well** | Response actions that were effective |
| **What Could Be Improved** | Response actions that were slow, missing, or ineffective |
| **Action Items** | Specific, assigned, time-bounded improvements |
| **Detection Gap Analysis** | Could this have been detected earlier? How? |
| **Prevention Analysis** | Could this have been prevented? What controls were missing? |

### Postmortem Principles

1. **Blameless.** Postmortems focus on systems and processes, not individuals.
2. **Thorough.** Every contributing factor is identified, not just the triggering event.
3. **Actionable.** Every postmortem produces specific, assigned action items with deadlines.
4. **Shared.** Postmortems are shared with the broader team for organizational learning.
5. **Tracked.** Action items from postmortems are tracked in the project backlog with the label `postmortem-action`.

### Postmortem Timeline

| Action | Deadline |
|--------|----------|
| Postmortem document draft | 3 business days after incident closure |
| Postmortem review meeting | 5 business days after incident closure |
| Action items created and assigned | Same day as review meeting |
| Action items completed | Per individual deadlines (default: 30 days) |

---

## 6. Evidence Preservation

Evidence preservation ensures that information needed for investigation, compliance, and potential legal proceedings is captured and protected.

### Evidence Types

| Evidence Type | Examples | Preservation Method |
|---------------|----------|-------------------|
| System logs | Application logs, access logs, error logs | Export to tamper-evident storage, timestamp verification |
| Network captures | Packet captures, flow logs, DNS logs | Capture to isolated storage, hash for integrity |
| System state | Memory dumps, process listings, file system snapshots | Snapshot to isolated storage, hash for integrity |
| Configuration state | Running configuration at time of incident | Export and hash |
| Credentials state | Active sessions, token listings, permission state | Export (not credential values) and hash |
| Communication records | Alert notifications, response team communications | Archive to incident record |
| Agent state | Agent context, tool call history, workflow state | Export to incident storage before agent suspension |

### Evidence Preservation Rules

1. **Preserve before remediate.** Evidence capture precedes containment and remediation actions (unless delay would cause greater harm).
2. **Chain of custody.** Every evidence item is logged with: what was captured, who captured it, when, and how.
3. **Tamper-evident storage.** Evidence is stored in append-only or integrity-verified storage.
4. **Retention.** Incident evidence is retained for a minimum of 1 year (or longer if required by applicable policy or active investigation).
5. **Access restriction.** Incident evidence is accessible only to the incident response team and security/compliance roles.

---

## 7. Communication Plan

### Internal Communication

| Audience | Channel | Content | Timing |
|----------|---------|---------|--------|
| Incident Response Team | Dedicated incident channel | Full technical details | Immediate on incident declaration |
| Engineering Team | Team channel | Summary, impact, action items | Within 1 hour (P1/P2) |
| Leadership | Direct notification | Business impact summary | Within 2 hours (P1), 4 hours (P2) |
| All Staff | Company-wide channel | Summary (no sensitive details) | After containment (P1/P2) |

### External Communication (if required)

| Audience | Channel | Content | Timing |
|----------|---------|---------|--------|
| Affected Users | Email, status page | Impact description, remediation steps, timeline | Within 24 hours of confirmed data impact |
| Regulators (if required) | Per regulatory requirement | Formal notification per applicable requirements | Per regulatory timeline |
| Partners/Vendors | Direct contact | Relevant impact and mitigation information | As needed |

---

## 8. Incident Response Roles

| Role | Responsibilities | Assigned To |
|------|-----------------|-------------|
| Incident Commander | Owns the incident. Coordinates response, makes decisions, manages communication. | On-call operator (O-01+), escalates to security operator for security incidents |
| Technical Lead | Leads technical investigation and remediation. | Senior engineer or domain expert |
| Communications Lead | Manages internal and external communications. | Designated communicator or incident commander |
| Evidence Custodian | Manages evidence preservation and chain of custody. | Security operator (O-03) or designated team member |
| Scribe | Documents the timeline, decisions, and actions in real-time. | Any available team member |

---

## Cross-References

| Document | Relationship |
|----------|-------------|
| SECURITY_ARCHITECTURE.md | Assets and zones that define incident scope |
| THREAT_MODEL.md | Threats that materialize as incidents |
| MISUSE_MODEL.md | Misuse scenarios that trigger incidents |
| ACCESS_CONTROL.md | Emergency lockout procedures for containment |
| SECRETS_POLICY.md | Secret leak incident response |
| INTEGRITY_POLICY.md | Integrity violation incident response |
| VULNERABILITY_MANAGEMENT.md | Exploited vulnerability incident response |
| SUPPLY_CHAIN_SECURITY.md | Supply chain compromise incident response |

---

*This document defines how ProjectOS responds to incidents. Every security event, service disruption, or integrity violation follows the process defined here.*
