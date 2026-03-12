# AI Impact Assessment

**Document ID:** AIIA-001
**Version:** 1.0.0
**Status:** Draft
**Owner:** AI Ethics Reviewer
**Last Reviewed:** 2026-03-12
**Next Review:** 2026-09-12
**Aligned to:** ISO/IEC 42005 principles

---

## 1. Purpose

This document defines the AI Impact Assessment methodology for ProjectOS. It establishes a structured process for evaluating the potential effects of AI systems on individuals, groups, organizations, and society. This methodology is aligned to the principles of ISO/IEC 42005 and integrates with the AI Management System and AI Risk Register.

---

## 2. Scope

An AI Impact Assessment (AIIA) is required for:

| Trigger | Description |
|---------|-------------|
| New AI system development | Any new AI capability being introduced to ProjectOS |
| Significant change to existing AI system | Model replacement, data source change, expanded autonomy level, new use case |
| Periodic reassessment | Annual review of all deployed AI systems |
| Incident-triggered reassessment | When an AI incident reveals previously unidentified impacts |
| Stakeholder concern | When a stakeholder raises a substantive concern about AI impacts |

---

## 3. Impact Assessment Methodology

### 3.1 Process Overview

```
[1. Scoping] --> [2. Stakeholder Identification] --> [3. Impact Identification] --> [4. Impact Analysis]
    --> [5. Risk-Benefit Analysis] --> [6. Mitigation Planning] --> [7. Review & Approval]
    --> [8. Monitoring & Reassessment]
```

### 3.2 Phase Details

#### Phase 1: Scoping

Define the boundaries of the assessment:

| Element | Description |
|---------|-------------|
| AI system name and ID | Unique identification of the system being assessed |
| System purpose | What the AI system is designed to do |
| Operational context | Where and how the system operates |
| Data inputs and outputs | What data flows through the system |
| Decision authority | What decisions the system influences or makes |
| Geographic and demographic scope | Who and where the system affects |
| Assessment boundary | What is included/excluded from this assessment |

#### Phase 2: Stakeholder Identification

Identify all parties affected by the AI system:

| Stakeholder Category | Examples | Relationship to AI System |
|---------------------|----------|--------------------------|
| **Direct users** | Developers, operators, administrators | Interact directly with the AI system |
| **Indirect users** | End users of products built with ProjectOS AI | Affected by AI outputs without direct interaction |
| **Affected individuals** | People whose data is processed, people impacted by AI decisions | Subject to AI system effects |
| **Oversight bodies** | Regulators, auditors, standards bodies | Monitor and evaluate AI system compliance |
| **Organizational stakeholders** | Management, legal, HR, finance | Accountable for organizational impact |
| **Broader society** | Communities, environmental groups, public interest | Affected by systemic and cumulative impacts |

#### Phase 3: Impact Identification

Systematically identify intended and unintended impacts across four categories:

| Impact Category | Intended Impacts | Potential Unintended Impacts |
|----------------|-----------------|------------------------------|
| **Societal** | Increased productivity and innovation; improved software quality | Workforce displacement; concentration of technical capability; erosion of human skills |
| **Individual** | Enhanced developer experience; reduced repetitive work; better decision support | Over-reliance on AI; deskilling; privacy erosion; algorithmic discrimination |
| **Environmental** | Optimized resource usage; reduced waste in development processes | Increased energy consumption from AI compute; electronic waste from infrastructure |
| **Economic** | Cost reduction; faster time to market; competitive advantage | Market concentration; barrier to entry for smaller teams; cost of AI governance compliance |

#### Phase 4: Impact Analysis

Assess each identified impact using the following dimensions:

| Dimension | Scale | Description |
|-----------|-------|-------------|
| **Severity** | 1 (Minimal) to 5 (Severe) | How significant is the impact if it occurs? |
| **Breadth** | 1 (Individual) to 5 (Society-wide) | How many people or entities are affected? |
| **Reversibility** | 1 (Easily reversible) to 5 (Irreversible) | Can the impact be undone? |
| **Duration** | 1 (Momentary) to 5 (Permanent) | How long does the impact last? |
| **Vulnerability** | 1 (Not vulnerable) to 5 (Highly vulnerable) | Are affected parties in vulnerable positions? |

**Impact Score** = (Severity + Breadth + Reversibility + Duration + Vulnerability) / 5

| Impact Score | Classification | Required Action |
|:------------:|---------------|-----------------|
| 1.0 - 1.9 | Low | Document and monitor |
| 2.0 - 2.9 | Moderate | Implement standard mitigations |
| 3.0 - 3.9 | High | Develop specific mitigation plan, require approval |
| 4.0 - 5.0 | Critical | Executive review required, consider not proceeding |

#### Phase 5: Risk-Benefit Analysis

For each AI system, document:

| Element | Description |
|---------|-------------|
| **Benefits** | Quantified where possible; qualitative otherwise |
| **Risks** | Linked to AI Risk Register entries |
| **Benefit distribution** | Who gains from the AI system? |
| **Risk distribution** | Who bears the risks? Is this equitable? |
| **Alternatives** | What non-AI alternatives exist? What are their trade-offs? |
| **Proportionality** | Are the benefits proportionate to the risks? |
| **Net assessment** | Overall determination of whether to proceed, proceed with conditions, or not proceed |

#### Phase 6: Mitigation Planning

For each identified negative impact:

| Element | Description |
|---------|-------------|
| Mitigation measure | Specific action to reduce or eliminate the impact |
| Measure owner | Person responsible for implementing the mitigation |
| Implementation timeline | When the mitigation will be in place |
| Effectiveness criteria | How to determine if the mitigation is working |
| Monitoring approach | How ongoing effectiveness is tracked |
| Residual impact | Expected impact after mitigation is applied |

#### Phase 7: Review and Approval

| Review Role | Responsibility |
|------------|---------------|
| AI Ethics Reviewer | Reviews assessment completeness and methodology adherence |
| AI Risk Officer | Validates risk scoring alignment with AI Risk Register |
| System Owner | Confirms technical accuracy and feasibility of mitigations |
| AI Governance Lead | Final approval for medium and high-impact systems |
| Management Review | Final approval for critical-impact systems |

#### Phase 8: Monitoring and Reassessment

| Monitoring Activity | Frequency | Responsible |
|--------------------|-----------|-------------|
| Impact indicator tracking | Continuous | System Owner |
| Stakeholder feedback collection | Quarterly | AI Ethics Reviewer |
| Mitigation effectiveness review | Quarterly | Mitigation measure owners |
| Full reassessment | Annually or on significant change | AI Ethics Reviewer |

---

## 4. Monitoring Requirements

### 4.1 Impact Indicators

Each AI system must define measurable indicators for its key impacts:

| Indicator Type | Examples | Measurement Approach |
|---------------|----------|---------------------|
| **Performance indicators** | Accuracy, error rate, response time | Automated monitoring dashboards |
| **Fairness indicators** | Demographic parity, equalized odds | Statistical analysis of outputs by group |
| **User experience indicators** | Satisfaction scores, override frequency, support requests | Surveys, operational logs |
| **Safety indicators** | Incident count, near-miss count, override frequency | Incident management system |
| **Environmental indicators** | Compute resource usage, energy consumption | Infrastructure monitoring |

### 4.2 Escalation Triggers

| Trigger | Action |
|---------|--------|
| Impact indicator exceeds defined threshold | Notify System Owner, initiate investigation |
| New unintended impact identified | Add to assessment, notify AI Ethics Reviewer |
| Stakeholder complaint received | Document, investigate, update assessment if warranted |
| Regulatory change affecting impact category | Reassess against new requirements |

---

## 5. Starter Impact Assessment Template

### Assessment Header

| Field | Value |
|-------|-------|
| **Assessment ID** | AIIA-[SYSTEM]-[YEAR]-[SEQ] |
| **AI System Name** | [Name] |
| **AI System ID** | [ID from system registry] |
| **Assessment Date** | [YYYY-MM-DD] |
| **Assessor** | [Name and role] |
| **Assessment Type** | Initial / Change / Periodic / Incident-triggered |
| **System Purpose** | [Brief description of what the AI system does] |
| **Operational Context** | [Where and how the system operates] |
| **Autonomy Level** | Assistive / Augmentative / Automated / Autonomous |

### Stakeholder Register

| Stakeholder Group | Relationship | Key Concerns | Engagement Method |
|-------------------|-------------|-------------|-------------------|
| [Group name] | Direct user / Indirect user / Affected / Oversight | [Primary concerns] | [How they are consulted] |
| | | | |
| | | | |

### Impact Analysis Table

| Impact ID | Category | Description | Intended? | Severity | Breadth | Reversibility | Duration | Vulnerability | Score | Classification |
|-----------|----------|-------------|:---------:|:--------:|:-------:|:-------------:|:--------:|:-------------:|:-----:|---------------|
| IMP-001 | [Category] | [Description] | Yes/No | [1-5] | [1-5] | [1-5] | [1-5] | [1-5] | [Avg] | [Level] |
| IMP-002 | | | | | | | | | | |
| IMP-003 | | | | | | | | | | |

### Risk-Benefit Summary

| Benefits | Risks | Net Assessment |
|----------|-------|---------------|
| [Benefit 1] | [Risk 1] | |
| [Benefit 2] | [Risk 2] | |
| | | **Proceed / Proceed with conditions / Do not proceed** |

### Mitigation Register

| Impact ID | Mitigation Measure | Owner | Timeline | Effectiveness Criteria | Residual Impact |
|-----------|-------------------|-------|----------|----------------------|----------------|
| IMP-001 | [Measure] | [Owner] | [Date] | [Criteria] | [Score] |
| | | | | | |

### Approval Record

| Role | Name | Decision | Date | Conditions |
|------|------|----------|------|-----------|
| AI Ethics Reviewer | | Approve / Reject / Conditional | | |
| AI Risk Officer | | Approve / Reject / Conditional | | |
| AI Governance Lead | | Approve / Reject / Conditional | | |

---

## 6. Update Rules

| Rule | Detail |
|------|--------|
| **Review cadence** | Annually for all assessments; on significant change; on incident |
| **Change authority** | AI Ethics Reviewer maintains assessments; critical-impact changes require AI Governance Lead approval |
| **Version control** | All assessment versions tracked; previous versions retained for audit trail |
| **Notification** | Stakeholders notified of material changes to assessments affecting them |
| **Archival** | Completed assessments retained for 5 years after AI system retirement |

---

## 7. Minimum Standards

| Standard | Requirement |
|----------|------------|
| Every medium/high-risk AI system must have a completed AIIA before deployment | No unassessed deployments |
| All four impact categories must be evaluated in every assessment | No partial assessments |
| At least three stakeholder groups must be identified per assessment | No narrow stakeholder scope |
| Risk-benefit analysis must address proportionality and equity | No benefit-only justifications |
| Mitigation measures must have owners and timelines | No orphaned mitigations |
| Assessment must be approved by the appropriate authority before deployment | No unapproved deployments |
| Impact indicators must be defined and monitored for all deployed systems | No unmonitored impacts |

---

## 8. Related Documents

- [AI Management System](AI_MANAGEMENT_SYSTEM.md)
- [AI Risk Register](AI_RISK_REGISTER.md)
- [Control Catalog](CONTROL_CATALOG.md)
- [Evidence Register](EVIDENCE_REGISTER.md)
- [Management Review](MANAGEMENT_REVIEW.md)

---

*This document is aligned to the principles of ISO/IEC 42005 (AI Impact Assessment). ProjectOS does not claim ISO certification. This methodology is designed to provide a structured, audit-friendly approach to understanding and managing the impacts of AI systems.*
