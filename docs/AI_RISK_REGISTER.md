# AI Risk Register

**Document ID:** AIRR-001
**Version:** 1.0.0
**Status:** Draft
**Owner:** AI Risk Officer
**Last Reviewed:** 2026-03-12
**Next Review:** 2026-04-12
**Structured for:** ISO/IEC 23894:2023 alignment

---

## 1. Purpose

This document establishes the AI Risk Register for ProjectOS. It provides a systematic approach to identifying, assessing, treating, and monitoring risks specific to AI systems within the ProjectOS ecosystem. This register is designed for alignment with ISO/IEC 23894:2023 (Guidance on AI Risk Management) and integrates with the broader AI Management System.

---

## 2. Scope

This register covers all AI-specific risks arising from the design, development, deployment, operation, and retirement of AI capabilities within ProjectOS. It supplements (but does not replace) general project risk management and information security risk processes.

### 2.1 Risk Categories Covered

| Category | Description |
|----------|-------------|
| **Model Risks** | Risks arising from the AI model itself — accuracy, drift, bias, robustness |
| **Data Risks** | Risks related to training data, operational data, and data pipelines |
| **Security Risks** | AI-specific attack vectors — prompt injection, adversarial inputs, model extraction |
| **Operational Risks** | Risks during AI system operation — availability, scalability, monitoring failures |
| **Ethical Risks** | Fairness, transparency, accountability, and societal impact risks |
| **Compliance Risks** | Regulatory, legal, and contractual obligations related to AI |
| **Integration Risks** | Risks from AI system interactions with other ProjectOS components |

---

## 3. Risk Identification Methodology

### 3.1 Risk Sources

Risks are identified through the following channels:

1. **Proactive Assessment** — Structured risk workshops during AI system design and pre-deployment reviews.
2. **Impact Assessment Outputs** — Risks identified during AI Impact Assessments (see AI_IMPACT_ASSESSMENT.md).
3. **Incident Analysis** — New risks surfaced through incident investigation and root cause analysis.
4. **Monitoring Alerts** — Drift detection, performance degradation, and anomaly detection triggers.
5. **External Intelligence** — Published AI safety research, regulatory updates, and industry incident reports.
6. **Audit Findings** — Nonconformities and observations from internal and external audits.
7. **Stakeholder Feedback** — Concerns raised by users, operators, and affected parties.

### 3.2 Risk Identification Template

When identifying a new risk, the following information must be captured:

| Field | Description |
|-------|-------------|
| Risk ID | Unique identifier (format: AIR-XXXX) |
| Risk Title | Concise descriptive name |
| Risk Category | From the categories defined in Section 2.1 |
| Risk Description | Detailed description of the risk scenario |
| Risk Source | How the risk was identified |
| Affected AI Systems | Which AI systems or components are affected |
| Threat Agent / Trigger | What causes or could cause the risk to materialize |
| Potential Consequences | What happens if the risk materializes |
| Existing Controls | Controls already in place that address this risk |
| Date Identified | When the risk was first recorded |
| Risk Owner | Person accountable for managing this risk |

---

## 4. Risk Scoring Framework

### 4.1 Likelihood Scale

| Score | Level | Description | Frequency Indicator |
|:-----:|-------|-------------|-------------------|
| 1 | Rare | Highly unlikely to occur | Less than once per year |
| 2 | Unlikely | Could occur but not expected | Once per year |
| 3 | Possible | Might occur at some point | Once per quarter |
| 4 | Likely | Will probably occur | Once per month |
| 5 | Almost Certain | Expected to occur frequently | Weekly or more |

### 4.2 Impact Scale

| Score | Level | Description | Examples |
|:-----:|-------|-------------|----------|
| 1 | Negligible | Minimal impact, easily absorbed | Minor output inaccuracy caught in review |
| 2 | Minor | Limited impact, short-term disruption | Temporary service degradation, minor rework |
| 3 | Moderate | Significant impact requiring management attention | Incorrect automated decision affecting workflow, data quality issue |
| 4 | Major | Serious impact on operations or stakeholders | Security breach, significant bias incident, prolonged outage |
| 5 | Critical | Severe impact threatening organizational objectives | Large-scale data leakage, regulatory violation, safety incident |

### 4.3 Risk Score Matrix

Risk Score = Likelihood x Impact

|  | **Negligible (1)** | **Minor (2)** | **Moderate (3)** | **Major (4)** | **Critical (5)** |
|---|:---:|:---:|:---:|:---:|:---:|
| **Almost Certain (5)** | 5 - Medium | 10 - High | 15 - Extreme | 20 - Extreme | 25 - Extreme |
| **Likely (4)** | 4 - Low | 8 - Medium | 12 - High | 16 - Extreme | 20 - Extreme |
| **Possible (3)** | 3 - Low | 6 - Medium | 9 - High | 12 - High | 15 - Extreme |
| **Unlikely (2)** | 2 - Low | 4 - Low | 6 - Medium | 8 - Medium | 10 - High |
| **Rare (1)** | 1 - Low | 2 - Low | 3 - Low | 4 - Low | 5 - Medium |

### 4.4 Risk Tolerance Thresholds

| Risk Level | Score Range | Required Response |
|-----------|:-----------:|-------------------|
| **Low** | 1-4 | Accept with monitoring. Review at next scheduled reassessment. |
| **Medium** | 5-9 | Treat or accept with documented justification. Review monthly. |
| **High** | 10-15 | Treat required. Escalate to AI Governance Lead. Review bi-weekly. |
| **Extreme** | 16-25 | Immediate treatment required. Escalate to management review. Consider halting the AI system. |

---

## 5. Risk Treatment Options

| Treatment | Description | When to Apply |
|-----------|-------------|--------------|
| **Mitigate** | Implement controls to reduce likelihood or impact | Risk score exceeds tolerance but the AI system provides sufficient value to justify continued operation |
| **Accept** | Acknowledge the risk and monitor without additional controls | Risk score within tolerance, cost of treatment exceeds benefit, or risk is inherent and unavoidable |
| **Transfer** | Shift risk to a third party (insurance, vendor agreement, outsourcing) | Risk can be more effectively managed by another party |
| **Avoid** | Eliminate the risk by removing the AI capability or changing approach | Risk score extreme and no feasible mitigation, or risk-benefit analysis unfavorable |

### 5.1 Treatment Plan Requirements

Every risk with a treatment of Mitigate, Transfer, or Avoid must have a documented treatment plan containing:

| Element | Description |
|---------|-------------|
| Treatment actions | Specific steps to implement the treatment |
| Action owner | Person responsible for each action |
| Target completion date | When the treatment should be fully implemented |
| Resources required | Budget, tools, personnel needed |
| Residual risk estimate | Expected risk score after treatment |
| Verification method | How effectiveness will be confirmed |

---

## 6. Residual Risk Acceptance

After treatment is applied, the remaining (residual) risk must be formally assessed and accepted:

| Residual Risk Level | Acceptance Authority |
|---------------------|---------------------|
| Low (1-4) | System Owner |
| Medium (5-9) | AI Risk Officer |
| High (10-15) | AI Governance Lead |
| Extreme (16-25) | Management Review (executive level) |

Acceptance must be documented with:
- Residual risk score and justification
- Conditions under which acceptance is revoked
- Monitoring requirements for the accepted risk
- Date of next reassessment
- Signature of the accepting authority

---

## 7. Reassessment Schedule

| Trigger | Action | Timeline |
|---------|--------|----------|
| **Scheduled periodic review** | Full register review | Monthly (all risks), Quarterly (deep review) |
| **New AI system deployment** | Risk assessment for new system, review of related existing risks | Before deployment gate |
| **Incident occurrence** | Reassess risks related to the incident, identify new risks | Within 48 hours of incident |
| **Significant change** | Reassess affected risks (model update, data source change, architecture change) | Before change implementation |
| **External trigger** | Review register against new threat intelligence, regulatory change, or industry incident | Within 10 business days |
| **Audit finding** | Reassess risks related to nonconformities | Within 5 business days |
| **Management review** | Full register presented and reviewed | Quarterly |

---

## 8. Incident-Linked Risk Updates

When an AI incident occurs, the following risk register updates are mandatory:

1. **Existing risk materialized** — Update the risk entry with incident reference, actual impact, and lessons learned. Reassess likelihood based on observed frequency.
2. **New risk identified** — Create a new risk entry linked to the incident. Fast-track initial scoring and treatment planning.
3. **Control failure** — Document the control that failed, update treatment plan, and link to the Corrective Actions log.
4. **Near miss** — Record as a risk indicator. Adjust likelihood scoring if pattern emerges.

---

## 9. Starter Risk Register

| Risk ID | Risk Title | Category | Description | L | I | Score | Level | Treatment | Treatment Description | Residual L | Residual I | Residual Score | Owner | Status |
|---------|-----------|----------|-------------|:-:|:-:|:-----:|-------|-----------|----------------------|:----------:|:----------:|:--------------:|-------|--------|
| AIR-0001 | Model Drift | Model | AI model performance degrades over time as input data distributions shift away from training data, leading to decreased accuracy and unreliable outputs | 4 | 3 | 12 | High | Mitigate | Implement automated drift detection with weekly statistical tests on input/output distributions; define retraining triggers and schedule | 2 | 3 | 6 | System Owner | Active |
| AIR-0002 | Training Data Bias | Data | Training datasets contain systematic biases (demographic, selection, measurement) that cause AI outputs to be unfair or discriminatory toward specific groups | 3 | 4 | 12 | High | Mitigate | Conduct bias audits on training data before use; implement fairness metrics monitoring; establish diverse review panels for high-impact systems | 2 | 4 | 8 | Data Steward | Active |
| AIR-0003 | Prompt Injection | Security | Malicious users craft inputs designed to override AI system instructions, bypass safety controls, or extract sensitive information from the model context | 4 | 4 | 16 | Extreme | Mitigate | Implement input sanitization and validation layers; use system-level prompt hardening; deploy output filtering; conduct regular red-team testing | 2 | 4 | 8 | System Owner | Active |
| AIR-0004 | Hallucination / Confabulation | Model | AI generates plausible but factually incorrect, fabricated, or nonsensical outputs that may be mistaken for accurate information | 5 | 3 | 15 | Extreme | Mitigate | Implement retrieval-augmented generation where applicable; require human review for high-stakes outputs; deploy factual grounding checks; add confidence scoring | 3 | 3 | 9 | System Owner | Active |
| AIR-0005 | Unsafe Autonomy | Operational | AI system operates beyond its intended autonomy level, making decisions or taking actions without required human oversight | 2 | 5 | 10 | High | Mitigate | Enforce human oversight levels per AI Management System; implement hard boundaries on autonomous actions; deploy kill switches; log all autonomous decisions | 1 | 5 | 5 | AI Governance Lead | Active |
| AIR-0006 | Data Leakage via AI | Security | Sensitive or confidential data is exposed through AI model outputs, memorized training data, or side-channel attacks on the AI system | 3 | 5 | 15 | Extreme | Mitigate | Apply differential privacy techniques; filter outputs for sensitive data patterns; restrict training data to approved sources; implement data loss prevention monitoring | 2 | 5 | 10 | Data Steward | Active |
| AIR-0007 | Adversarial Input Attack | Security | Carefully crafted inputs cause the AI model to produce incorrect or harmful outputs while appearing benign to human observers | 3 | 4 | 12 | High | Mitigate | Deploy adversarial robustness testing; implement input anomaly detection; use ensemble methods for critical decisions; maintain adversarial test suites | 2 | 4 | 8 | System Owner | Active |
| AIR-0008 | Dependency on Single AI Provider | Operational | Over-reliance on a single AI model provider creates vendor lock-in and single point of failure risk for critical ProjectOS capabilities | 3 | 3 | 9 | High | Mitigate | Maintain abstraction layers for AI integrations; evaluate and test alternative providers quarterly; document provider-specific dependencies; maintain fallback procedures | 2 | 3 | 6 | AI Governance Lead | Active |
| AIR-0009 | Insufficient Explainability | Ethical | AI decisions cannot be adequately explained to stakeholders, undermining trust, accountability, and the ability to identify errors | 3 | 3 | 9 | High | Mitigate | Require explainability documentation for all AI systems; implement logging of decision factors; provide user-facing explanations for automated decisions; use interpretable models where feasible | 2 | 3 | 6 | AI Ethics Reviewer | Active |
| AIR-0010 | Regulatory Non-Compliance | Compliance | AI system operations fail to meet emerging AI regulations or existing data protection requirements, exposing the organization to legal liability | 2 | 5 | 10 | High | Mitigate | Maintain regulatory watch program; conduct compliance gap assessments quarterly; engage legal review for new AI deployments; document compliance evidence proactively | 1 | 5 | 5 | AI Governance Lead | Active |

---

## 10. Update Rules

| Rule | Detail |
|------|--------|
| **Review cadence** | Monthly review of all active risks; quarterly deep review with full reassessment |
| **Change authority** | AI Risk Officer maintains the register; new Extreme risks require AI Governance Lead notification within 24 hours |
| **Version control** | All changes tracked in version control; each update includes date, author, and change description |
| **Notification** | Risk owners notified of changes to their risks within 2 business days |
| **Archival** | Closed risks moved to archive section with closure rationale; retained for 5 years |

---

## 11. Minimum Standards

| Standard | Requirement |
|----------|------------|
| All identified AI risks must be scored within 5 business days | No unscored risks |
| All High and Extreme risks must have treatment plans within 10 business days | No untreated critical risks |
| Residual risk must be formally accepted by the appropriate authority | No unaccepted residual risks |
| Risk register must be reviewed at least monthly | No stale register |
| All incidents must trigger a risk register review within 48 hours | No unlinked incidents |
| Every AI system must have at least one associated risk assessment | No unassessed AI systems |
| Risk treatment effectiveness must be verified within 30 days of implementation | No unverified treatments |

---

## 12. Related Documents

- [AI Management System](AI_MANAGEMENT_SYSTEM.md)
- [AI Impact Assessment](AI_IMPACT_ASSESSMENT.md)
- [Control Catalog](CONTROL_CATALOG.md)
- [Evidence Register](EVIDENCE_REGISTER.md)
- [Corrective Actions](CORRECTIVE_ACTIONS.md)
- [Management Review](MANAGEMENT_REVIEW.md)

---

*This document is structured for alignment with ISO/IEC 23894:2023 (Guidance on AI Risk Management). ProjectOS does not claim ISO certification. This register is designed to provide audit-friendly risk documentation that supports organizations pursuing formal AI governance maturity.*
