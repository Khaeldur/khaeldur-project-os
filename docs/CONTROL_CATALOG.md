# Control Catalog

**Document ID:** CTRL-001
**Version:** 1.0.0
**Status:** Draft
**Owner:** AI Governance Lead
**Last Reviewed:** 2026-03-12
**Next Review:** 2026-06-12
**Structured for:** Audit-friendly control documentation

---

## 1. Purpose

This document defines the Control Catalog for ProjectOS. It establishes control families, individual controls with unique identifiers, descriptions, implementation guidance, evidence requirements, and review cadences. Controls are the operational mechanisms that enforce the policies defined in the AI Management System and mitigate the risks identified in the AI Risk Register.

---

## 2. Scope

This catalog covers controls across four families relevant to ProjectOS governance:

| Control Family | Prefix | Description |
|---------------|--------|-------------|
| **AI Governance (AIGOV)** | AIGOV-XX | Controls ensuring responsible AI development, deployment, and oversight |
| **Risk Management (RISK)** | RISK-XX | Controls for identifying, assessing, treating, and monitoring risks |
| **Information Security (SEC)** | SEC-XX | Controls protecting data, systems, and infrastructure |
| **Quality (QUAL)** | QUAL-XX | Controls ensuring software and system quality standards |

---

## 3. Control Structure

Each control in this catalog is documented with the following attributes:

| Attribute | Description |
|-----------|-------------|
| **Control ID** | Unique identifier using family prefix and sequential number |
| **Control Name** | Concise descriptive name |
| **Control Family** | Which family the control belongs to |
| **Description** | What the control does and why it exists |
| **Implementation Guidance** | How to implement the control in practice |
| **Implementation Status** | Not Started / In Progress / Implemented / Operating / Verified |
| **Evidence Requirements** | What artifacts demonstrate the control is operating |
| **Linked Risks** | Which AI Risk Register entries this control addresses |
| **Linked Standards** | Which ISO standard clauses this control supports |
| **Owner** | Person accountable for the control |
| **Review Cadence** | How often the control is reviewed for effectiveness |

---

## 4. Implementation Status Definitions

| Status | Definition |
|--------|-----------|
| **Not Started** | Control is defined but no implementation actions have begun |
| **In Progress** | Implementation is underway but not yet complete |
| **Implemented** | Control is in place and functioning as designed |
| **Operating** | Control has been operating for at least one review cycle with evidence collected |
| **Verified** | Control effectiveness has been confirmed through audit or independent review |

---

## 5. Control Catalog

### 5.1 AI Governance Controls

#### AIGOV-01: AI System Registration

| Attribute | Detail |
|-----------|--------|
| **Control ID** | AIGOV-01 |
| **Control Name** | AI System Registration |
| **Control Family** | AI Governance |
| **Description** | All AI systems and components within ProjectOS must be registered in a central inventory before development begins. Registration includes system purpose, intended use category, autonomy level, data inputs/outputs, and designated owner. |
| **Implementation Guidance** | Maintain an AI system registry as a structured document or database. Require registration as a prerequisite for the Concept phase gate. Review registry completeness quarterly. |
| **Implementation Status** | In Progress |
| **Evidence Requirements** | AI system registry with complete entries; phase gate records showing registration check |
| **Linked Risks** | AIR-0005 (Unsafe Autonomy), AIR-0009 (Insufficient Explainability) |
| **Linked Standards** | ISO/IEC 42001 Clause 8.2 |
| **Owner** | AI Governance Lead |
| **Review Cadence** | Quarterly |

#### AIGOV-02: AI Lifecycle Phase Gates

| Attribute | Detail |
|-----------|--------|
| **Control ID** | AIGOV-02 |
| **Control Name** | AI Lifecycle Phase Gates |
| **Control Family** | AI Governance |
| **Description** | Every AI system must pass through defined phase gates (Concept, Design, Development, Validation, Deployment, Operation, Retirement) with documented approval at each transition. |
| **Implementation Guidance** | Implement phase gate checklists as templates. Require sign-off from the designated approver before proceeding. Store gate records as evidence. |
| **Implementation Status** | Implemented |
| **Evidence Requirements** | Completed phase gate checklists; approver sign-off records; deployment approval logs |
| **Linked Risks** | AIR-0005 (Unsafe Autonomy), AIR-0001 (Model Drift) |
| **Linked Standards** | ISO/IEC 42001 Clause 8.2 |
| **Owner** | System Owner |
| **Review Cadence** | Per deployment + Quarterly |

#### AIGOV-03: Human Oversight Assignment

| Attribute | Detail |
|-----------|--------|
| **Control ID** | AIGOV-03 |
| **Control Name** | Human Oversight Assignment |
| **Control Family** | AI Governance |
| **Description** | Every deployed AI system must have an assigned human oversight level (L1, L2, or L3) with a designated operator. Override procedures must be documented and tested. |
| **Implementation Guidance** | Assign oversight level during the Design phase gate. Document override procedures. Conduct override drills semi-annually. |
| **Implementation Status** | In Progress |
| **Evidence Requirements** | Oversight level assignments; override procedure documents; drill records |
| **Linked Risks** | AIR-0005 (Unsafe Autonomy) |
| **Linked Standards** | ISO/IEC 42001 Clause 8.4 |
| **Owner** | AI Governance Lead |
| **Review Cadence** | Semi-annually |

#### AIGOV-04: Intended and Prohibited Use Enforcement

| Attribute | Detail |
|-----------|--------|
| **Control ID** | AIGOV-04 |
| **Control Name** | Intended and Prohibited Use Enforcement |
| **Control Family** | AI Governance |
| **Description** | AI systems must operate within their defined intended use categories. Prohibited uses are technically enforced where possible and organizationally enforced through policy acknowledgment. |
| **Implementation Guidance** | Document intended use for each AI system. Implement technical guardrails (input validation, output filtering, action boundaries). Require team acknowledgment of prohibited use policies. |
| **Implementation Status** | In Progress |
| **Evidence Requirements** | Intended use documentation per system; technical guardrail configurations; policy acknowledgment records |
| **Linked Risks** | AIR-0005 (Unsafe Autonomy), AIR-0003 (Prompt Injection) |
| **Linked Standards** | ISO/IEC 42001 Clause 8.2, 8.4 |
| **Owner** | System Owner |
| **Review Cadence** | Quarterly |

#### AIGOV-05: AI Impact Assessment Completion

| Attribute | Detail |
|-----------|--------|
| **Control ID** | AIGOV-05 |
| **Control Name** | AI Impact Assessment Completion |
| **Control Family** | AI Governance |
| **Description** | All medium and high-risk AI systems must have a completed and approved AI Impact Assessment before deployment. Assessments must be reassessed annually or on significant change. |
| **Implementation Guidance** | Use the AIIA template. Integrate assessment completion into the Validation phase gate. Track assessment currency in the evidence register. |
| **Implementation Status** | Implemented |
| **Evidence Requirements** | Completed AIIA documents; approval records; reassessment records |
| **Linked Risks** | AIR-0002 (Training Data Bias), AIR-0009 (Insufficient Explainability) |
| **Linked Standards** | ISO/IEC 42001 Clause 6.1.2 |
| **Owner** | AI Ethics Reviewer |
| **Review Cadence** | Annually + on change |

### 5.2 Risk Management Controls

#### RISK-01: AI Risk Identification and Assessment

| Attribute | Detail |
|-----------|--------|
| **Control ID** | RISK-01 |
| **Control Name** | AI Risk Identification and Assessment |
| **Control Family** | Risk Management |
| **Description** | AI-specific risks must be systematically identified using defined sources, scored using the likelihood-impact matrix, and recorded in the AI Risk Register within 5 business days of identification. |
| **Implementation Guidance** | Conduct risk identification during each lifecycle phase gate. Use the risk identification template. Score using the defined scales. |
| **Implementation Status** | Implemented |
| **Evidence Requirements** | Populated AI Risk Register; risk workshop records; scoring justifications |
| **Linked Risks** | All risks |
| **Linked Standards** | ISO/IEC 23894 Clause 6.3, 6.4 |
| **Owner** | AI Risk Officer |
| **Review Cadence** | Monthly |

#### RISK-02: Risk Treatment Planning and Implementation

| Attribute | Detail |
|-----------|--------|
| **Control ID** | RISK-02 |
| **Control Name** | Risk Treatment Planning and Implementation |
| **Control Family** | Risk Management |
| **Description** | All High and Extreme risks must have documented treatment plans with specific actions, owners, timelines, and effectiveness criteria within 10 business days of identification. |
| **Implementation Guidance** | Use the treatment plan template. Assign action owners. Track implementation in the Corrective Actions log. Verify effectiveness within 30 days of implementation. |
| **Implementation Status** | In Progress |
| **Evidence Requirements** | Treatment plans; action completion records; effectiveness verification records |
| **Linked Risks** | All High and Extreme risks |
| **Linked Standards** | ISO/IEC 23894 Clause 6.5, 6.6 |
| **Owner** | AI Risk Officer |
| **Review Cadence** | Bi-weekly for Extreme, Monthly for High |

#### RISK-03: Residual Risk Acceptance

| Attribute | Detail |
|-----------|--------|
| **Control ID** | RISK-03 |
| **Control Name** | Residual Risk Acceptance |
| **Control Family** | Risk Management |
| **Description** | After risk treatment, residual risk must be formally assessed and accepted by the appropriate authority level as defined in the AI Risk Register. |
| **Implementation Guidance** | Calculate residual risk score after treatment. Obtain documented acceptance from the authority matching the residual risk level. Record acceptance conditions and monitoring requirements. |
| **Implementation Status** | Not Started |
| **Evidence Requirements** | Residual risk acceptance records; authority sign-off; acceptance conditions documentation |
| **Linked Risks** | All treated risks |
| **Linked Standards** | ISO/IEC 23894 Clause 6.5 |
| **Owner** | AI Risk Officer |
| **Review Cadence** | Per treatment + Quarterly |

#### RISK-04: Periodic Risk Reassessment

| Attribute | Detail |
|-----------|--------|
| **Control ID** | RISK-04 |
| **Control Name** | Periodic Risk Reassessment |
| **Control Family** | Risk Management |
| **Description** | The full AI Risk Register must be reviewed monthly, with a deep reassessment quarterly. Incident-triggered reassessments must occur within 48 hours. |
| **Implementation Guidance** | Schedule monthly review meetings. Maintain reassessment records. Link incident reports to risk register updates. |
| **Implementation Status** | In Progress |
| **Evidence Requirements** | Monthly review records; quarterly deep review minutes; incident-linked reassessment records |
| **Linked Risks** | All risks |
| **Linked Standards** | ISO/IEC 23894 Clause 6.7 |
| **Owner** | AI Risk Officer |
| **Review Cadence** | Monthly |

### 5.3 Information Security Controls

#### SEC-01: AI Training Data Protection

| Attribute | Detail |
|-----------|--------|
| **Control ID** | SEC-01 |
| **Control Name** | AI Training Data Protection |
| **Control Family** | Information Security |
| **Description** | Training data used by AI systems must be classified, access-controlled, integrity-verified, and stored in accordance with data protection requirements. Data lineage must be documented. |
| **Implementation Guidance** | Classify all training datasets. Implement access controls at the storage level. Maintain checksums for integrity verification. Document data sources and transformation steps. |
| **Implementation Status** | In Progress |
| **Evidence Requirements** | Data classification records; access control configurations; integrity verification logs; data lineage documentation |
| **Linked Risks** | AIR-0002 (Training Data Bias), AIR-0006 (Data Leakage) |
| **Linked Standards** | ISO/IEC 27001 Annex A.8 |
| **Owner** | Data Steward |
| **Review Cadence** | Quarterly |

#### SEC-02: Prompt Injection Defense

| Attribute | Detail |
|-----------|--------|
| **Control ID** | SEC-02 |
| **Control Name** | Prompt Injection Defense |
| **Control Family** | Information Security |
| **Description** | AI systems accepting user input must implement input sanitization, system prompt hardening, output filtering, and regular adversarial testing to defend against prompt injection attacks. |
| **Implementation Guidance** | Deploy input validation layers. Separate system and user prompts architecturally. Implement output scanning for sensitive data. Conduct red-team testing quarterly. |
| **Implementation Status** | In Progress |
| **Evidence Requirements** | Input validation configurations; red-team test reports; output filter logs; architecture diagrams showing prompt separation |
| **Linked Risks** | AIR-0003 (Prompt Injection), AIR-0006 (Data Leakage) |
| **Linked Standards** | ISO/IEC 27001 Annex A.8.28 |
| **Owner** | System Owner |
| **Review Cadence** | Quarterly |

#### SEC-03: AI Output Data Loss Prevention

| Attribute | Detail |
|-----------|--------|
| **Control ID** | SEC-03 |
| **Control Name** | AI Output Data Loss Prevention |
| **Control Family** | Information Security |
| **Description** | AI system outputs must be monitored for sensitive data patterns (PII, credentials, proprietary information) before delivery to users or downstream systems. |
| **Implementation Guidance** | Implement output scanning with regex and ML-based pattern detection. Log all flagged outputs. Establish escalation procedures for data leakage events. |
| **Implementation Status** | Not Started |
| **Evidence Requirements** | Output scanning configurations; flagged output logs; data leakage incident reports |
| **Linked Risks** | AIR-0006 (Data Leakage) |
| **Linked Standards** | ISO/IEC 27001 Annex A.8.12 |
| **Owner** | System Owner |
| **Review Cadence** | Quarterly |

#### SEC-04: AI System Access Control

| Attribute | Detail |
|-----------|--------|
| **Control ID** | SEC-04 |
| **Control Name** | AI System Access Control |
| **Control Family** | Information Security |
| **Description** | Access to AI systems, models, training data, and configuration must follow the principle of least privilege with role-based access controls and audit logging. |
| **Implementation Guidance** | Define access roles aligned to AIMS roles. Implement RBAC at system and data levels. Enable audit logging for all access events. Review access quarterly. |
| **Implementation Status** | In Progress |
| **Evidence Requirements** | RBAC configuration; access review records; audit logs |
| **Linked Risks** | AIR-0006 (Data Leakage), AIR-0007 (Adversarial Input Attack) |
| **Linked Standards** | ISO/IEC 27001 Annex A.5.15, A.8.3 |
| **Owner** | AI Governance Lead |
| **Review Cadence** | Quarterly |

### 5.4 Quality Controls

#### QUAL-01: AI Model Performance Monitoring

| Attribute | Detail |
|-----------|--------|
| **Control ID** | QUAL-01 |
| **Control Name** | AI Model Performance Monitoring |
| **Control Family** | Quality |
| **Description** | All deployed AI models must have continuous performance monitoring against defined accuracy, latency, throughput, and error rate thresholds. Alerts trigger investigation when thresholds are breached. |
| **Implementation Guidance** | Define performance thresholds per AI system in the operational profile. Deploy monitoring dashboards. Configure alerting for threshold breaches. |
| **Implementation Status** | In Progress |
| **Evidence Requirements** | Monitoring dashboard configurations; threshold definitions; alert records; investigation reports |
| **Linked Risks** | AIR-0001 (Model Drift), AIR-0004 (Hallucination) |
| **Linked Standards** | ISO/IEC 25010 4.2.4 Reliability |
| **Owner** | System Owner |
| **Review Cadence** | Monthly |

#### QUAL-02: Model Drift Detection

| Attribute | Detail |
|-----------|--------|
| **Control ID** | QUAL-02 |
| **Control Name** | Model Drift Detection |
| **Control Family** | Quality |
| **Description** | Statistical drift detection must be performed weekly on input distributions, output distributions, and concept drift indicators for all deployed AI models. |
| **Implementation Guidance** | Implement statistical tests (KS test, PSI, Jensen-Shannon divergence) on input/output distributions. Define drift thresholds. Automate weekly test execution and reporting. |
| **Implementation Status** | Not Started |
| **Evidence Requirements** | Drift detection configurations; weekly test results; drift alert records; retraining trigger logs |
| **Linked Risks** | AIR-0001 (Model Drift) |
| **Linked Standards** | ISO/IEC 25010 4.2.4 Reliability |
| **Owner** | System Owner |
| **Review Cadence** | Weekly automated + Monthly review |

#### QUAL-03: Bias and Fairness Testing

| Attribute | Detail |
|-----------|--------|
| **Control ID** | QUAL-03 |
| **Control Name** | Bias and Fairness Testing |
| **Control Family** | Quality |
| **Description** | AI systems must undergo bias testing during development and periodic fairness assessments in production. Demographic parity, equalized odds, and disparate impact ratio must be measured. |
| **Implementation Guidance** | Define protected attributes relevant to each AI system. Implement fairness metric calculations. Establish acceptable thresholds (e.g., disparate impact ratio > 0.8). Report findings in impact assessments. |
| **Implementation Status** | Not Started |
| **Evidence Requirements** | Bias test plans; test execution results; fairness metric reports; remediation records |
| **Linked Risks** | AIR-0002 (Training Data Bias) |
| **Linked Standards** | ISO/IEC 25010 4.2.1 Functional Suitability |
| **Owner** | AI Ethics Reviewer |
| **Review Cadence** | Monthly in production |

#### QUAL-04: AI System Documentation

| Attribute | Detail |
|-----------|--------|
| **Control ID** | QUAL-04 |
| **Control Name** | AI System Documentation |
| **Control Family** | Quality |
| **Description** | Every AI system must maintain current documentation including system purpose, architecture, data requirements, performance characteristics, known limitations, and operational procedures. |
| **Implementation Guidance** | Use a standardized documentation template. Require documentation updates at each lifecycle phase gate. Review documentation completeness semi-annually. |
| **Implementation Status** | Implemented |
| **Evidence Requirements** | System documentation packages; documentation review records; phase gate documentation checklists |
| **Linked Risks** | AIR-0009 (Insufficient Explainability) |
| **Linked Standards** | ISO/IEC 25010 4.2.7 Maintainability, ISO/IEC 42001 7.5 |
| **Owner** | System Owner |
| **Review Cadence** | Semi-annually + per phase gate |

---

## 6. Control Summary Dashboard

| Control ID | Control Name | Family | Status | Owner | Next Review |
|-----------|-------------|--------|--------|-------|------------|
| AIGOV-01 | AI System Registration | AI Governance | In Progress | AI Governance Lead | 2026-06-12 |
| AIGOV-02 | AI Lifecycle Phase Gates | AI Governance | Implemented | System Owner | 2026-06-12 |
| AIGOV-03 | Human Oversight Assignment | AI Governance | In Progress | AI Governance Lead | 2026-09-12 |
| AIGOV-04 | Intended and Prohibited Use Enforcement | AI Governance | In Progress | System Owner | 2026-06-12 |
| AIGOV-05 | AI Impact Assessment Completion | AI Governance | Implemented | AI Ethics Reviewer | 2027-03-12 |
| RISK-01 | AI Risk Identification and Assessment | Risk Management | Implemented | AI Risk Officer | 2026-04-12 |
| RISK-02 | Risk Treatment Planning and Implementation | Risk Management | In Progress | AI Risk Officer | 2026-04-12 |
| RISK-03 | Residual Risk Acceptance | Risk Management | Not Started | AI Risk Officer | 2026-06-12 |
| RISK-04 | Periodic Risk Reassessment | Risk Management | In Progress | AI Risk Officer | 2026-04-12 |
| SEC-01 | AI Training Data Protection | Information Security | In Progress | Data Steward | 2026-06-12 |
| SEC-02 | Prompt Injection Defense | Information Security | In Progress | System Owner | 2026-06-12 |
| SEC-03 | AI Output Data Loss Prevention | Information Security | Not Started | System Owner | 2026-06-12 |
| SEC-04 | AI System Access Control | Information Security | In Progress | AI Governance Lead | 2026-06-12 |
| QUAL-01 | AI Model Performance Monitoring | Quality | In Progress | System Owner | 2026-04-12 |
| QUAL-02 | Model Drift Detection | Quality | Not Started | System Owner | 2026-04-12 |
| QUAL-03 | Bias and Fairness Testing | Quality | Not Started | AI Ethics Reviewer | 2026-04-12 |
| QUAL-04 | AI System Documentation | Quality | Implemented | System Owner | 2026-09-12 |

---

## 7. Update Rules

| Rule | Detail |
|------|--------|
| **Review cadence** | Quarterly review of entire catalog; individual controls reviewed per their defined cadence |
| **Change authority** | AI Governance Lead approves new controls and status changes; control owners maintain implementation details |
| **Version control** | All changes tracked with date, author, and change description |
| **Notification** | Control owners notified of catalog changes; status changes communicated in management review |
| **New control process** | New controls require justification (risk-linked or standard-linked), definition using the standard template, and AI Governance Lead approval |

---

## 8. Minimum Standards

| Standard | Requirement |
|----------|------------|
| Every control must have a designated owner | No orphaned controls |
| Every control must link to at least one risk or standard clause | No unjustified controls |
| Implementation status must be current (updated within the last review cycle) | No stale status |
| Evidence requirements must be defined for every control | No undefined evidence |
| Review cadence must be defined and adhered to | No overdue reviews |
| All High and Extreme risks must have at least one associated control | No uncontrolled critical risks |

---

## 9. Related Documents

- [AI Management System](AI_MANAGEMENT_SYSTEM.md)
- [AI Risk Register](AI_RISK_REGISTER.md)
- [Evidence Register](EVIDENCE_REGISTER.md)
- [ISO Alignment Matrix](ISO_ALIGNMENT_MATRIX.md)
- [Quality Model](QUALITY_MODEL.md)
- [Corrective Actions](CORRECTIVE_ACTIONS.md)

---

*This control catalog is structured for audit-friendly governance documentation. Controls are designed for alignment with ISO/IEC 42001, ISO/IEC 23894, ISO/IEC 27001, and ISO/IEC 25010. ProjectOS does not claim ISO certification.*
