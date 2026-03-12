# Corrective Actions

**Document ID:** CAPA-001
**Version:** 1.0.0
**Status:** Draft
**Owner:** AI Governance Lead
**Last Reviewed:** 2026-03-12
**Next Review:** 2026-06-12
**Structured for:** Audit-friendly corrective and preventive action management

---

## 1. Purpose

This document defines the Corrective Action process for ProjectOS. It establishes what triggers a corrective action, root cause analysis requirements, action planning methodology, implementation tracking, verification of effectiveness, and closure criteria. This process is the continual improvement engine of the AI Management System.

---

## 2. Scope

This process applies to all nonconformities, incidents, quality shortfalls, and improvement opportunities identified across the ProjectOS governance framework, including:

| Source | Description |
|--------|-------------|
| AI system incidents | Failures, errors, safety events, or unexpected behaviors in AI systems |
| Audit nonconformities | Findings from internal or external audits that identify non-compliance |
| Risk treatment failures | Controls that fail to adequately reduce risk as intended |
| Quality target misses | Quality metrics that fall below defined targets |
| Management review actions | Improvement actions identified during management reviews |
| Stakeholder complaints | Substantive concerns raised by stakeholders about AI system impacts |
| Monitoring alerts | Persistent or repeated threshold breaches in operational monitoring |
| Near-miss events | Events that could have resulted in an incident but did not |

---

## 3. What Triggers a Corrective Action

### 3.1 Mandatory Triggers

The following events **must** result in a corrective action being opened:

| Trigger | Severity | Response Time |
|---------|----------|--------------|
| **Critical AI incident** (safety event, data breach, regulatory violation) | Critical | Corrective action opened within 24 hours |
| **Major audit nonconformity** (systemic failure of a control or process) | High | Corrective action opened within 5 business days |
| **Extreme risk materialization** (risk score 16-25 event occurs) | Critical | Corrective action opened within 24 hours |
| **Repeated control failure** (same control fails 3+ times in a quarter) | High | Corrective action opened within 5 business days |
| **Quality target miss for 2+ consecutive periods** | Medium | Corrective action opened within 10 business days |
| **Human oversight override pattern** (3+ overrides in 30 days for same AI system) | Medium | Corrective action opened within 10 business days |

### 3.2 Discretionary Triggers

The following events **may** result in a corrective action at the discretion of the AI Governance Lead:

| Trigger | Consideration |
|---------|--------------|
| Minor audit observations | Open if pattern emerges or if easy to address |
| Single quality target miss | Open if miss is significant or if root cause is unclear |
| Near-miss events | Open if the near-miss reveals a systemic weakness |
| Stakeholder feedback | Open if feedback identifies a genuine governance gap |
| External incident (industry) | Open if the external incident is relevant to ProjectOS AI systems |
| Improvement suggestion | Open if the suggestion has clear governance value |

---

## 4. Corrective Action Process

### 4.1 Process Flow

```
[1. Identification & Logging] --> [2. Initial Assessment] --> [3. Root Cause Analysis]
    --> [4. Action Planning] --> [5. Implementation] --> [6. Verification of Effectiveness]
    --> [7. Closure or Escalation]
```

### 4.2 Phase Details

#### Phase 1: Identification and Logging

| Element | Requirement |
|---------|------------|
| CA ID | Unique identifier assigned (format: CA-YYYY-XXXX) |
| Source | What triggered this corrective action (incident, audit, review, etc.) |
| Description | Clear description of the nonconformity or issue |
| Affected area | Which controls, systems, or processes are affected |
| Severity | Critical / High / Medium / Low |
| Date identified | When the issue was first identified |
| Identified by | Who identified the issue |
| Initial owner | Who is initially responsible for driving the corrective action |

#### Phase 2: Initial Assessment

Within 48 hours of logging (24 hours for Critical severity):

| Element | Requirement |
|---------|------------|
| Containment actions | Immediate actions taken to prevent further impact (if applicable) |
| Scope assessment | Full extent of the nonconformity — how widespread is it? |
| Impact assessment | Actual or potential impact on stakeholders, systems, and governance |
| Linked records | References to related incidents, risks, controls, or audit findings |
| Priority assignment | Confirmed priority for root cause analysis and corrective action |

#### Phase 3: Root Cause Analysis

Root cause analysis is required for all Critical and High severity corrective actions. For Medium and Low severity, a simplified analysis is acceptable.

**Required methodology for Critical/High:**

| Method | Description | When to Use |
|--------|-------------|-------------|
| **5 Whys** | Iterative questioning to trace the chain of causation | Default method for most issues; effective for linear cause chains |
| **Fishbone (Ishikawa)** | Categorized cause analysis across people, process, technology, data, environment, management | Complex issues with multiple potential cause categories |
| **Fault Tree Analysis** | Top-down deductive analysis of failure combinations | Technical failures with multiple contributing factors |

**Root cause analysis must document:**

| Element | Description |
|---------|-------------|
| Analysis method used | Which method was applied and why |
| Contributing factors | All factors that contributed to the issue |
| Root cause(s) | The fundamental cause(s) that, if addressed, would prevent recurrence |
| Evidence | Data and facts supporting the root cause determination |
| Analyst | Who conducted the analysis |
| Date completed | When the analysis was finalized |

**Simplified analysis for Medium/Low:**

For Medium and Low severity, a documented statement of the apparent cause with supporting evidence is sufficient, provided it addresses:
- What happened
- Why it happened
- What would prevent recurrence

#### Phase 4: Action Planning

| Element | Requirement |
|---------|------------|
| Corrective actions | Specific actions to address the root cause and prevent recurrence |
| Preventive actions | Actions to prevent similar issues in related areas (where applicable) |
| Action owner | Named individual responsible for each action |
| Target completion date | Realistic date by which each action will be completed |
| Resources required | Budget, tools, personnel needed |
| Success criteria | How completion and effectiveness will be measured |
| Approval | Action plan approved by the appropriate authority based on severity |

**Approval authority for action plans:**

| Severity | Approver |
|----------|---------|
| Critical | AI Governance Lead + Management Review |
| High | AI Governance Lead |
| Medium | AI Risk Officer or relevant control owner |
| Low | Corrective action owner (self-approved with notification) |

#### Phase 5: Implementation

| Element | Requirement |
|---------|------------|
| Progress tracking | Regular status updates (weekly for Critical/High, bi-weekly for Medium/Low) |
| Milestone documentation | Key milestones recorded with dates and evidence |
| Deviation handling | Any deviation from the action plan documented with justification and revised timeline |
| Interim reporting | Status reported in monthly operational reviews |

#### Phase 6: Verification of Effectiveness

This phase is critical and cannot be skipped. Verification confirms that the corrective action actually resolved the root cause and prevented recurrence.

| Element | Requirement |
|---------|------------|
| Verification method | Defined before implementation begins (part of action planning) |
| Verification timing | Conducted after implementation is complete, typically after one review cycle |
| Verification evidence | Documented proof that the corrective action is effective |
| Verification period | Minimum observation period before closure (see below) |
| Verified by | Person conducting verification (should not be the action owner for Critical/High) |

**Minimum verification periods:**

| Severity | Minimum Verification Period |
|----------|---------------------------|
| Critical | 90 days of effective operation |
| High | 60 days of effective operation |
| Medium | 30 days of effective operation |
| Low | Next scheduled review cycle |

#### Phase 7: Closure or Escalation

**Closure criteria — all must be met:**

| Criterion | Description |
|-----------|-------------|
| Root cause addressed | The identified root cause has been corrected |
| Actions completed | All planned corrective and preventive actions are implemented |
| Effectiveness verified | Verification confirms the actions are working |
| Evidence documented | All required evidence is collected and stored |
| No recurrence | The original issue has not recurred during the verification period |
| Stakeholders notified | Affected parties informed of resolution |

**Escalation triggers:**

| Trigger | Escalation Action |
|---------|-------------------|
| Action overdue by > 15 business days | Escalate to AI Governance Lead |
| Root cause analysis inconclusive after 30 days | Engage additional expertise; escalate to management review |
| Corrective action ineffective (issue recurs) | Reopen with new root cause analysis; escalate severity |
| Resources insufficient to implement actions | Escalate to Project Lead for resource decision |

---

## 5. Starter Corrective Action Log

| CA ID | Source | Description | Severity | Root Cause | Status | Owner | Opened | Due Date |
|-------|--------|-------------|----------|-----------|--------|-------|--------|----------|
| CA-2026-0001 | Management Review | Control implementation rate below target (24% vs 80% target) | Medium | Initial framework establishment phase; controls defined but implementation not yet scheduled | Action Planning | AI Governance Lead | 2026-03-12 | 2026-06-12 |
| CA-2026-0002 | Risk Assessment | Three controls have "Not Started" status with no implementation timeline | Medium | Resource prioritization focused on documentation phase; implementation planning deferred | Action Planning | AI Governance Lead | 2026-03-12 | 2026-05-12 |
| CA-2026-0003 | Quality Review | Evidence completeness at 30% (target >= 90%) | Medium | Evidence collection processes not yet established; initial evidence only from document creation | Identification | AI Governance Lead | 2026-03-12 | 2026-06-12 |
| CA-2026-0004 | Gap Analysis | Residual risk acceptance process (RISK-03) not started | High | Acceptance workflow and templates not yet defined; dependency on treatment completion | Root Cause Analysis | AI Risk Officer | 2026-03-12 | 2026-05-12 |
| CA-2026-0005 | Gap Analysis | AI output data loss prevention (SEC-03) not started | High | Technical implementation requires tool selection and architecture decisions | Initial Assessment | System Owner | 2026-03-12 | 2026-06-12 |

---

## 6. Corrective Action Metrics

| Metric | Target | Measurement Frequency |
|--------|--------|----------------------|
| Time from identification to root cause analysis | <= 10 business days (Critical: 5 days) | Per corrective action |
| Time from root cause to action plan approval | <= 5 business days | Per corrective action |
| Action item closure rate (by due date) | >= 90% | Monthly |
| Effectiveness verification completion rate | 100% | Monthly |
| Recurrence rate (same root cause within 12 months) | <= 5% | Quarterly |
| Average time to closure (identification to closure) | <= 90 days for Medium; <= 60 days for High; <= 45 days for Critical | Quarterly |
| Overdue corrective action count | 0 Critical/High overdue; <= 3 Medium/Low overdue | Monthly |

---

## 7. Update Rules

| Rule | Detail |
|------|--------|
| **Review cadence** | Quarterly review of the corrective action process; monthly review of the corrective action log |
| **Change authority** | AI Governance Lead approves changes to the process; action owners maintain their entries |
| **Version control** | All changes tracked with date, author, and change description |
| **Notification** | Action owners notified of assignments within 1 business day; escalations communicated immediately |
| **Log maintenance** | Closed corrective actions archived after verification period; retained for 5 years |

---

## 8. Minimum Standards

| Standard | Requirement |
|----------|------------|
| All mandatory triggers must result in a corrective action | No unaddressed mandatory triggers |
| All Critical and High severity CAs must have formal root cause analysis | No superficial analysis for serious issues |
| All corrective actions must have defined closure criteria | No open-ended actions |
| Effectiveness verification must be completed before closure | No unverified closures |
| Overdue actions must be escalated per defined triggers | No silently overdue actions |
| Corrective action metrics must be reported in management reviews | No unreported CA status |
| Root cause analysis must identify systemic causes, not just symptoms | No symptom-only analysis |

---

## 9. Corrective Action Record Template

For each corrective action, maintain a record with the following structure:

```
## CA-YYYY-XXXX: [Title]

### Identification
- **Source:** [Incident / Audit / Review / Monitoring / Complaint]
- **Description:** [Detailed description of the nonconformity or issue]
- **Affected Area:** [Controls, systems, or processes affected]
- **Severity:** [Critical / High / Medium / Low]
- **Date Identified:** [YYYY-MM-DD]
- **Identified By:** [Name and role]
- **Owner:** [Name and role]

### Initial Assessment
- **Containment Actions:** [Immediate actions taken]
- **Scope:** [How widespread is the issue]
- **Impact:** [Actual or potential impact]
- **Linked Records:** [Incident IDs, risk IDs, control IDs, audit finding IDs]

### Root Cause Analysis
- **Method:** [5 Whys / Fishbone / Fault Tree / Simplified]
- **Contributing Factors:** [List of contributing factors]
- **Root Cause:** [Identified root cause(s)]
- **Evidence:** [Supporting data and facts]
- **Analyst:** [Who conducted the analysis]
- **Date Completed:** [YYYY-MM-DD]

### Action Plan
| Action | Owner | Due Date | Status | Evidence |
|--------|-------|----------|--------|----------|
| [Action 1] | [Owner] | [Date] | [Status] | [Evidence] |
| [Action 2] | [Owner] | [Date] | [Status] | [Evidence] |

- **Approved By:** [Name and role]
- **Approval Date:** [YYYY-MM-DD]

### Verification of Effectiveness
- **Verification Method:** [How effectiveness is confirmed]
- **Verification Period:** [Start date to end date]
- **Verification Evidence:** [What proves the action works]
- **Verified By:** [Name and role]
- **Verification Date:** [YYYY-MM-DD]
- **Result:** [Effective / Ineffective / Partially Effective]

### Closure
- **Closure Date:** [YYYY-MM-DD]
- **Closed By:** [Name and role]
- **Closure Notes:** [Summary of resolution]
- **Lessons Learned:** [What was learned for future prevention]
```

---

## 10. Related Documents

- [AI Management System](AI_MANAGEMENT_SYSTEM.md)
- [AI Risk Register](AI_RISK_REGISTER.md)
- [Control Catalog](CONTROL_CATALOG.md)
- [Evidence Register](EVIDENCE_REGISTER.md)
- [Quality Model](QUALITY_MODEL.md)
- [Management Review](MANAGEMENT_REVIEW.md)
- [ISO Alignment Matrix](ISO_ALIGNMENT_MATRIX.md)

---

*This corrective action process is structured for audit-friendly governance. It is designed for alignment with nonconformity and corrective action requirements found in ISO/IEC 42001:2023 and ISO/IEC 27001:2022. ProjectOS does not claim ISO certification.*
