# ISO Alignment Matrix

**Document ID:** ISAM-001
**Version:** 1.0.0
**Status:** Draft
**Owner:** AI Governance Lead
**Last Reviewed:** 2026-03-12
**Next Review:** 2026-06-12

---

## 1. Purpose

This document serves as the bridge between the ProjectOS framework and internationally recognized ISO standards. It maps ProjectOS components, documents, and tools to specific standard clauses, tracks alignment status, and defines a maturity path toward certification readiness. This matrix enables ProjectOS to demonstrate structured alignment with ISO standards in an audit-friendly manner.

---

## 2. Scope

This matrix covers alignment with the following standards:

| Standard | Title | Relevance to ProjectOS |
|----------|-------|----------------------|
| **ISO/IEC 42001:2023** | Information Technology -- Artificial Intelligence -- Management System | Provides the framework for establishing, implementing, and improving an AI management system |
| **ISO/IEC 23894:2023** | Information Technology -- Artificial Intelligence -- Guidance on AI Risk Management | Guides the identification, assessment, and treatment of AI-specific risks |
| **ISO/IEC 27001:2022** | Information Security, Cybersecurity and Privacy Protection -- Information Security Management Systems | Defines requirements for information security management within AI and broader systems |
| **ISO/IEC 25010:2023** | Systems and Software Engineering -- Systems and Software Quality Requirements and Evaluation (SQuaRE) -- Product Quality Model | Establishes quality characteristics for measuring software and system quality |

---

## 3. Maturity Model

ProjectOS defines a four-level maturity path for ISO alignment:

| Level | Name | Description | Evidence Requirements |
|:-----:|------|-------------|----------------------|
| **1** | **ISO-Aware** | Standard requirements understood; initial documentation exists; gaps identified | Gap analysis document, initial policy drafts, awareness training records |
| **2** | **ISO-Aligned** | Policies and processes documented and aligned to standard clauses; controls defined but may not be fully operational | Approved policies, documented procedures, control catalog, risk register |
| **3** | **ISO-Operational** | Controls implemented and operating; evidence collected; monitoring active; continual improvement demonstrated | Operating evidence, audit results, management review minutes, corrective action records, metrics |
| **4** | **ISO-Certification-Ready** | Full conformity demonstrated; internal audit program mature; management review effective; ready for external certification audit | Complete evidence register, internal audit reports with no major nonconformities, management review outputs, continual improvement records |

### 3.1 Current Maturity Summary

| Standard | Current Level | Target Level | Target Date |
|----------|:------------:|:------------:|-------------|
| ISO/IEC 42001:2023 | 1 - ISO-Aware | 2 - ISO-Aligned | 2026-Q3 |
| ISO/IEC 23894:2023 | 1 - ISO-Aware | 2 - ISO-Aligned | 2026-Q3 |
| ISO/IEC 27001:2022 | 1 - ISO-Aware | 2 - ISO-Aligned | 2026-Q4 |
| ISO/IEC 25010:2023 | 1 - ISO-Aware | 2 - ISO-Aligned | 2026-Q3 |

---

## 4. Alignment Matrix

### 4.1 ISO/IEC 42001:2023 -- AI Management System

| Row | Framework Component | Standard | Clause / Area | Evidence | Status | Owner |
|:---:|--------------------:|----------|---------------|----------|--------|-------|
| 1 | AI Management System (AIMS-001) | ISO/IEC 42001:2023 | 4. Context of the Organization | AIMS document defining scope, stakeholders, and organizational context | Documented | AI Governance Lead |
| 2 | AI Management System -- Roles & RACI | ISO/IEC 42001:2023 | 5. Leadership & Commitment | RACI matrix, role definitions, governance structure | Documented | AI Governance Lead |
| 3 | AI Risk Register (AIRR-001) | ISO/IEC 42001:2023 | 6.1 Actions to Address Risks and Opportunities | Risk register with scoring, treatment plans, and residual risk acceptance | Documented | AI Risk Officer |
| 4 | AI Impact Assessment (AIIA-001) | ISO/IEC 42001:2023 | 6.1.2 AI Risk Assessment | Impact assessment methodology and completed templates | Documented | AI Ethics Reviewer |
| 5 | AI Management System -- Lifecycle Controls | ISO/IEC 42001:2023 | 8.2 AI System Life Cycle | Phase gate requirements, deployment checklists, retirement procedures | Documented | System Owner |
| 6 | Control Catalog (CTRL-001) | ISO/IEC 42001:2023 | 6.2 AI Objectives and Controls | Control families, individual controls with IDs and implementation status | Documented | AI Governance Lead |
| 7 | Management Review (MGMT-001) | ISO/IEC 42001:2023 | 9.3 Management Review | Review cadence, inputs, outputs, attendee records, action tracking | Documented | AI Governance Lead |
| 8 | Corrective Actions (CAPA-001) | ISO/IEC 42001:2023 | 10.1 Nonconformity and Corrective Action | Root cause analysis, action plans, verification, closure records | Documented | AI Governance Lead |

### 4.2 ISO/IEC 23894:2023 -- AI Risk Management

| Row | Framework Component | Standard | Clause / Area | Evidence | Status | Owner |
|:---:|--------------------:|----------|---------------|----------|--------|-------|
| 9 | AI Risk Register -- Risk Identification | ISO/IEC 23894:2023 | 6.3 Risk Identification | Risk identification methodology, risk sources, risk categories | Documented | AI Risk Officer |
| 10 | AI Risk Register -- Risk Scoring | ISO/IEC 23894:2023 | 6.4 Risk Analysis | Likelihood and impact scales, risk matrix, scoring methodology | Documented | AI Risk Officer |
| 11 | AI Risk Register -- Risk Treatment | ISO/IEC 23894:2023 | 6.5 Risk Evaluation & 6.6 Risk Treatment | Treatment options, treatment plans, residual risk acceptance | Documented | AI Risk Officer |
| 12 | AI Risk Register -- Reassessment Schedule | ISO/IEC 23894:2023 | 6.7 Monitoring and Review | Periodic review triggers, incident-linked updates, management review integration | Documented | AI Risk Officer |

### 4.3 ISO/IEC 27001:2022 -- Information Security Management

| Row | Framework Component | Standard | Clause / Area | Evidence | Status | Owner |
|:---:|--------------------:|----------|---------------|----------|--------|-------|
| 13 | Control Catalog -- Information Security Controls | ISO/IEC 27001:2022 | Annex A -- Information Security Controls | Security control definitions, implementation status, evidence mapping | Documented | AI Governance Lead |
| 14 | AI Risk Register -- Security Risks (AIR-0003, AIR-0006, AIR-0007) | ISO/IEC 27001:2022 | 6.1.2 Information Security Risk Assessment | AI-specific security risks scored and treated | Documented | AI Risk Officer |
| 15 | Evidence Register (EVID-001) | ISO/IEC 27001:2022 | 7.5 Documented Information | Evidence types, retention requirements, storage locations, access control | Documented | AI Governance Lead |
| 16 | AI Management System -- Data Controls | ISO/IEC 27001:2022 | A.8 Asset Management | Data classification, handling requirements, retention policies | Planned | Data Steward |

### 4.4 ISO/IEC 25010:2023 -- Software / System Quality

| Row | Framework Component | Standard | Clause / Area | Evidence | Status | Owner |
|:---:|--------------------:|----------|---------------|----------|--------|-------|
| 17 | Quality Model (QUAL-001) | ISO/IEC 25010:2023 | 4. Quality Model | Quality characteristics defined with measurable targets | Documented | System Owner |
| 18 | Quality Model -- Functional Suitability | ISO/IEC 25010:2023 | 4.2.1 Functional Suitability | Correctness, completeness, and appropriateness targets and measurement | Documented | System Owner |
| 19 | Quality Model -- Reliability & Security | ISO/IEC 25010:2023 | 4.2.4 Reliability / 4.2.5 Security | Availability, fault tolerance, recoverability, confidentiality targets | Documented | System Owner |
| 20 | Quality Model -- Maintainability | ISO/IEC 25010:2023 | 4.2.7 Maintainability | Modularity, reusability, analyzability, modifiability, testability targets | Documented | System Owner |

---

## 5. Gap Analysis Summary

| Standard | Total Clauses Mapped | Documented | Implemented | Operating | Verified | Gap Items |
|----------|:-------------------:|:----------:|:-----------:|:---------:|:--------:|:---------:|
| ISO/IEC 42001:2023 | 8 | 8 | 3 | 1 | 0 | 5 |
| ISO/IEC 23894:2023 | 4 | 4 | 2 | 1 | 0 | 2 |
| ISO/IEC 27001:2022 | 4 | 3 | 1 | 0 | 0 | 3 |
| ISO/IEC 25010:2023 | 4 | 4 | 2 | 1 | 0 | 2 |

### 5.1 Status Definitions

| Status | Definition |
|--------|-----------|
| **Documented** | Policy, procedure, or control is written and approved |
| **Implemented** | Control or process has been put into practice |
| **Operating** | Control or process is actively running with evidence being collected |
| **Verified** | Effectiveness confirmed through audit or review |
| **Planned** | Identified as needed but not yet documented |
| **Gap** | No documentation or implementation exists |

---

## 6. Maturity Roadmap

### Phase 1: ISO-Aware to ISO-Aligned (Current Phase)

| Action | Target Date | Owner | Status |
|--------|------------|-------|--------|
| Complete all nine governance documents | 2026-Q1 | AI Governance Lead | Complete |
| Populate AI Risk Register with initial risks | 2026-Q1 | AI Risk Officer | Complete |
| Define control catalog with starter controls | 2026-Q1 | AI Governance Lead | Complete |
| Conduct initial gap analysis against all four standards | 2026-Q2 | AI Governance Lead | Planned |
| Establish evidence collection processes | 2026-Q2 | AI Governance Lead | Planned |
| Complete first management review cycle | 2026-Q2 | AI Governance Lead | Planned |

### Phase 2: ISO-Aligned to ISO-Operational

| Action | Target Date | Owner | Status |
|--------|------------|-------|--------|
| Implement all defined controls | 2026-Q3 | Control owners | Planned |
| Establish automated monitoring for key metrics | 2026-Q3 | System Owner | Planned |
| Conduct first internal audit cycle | 2026-Q3 | Internal Auditor | Planned |
| Complete at least two management review cycles | 2026-Q4 | AI Governance Lead | Planned |
| Demonstrate corrective action effectiveness | 2026-Q4 | AI Governance Lead | Planned |

### Phase 3: ISO-Operational to ISO-Certification-Ready

| Action | Target Date | Owner | Status |
|--------|------------|-------|--------|
| Achieve zero major nonconformities in internal audits | 2027-Q1 | Internal Auditor | Planned |
| Complete full evidence register population | 2027-Q1 | AI Governance Lead | Planned |
| Demonstrate continual improvement across two cycles | 2027-Q2 | AI Governance Lead | Planned |
| Conduct pre-certification readiness assessment | 2027-Q2 | External consultant | Planned |
| Engage certification body (if pursuing certification) | 2027-Q3 | AI Governance Lead | Planned |

---

## 7. Update Rules

| Rule | Detail |
|------|--------|
| **Review cadence** | Quarterly review of alignment status; update after any internal audit or management review |
| **Change authority** | AI Governance Lead maintains the matrix; maturity level changes require management review approval |
| **Version control** | All changes tracked; each update records date, author, and what changed |
| **Notification** | All framework component owners notified of status changes affecting their areas |

---

## 8. Minimum Standards

| Standard | Requirement |
|----------|------------|
| Every ProjectOS governance document must map to at least one ISO standard clause | No unmapped documents |
| Every mapped clause must have an identified owner | No unowned alignments |
| Status must be updated at least quarterly | No stale status records |
| Gap items must have planned remediation with target dates | No unplanned gaps |
| Maturity level claims must be supported by evidence | No unsupported maturity claims |

---

## 9. Related Documents

- [AI Management System](AI_MANAGEMENT_SYSTEM.md)
- [AI Risk Register](AI_RISK_REGISTER.md)
- [AI Impact Assessment](AI_IMPACT_ASSESSMENT.md)
- [Control Catalog](CONTROL_CATALOG.md)
- [Evidence Register](EVIDENCE_REGISTER.md)
- [Quality Model](QUALITY_MODEL.md)
- [Management Review](MANAGEMENT_REVIEW.md)
- [Corrective Actions](CORRECTIVE_ACTIONS.md)

---

*This document maps ProjectOS framework components to ISO standards for alignment tracking purposes. ProjectOS does not claim ISO certification or compliance. This matrix is designed to support audit-friendly governance and provide a clear path for organizations that choose to pursue formal certification.*
