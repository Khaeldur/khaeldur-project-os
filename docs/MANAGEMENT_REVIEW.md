# Management Review

**Document ID:** MGMT-001
**Version:** 1.0.0
**Status:** Draft
**Owner:** AI Governance Lead
**Last Reviewed:** 2026-03-12
**Next Review:** 2026-06-12
**Structured for:** Audit-friendly management review process

---

## 1. Purpose

This document defines the Management Review process for ProjectOS. It establishes the review cadence, required inputs, expected outputs, attendee requirements, and record-keeping standards. Management Reviews are the senior governance mechanism ensuring the AI Management System remains suitable, adequate, effective, and aligned with organizational objectives.

---

## 2. Scope

Management Reviews cover the entire ProjectOS governance framework:

| Area | What Is Reviewed |
|------|-----------------|
| AI Management System effectiveness | Are policies being followed? Are they achieving their objectives? |
| Risk landscape | How has the risk profile changed? Are treatments effective? |
| Control performance | Are controls operating as designed? Are there gaps? |
| Quality performance | Are quality targets being met? What are the trends? |
| Incident and corrective action status | What incidents occurred? Are corrective actions closing effectively? |
| Audit findings | What did internal audits find? Are nonconformities being addressed? |
| Stakeholder feedback | What are stakeholders saying? Are there unaddressed concerns? |
| Resource adequacy | Are sufficient resources allocated to governance activities? |
| Improvement opportunities | What can be done better? |

---

## 3. Review Cadence

| Review Type | Frequency | Duration | Purpose |
|------------|-----------|----------|---------|
| **Quarterly Management Review** | Every 90 days | 2-3 hours | Comprehensive review of all governance areas; strategic decisions |
| **Monthly Operational Review** | Every 30 days | 1 hour | Focused review of risks, incidents, and corrective actions; tactical decisions |
| **Ad-Hoc Emergency Review** | As needed | 1 hour | Triggered by critical incidents, regulatory changes, or major nonconformities |

### 3.1 Review Schedule

| Quarter | Quarterly Review Date | Monthly Reviews |
|---------|----------------------|-----------------|
| Q1 2026 | 2026-03-15 | 2026-01-15, 2026-02-15 |
| Q2 2026 | 2026-06-15 | 2026-04-15, 2026-05-15 |
| Q3 2026 | 2026-09-15 | 2026-07-15, 2026-08-15 |
| Q4 2026 | 2026-12-15 | 2026-10-15, 2026-11-15 |

---

## 4. Attendees

### 4.1 Required Attendees

| Role | Responsibility in Review | Quarterly | Monthly |
|------|-------------------------|:---------:|:-------:|
| **AI Governance Lead** | Chairs the review; presents AIMS status; drives decisions | Required | Required |
| **AI Risk Officer** | Presents risk register status, treatment progress, new risks | Required | Required |
| **AI Ethics Reviewer** | Presents impact assessment status, fairness findings | Required | Optional |
| **System Owner(s)** | Present system-specific performance, incidents, changes | Required | As needed |
| **Internal Auditor** | Presents audit findings, nonconformity status | Required | Optional |
| **Project Lead** | Provides resource and priority context; receives action items | Required | Optional |

### 4.2 Optional Attendees

| Role | When Invited |
|------|-------------|
| Data Steward | When data-related risks or incidents are on the agenda |
| Human Oversight Operator | When override patterns or operational concerns are discussed |
| External stakeholders | When external input is needed for specific decisions |

### 4.3 Quorum

A quarterly management review requires at minimum:
- AI Governance Lead (chair)
- AI Risk Officer
- At least one System Owner
- Project Lead or delegate with decision authority

If quorum cannot be met, the review must be rescheduled within 10 business days.

---

## 5. Review Inputs

### 5.1 Quarterly Review Inputs

Each quarterly review must receive the following inputs. The responsible party prepares and distributes materials at least 5 business days before the review.

| Input | Description | Prepared By | Distributed By |
|-------|-------------|-------------|----------------|
| **AIMS Status Report** | Summary of AI Management System health, policy changes, and maturity progress | AI Governance Lead | AI Governance Lead |
| **Risk Register Summary** | Current risk profile, new risks, closed risks, treatment status, residual risk changes | AI Risk Officer | AI Risk Officer |
| **Impact Assessment Summary** | Status of all active impact assessments, new assessments completed, findings | AI Ethics Reviewer | AI Ethics Reviewer |
| **Control Performance Report** | Control implementation status, effectiveness findings, gap analysis | AI Governance Lead | AI Governance Lead |
| **Quality Dashboard** | Quality metrics against targets, trends, shortfalls | System Owner | AI Governance Lead |
| **Incident Summary** | Incidents since last review, root causes, impacts, resolution status | AI Risk Officer | AI Risk Officer |
| **Corrective Action Status** | Open corrective actions, overdue items, closed items, effectiveness verification | AI Governance Lead | AI Governance Lead |
| **Audit Findings** | Internal audit results, nonconformities, observations, follow-up status | Internal Auditor | Internal Auditor |
| **Previous Review Actions** | Status of action items from the previous management review | AI Governance Lead | AI Governance Lead |
| **External Changes** | Regulatory updates, industry incidents, standard revisions, technology changes | AI Governance Lead | AI Governance Lead |
| **Stakeholder Feedback** | Feedback received from stakeholders since last review | AI Ethics Reviewer | AI Governance Lead |
| **Resource Status** | Current resource allocation, budget utilization, resource requests | Project Lead | Project Lead |

### 5.2 Monthly Review Inputs

| Input | Description | Prepared By |
|-------|-------------|-------------|
| Risk Register Update | Changes since last monthly review | AI Risk Officer |
| Incident Update | New incidents and resolution progress | AI Risk Officer |
| Corrective Action Update | Status changes, new actions, overdue items | AI Governance Lead |
| Operational Metrics | Key operational metrics summary | System Owner |

---

## 6. Review Outputs

### 6.1 Decision Categories

Management Reviews produce outputs in the following categories:

| Category | Description | Examples |
|----------|-------------|----------|
| **Improvement Actions** | Specific actions to improve the AIMS, controls, or processes | "Implement automated drift detection by Q2", "Revise the impact assessment template to include environmental factors" |
| **Resource Decisions** | Allocation or reallocation of people, budget, or tools | "Assign additional 20% capacity to control implementation", "Approve budget for red-team testing tools" |
| **Policy Changes** | Modifications to governance policies or procedures | "Update prohibited use list to include X", "Revise risk tolerance thresholds" |
| **Risk Decisions** | Acceptance, escalation, or treatment changes for specific risks | "Accept residual risk for AIR-0004 at current level", "Escalate AIR-0003 treatment priority" |
| **Strategic Direction** | Changes to governance strategy or maturity roadmap | "Accelerate ISO-Aligned target to Q2", "Deprioritize ISO 27001 alignment in favor of 42001" |

### 6.2 Action Item Format

Every action item from a management review must be recorded with:

| Field | Description |
|-------|-------------|
| Action ID | Unique identifier (format: MR-YYYY-QN-XXX) |
| Action description | Clear, specific description of what needs to be done |
| Category | From the decision categories above |
| Owner | Person accountable for completing the action |
| Due date | Target completion date |
| Priority | Critical / High / Medium / Low |
| Status | Open / In Progress / Completed / Overdue / Cancelled |
| Completion evidence | What demonstrates the action is complete |
| Verification | How effectiveness will be confirmed |

---

## 7. Review Agenda Template

### 7.1 Quarterly Management Review Agenda

| # | Agenda Item | Duration | Lead | Input Documents |
|:-:|------------|:--------:|------|-----------------|
| 1 | Opening and quorum confirmation | 5 min | AI Governance Lead | Attendance record |
| 2 | Review of previous action items | 15 min | AI Governance Lead | Previous review actions |
| 3 | AIMS status and maturity progress | 15 min | AI Governance Lead | AIMS Status Report |
| 4 | Risk register review | 20 min | AI Risk Officer | Risk Register Summary |
| 5 | Incident and corrective action review | 15 min | AI Risk Officer / AI Governance Lead | Incident Summary, CA Status |
| 6 | Control performance and evidence status | 15 min | AI Governance Lead | Control Performance Report |
| 7 | Quality performance review | 15 min | System Owner | Quality Dashboard |
| 8 | Audit findings and nonconformities | 10 min | Internal Auditor | Audit Findings |
| 9 | Impact assessment updates | 10 min | AI Ethics Reviewer | Impact Assessment Summary |
| 10 | External changes and stakeholder feedback | 10 min | AI Governance Lead | External Changes, Feedback |
| 11 | Resource review and requests | 10 min | Project Lead | Resource Status |
| 12 | Decisions, action items, and next steps | 15 min | AI Governance Lead | -- |
| 13 | Closing | 5 min | AI Governance Lead | -- |

### 7.2 Monthly Operational Review Agenda

| # | Agenda Item | Duration | Lead |
|:-:|------------|:--------:|------|
| 1 | Opening | 5 min | AI Governance Lead |
| 2 | Previous action item status | 10 min | AI Governance Lead |
| 3 | Risk register changes | 15 min | AI Risk Officer |
| 4 | Incident and corrective action update | 15 min | AI Risk Officer / AI Governance Lead |
| 5 | Operational metrics review | 10 min | System Owner |
| 6 | Decisions and action items | 5 min | AI Governance Lead |

---

## 8. Record Requirements

### 8.1 Meeting Minutes

Every management review must produce documented minutes containing:

| Element | Description |
|---------|-------------|
| Review date and type | When and what type of review was conducted |
| Attendees | Names and roles of all participants |
| Quorum confirmation | Confirmation that quorum requirements were met |
| Agenda items covered | Each agenda item with summary of discussion |
| Inputs reviewed | List of input documents reviewed |
| Decisions made | All decisions with rationale |
| Action items | Complete action item records per the format in Section 6.2 |
| Risks escalated | Any risks escalated to higher authority |
| Next review date | Scheduled date of next review |

### 8.2 Record Storage and Retention

| Requirement | Detail |
|-------------|--------|
| Storage location | ProjectOS docs repository under /docs/reviews/ |
| File naming | MR-YYYY-MM-DD-[quarterly/monthly/adhoc].md |
| Access control | AI Governance Lead, all required attendees |
| Retention period | 5 years from review date |
| Version control | Tracked in repository version control |

### 8.3 Distribution

- Minutes distributed to all attendees within 3 business days of the review.
- Action items communicated to action owners within 1 business day.
- Summary shared with broader team if significant policy changes were decided.

---

## 9. Effectiveness Criteria

The management review process itself is measured for effectiveness:

| Metric | Target | Measurement |
|--------|--------|-------------|
| Review completion rate | 100% of scheduled reviews held | Calendar tracking |
| Quorum achievement rate | 100% of reviews meet quorum | Attendance records |
| Action item closure rate | >= 90% of actions closed by due date | Action item tracking |
| Input preparation timeliness | 100% of inputs distributed 5+ days before review | Distribution timestamps |
| Minutes distribution timeliness | 100% distributed within 3 business days | Distribution timestamps |
| Decisions per review | >= 3 substantive decisions per quarterly review | Minutes analysis |

---

## 10. Update Rules

| Rule | Detail |
|------|--------|
| **Review cadence** | This document reviewed semi-annually; process improvements incorporated after each quarterly review cycle |
| **Change authority** | AI Governance Lead approves changes to the review process |
| **Version control** | All changes tracked with date, author, and rationale |
| **Notification** | All required attendees notified of process changes within 5 business days |

---

## 11. Minimum Standards

| Standard | Requirement |
|----------|------------|
| Quarterly management reviews must occur at least 4 times per year | No skipped quarterly reviews |
| All required inputs must be prepared and distributed before the review | No unprepared reviews |
| Meeting minutes must be produced for every review | No undocumented reviews |
| All action items must have owners and due dates | No orphaned actions |
| Overdue action items must be escalated in the next review | No silently overdue actions |
| Review effectiveness metrics must be tracked | No unmeasured review process |

---

## 12. Related Documents

- [AI Management System](AI_MANAGEMENT_SYSTEM.md)
- [AI Risk Register](AI_RISK_REGISTER.md)
- [Control Catalog](CONTROL_CATALOG.md)
- [Evidence Register](EVIDENCE_REGISTER.md)
- [Quality Model](QUALITY_MODEL.md)
- [Corrective Actions](CORRECTIVE_ACTIONS.md)
- [ISO Alignment Matrix](ISO_ALIGNMENT_MATRIX.md)

---

*This management review process is structured for audit-friendly governance. It is designed for alignment with management review requirements found in ISO/IEC 42001:2023 and ISO/IEC 27001:2022. ProjectOS does not claim ISO certification.*
