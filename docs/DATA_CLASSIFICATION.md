# Data Classification

> ProjectOS Singular Universal Core Framework -- Data Classification Document

## Purpose

This document defines the data classification model for the ProjectOS ecosystem. It establishes classification levels, handling requirements, labeling standards, and lifecycle management for all data created, processed, stored, or transmitted within the system. Every piece of data in ProjectOS must be classifiable according to this model, and its handling must conform to the requirements of its classification level.

Data classification is the foundation for access control decisions, encryption requirements, retention policies, and agent permission boundaries.

---

## Required Sections

Every revision of this document must contain:

1. Classification Levels
2. Classification Criteria
3. Handling Requirements by Level
4. Labeling and Marking
5. Data Lifecycle by Classification
6. Agent Data Handling Rules
7. Classification Disputes and Escalation

---

## How to Update This Document

1. Propose changes via pull request with the label `data-classification`.
2. Changes to classification levels or handling requirements require security-designated reviewer approval.
3. New data types must be classified before they enter the system.
4. After merge, notify all data owners and update enforcement systems.

**Last Reviewed:** 2026-03-12
**Revision:** 1.0

---

## Minimum Standards

- All data must be classifiable according to the levels defined here.
- Data without an explicit classification must be treated as Confidential until classified.
- Classification must be assigned at data creation and reviewed when data usage changes.
- Handling requirements are mandatory, not advisory.
- Agent access to data is governed by classification level (see AGENT_PERMISSION_MATRIX.md).

---

## 1. Classification Levels

| Level | Name | Description | Example Data |
|-------|------|-------------|-------------|
| **L1** | Public | Data intended for unrestricted distribution. Disclosure causes no harm. | Public documentation, open-source code, public API schemas, marketing materials |
| **L2** | Internal | Data intended for internal use. Disclosure is undesirable but not harmful. | Internal documentation, architecture diagrams, non-sensitive configuration, internal metrics |
| **L3** | Confidential | Data whose disclosure would cause harm to the organization, users, or partners. | User PII, business financials, internal communications, proprietary algorithms, customer data |
| **L4** | Restricted | Data whose disclosure would cause severe harm. Highest protection required. | Encryption keys, signing keys, credentials, security audit findings, vulnerability details (pre-patch), legal holds |

### Classification Hierarchy

```
L4 Restricted (highest protection)
  |
L3 Confidential
  |
L2 Internal
  |
L1 Public (lowest protection)
```

Higher classification levels inherit all handling requirements of lower levels plus additional controls.

---

## 2. Classification Criteria

Use the following criteria to determine the appropriate classification level for data.

### Decision Matrix

| Question | If Yes | If No |
|----------|--------|-------|
| Is this data intended for public consumption? | L1 (Public) | Continue |
| Would disclosure embarrass the organization but cause no material harm? | L2 (Internal) | Continue |
| Would disclosure cause material harm to users, the organization, or partners? | L3 (Confidential) | Continue |
| Would disclosure cause severe harm, legal liability, or compromise system security? | L4 (Restricted) | Re-evaluate (default: L3) |

### Category-Specific Classification

| Data Category | Default Classification | Notes |
|--------------|----------------------|-------|
| Open-source code | L1 Public | Code that is or will be publicly released |
| Internal source code | L2 Internal | Proprietary application code |
| Security-sensitive code (auth, crypto) | L3 Confidential | Code that reveals security implementation details |
| User-provided content | L3 Confidential | Content created or uploaded by users |
| User identity data (PII) | L3 Confidential | Names, emails, phone numbers, addresses |
| User authentication data | L4 Restricted | Password hashes, MFA seeds, session tokens |
| Financial data | L3 Confidential (minimum) | May be L4 depending on content |
| Health data | L4 Restricted | Subject to additional regulatory requirements |
| Cryptographic keys | L4 Restricted | Encryption, signing, TLS private keys |
| API keys and tokens | L4 Restricted | Credentials for system access |
| Audit logs | L3 Confidential | Contains access patterns and identity information |
| Security findings (pre-patch) | L4 Restricted | Vulnerability details before remediation |
| Security findings (post-patch) | L2 Internal | Vulnerability details after remediation |
| System metrics | L2 Internal | Performance and operational metrics |
| Model weights | L3 Confidential | Proprietary trained model artifacts |
| Training data | L3 Confidential (minimum) | May be L4 if contains PII or sensitive content |
| Evaluation results | L2 Internal | Model and workflow evaluation metrics |
| Business strategy | L3 Confidential | Strategic plans, competitive analysis |
| Legal communications | L4 Restricted | Attorney-client privileged communications |
| Incident reports | L3 Confidential | Security incident details and response |

---

## 3. Handling Requirements by Level

### Summary Table

| Requirement | L1 Public | L2 Internal | L3 Confidential | L4 Restricted |
|-------------|-----------|-------------|------------------|----------------|
| Encryption at rest | Optional | Recommended | Required | Required (strong encryption) |
| Encryption in transit | HTTPS | HTTPS/TLS | TLS 1.2+ required | TLS 1.3 required |
| Access control | None | Authentication required | Role-based, need-to-know | Named-individual access, MFA |
| Logging | Optional | Access logged | Access logged, read/write logged | All access logged, real-time alerting |
| Retention | No restrictions | Per retention schedule | Per retention schedule, secure deletion | Per retention schedule, cryptographic deletion |
| Sharing | Unrestricted | Internal only | Need-to-know, approved recipients | Named individuals only, approval required |
| Backup | Standard | Standard | Encrypted backups | Encrypted backups, separate backup access control |
| Disposal | No requirements | Standard deletion | Secure deletion (overwrite) | Cryptographic deletion, certificate of destruction |
| Agent access | Allowed | Allowed (authenticated) | Per-task grant required | Pre-approved workflow only |
| Environment | Any | Any (authenticated) | Production, staging (with controls) | Production only (exceptions require approval) |

### Detailed Handling Requirements

#### L1 -- Public

- No special handling required.
- May be shared freely.
- May exist in any environment.
- Agents can access without special grants.

#### L2 -- Internal

- Must not be shared outside the organization without approval.
- Must be accessed only by authenticated identities.
- Access should be logged for audit purposes.
- Agents must be authenticated to access.
- Must not be stored on personal devices without organizational MDM or equivalent controls.

#### L3 -- Confidential

- Must be encrypted at rest using approved encryption methods.
- Must be transmitted only over encrypted channels (TLS 1.2+).
- Access restricted to individuals with a demonstrated need-to-know.
- All access (read and write) must be logged.
- Must not be stored in non-production environments unless anonymized (see ENVIRONMENT_MODEL.md).
- Agent access requires explicit per-task grant with data owner approval.
- Must not appear in log messages, error outputs, or agent conversation history.
- Sharing outside the authorized group requires data owner approval.

#### L4 -- Restricted

- Must be encrypted at rest using strong encryption (AES-256 or equivalent).
- Must be transmitted only over TLS 1.3.
- Access restricted to named individuals with explicit authorization.
- MFA required for all access.
- All access logged with real-time alerting on anomalous access patterns.
- Must never leave the production environment (exceptions require security operator + data owner approval).
- Agent access requires pre-approved workflow signed by a security operator.
- Must not appear in any log, error output, agent context, or monitoring system.
- Sharing requires data owner + security operator approval and must be logged.
- Regular access reviews (monthly minimum).
- Disposal requires cryptographic deletion with verification.

---

## 4. Labeling and Marking

### Labeling Requirements

| Data Location | Labeling Method |
|--------------|----------------|
| Database records | Classification field in metadata table or column-level classification |
| Files | Classification tag in file metadata (extended attributes or companion metadata file) |
| API responses | Classification header in HTTP response (`X-Data-Classification: L3`) |
| Documents | Classification label in document header or footer |
| Emails | Classification in subject prefix or email header |
| Agent context | Classification tag on data items in agent context window |
| Dashboards | Classification label visible on dashboard components |
| Exports | Classification label in export metadata and filename |

### Labeling Rules

1. **Label at creation.** Data must be labeled when it enters the system.
2. **Labels persist.** Classification labels travel with data through all processing stages.
3. **Labels are inherited.** Derived data inherits the classification of its most sensitive source.
4. **Labels can be elevated.** Classification can be raised at any time by the data owner.
5. **Labels can be lowered.** Classification can only be lowered by the data owner with security operator review (for L3/L4).
6. **Unlabeled data is Confidential.** Data without a classification label is treated as L3 (Confidential) until classified.

---

## 5. Data Lifecycle by Classification

### Lifecycle Stages

| Stage | L1 Public | L2 Internal | L3 Confidential | L4 Restricted |
|-------|-----------|-------------|------------------|----------------|
| **Creation** | No restrictions | Label required | Label required, owner assigned | Label required, owner assigned, access list defined |
| **Storage** | Any storage | Authenticated storage | Encrypted storage, access-controlled | Encrypted storage, named-access, separate backup |
| **Processing** | Any environment | Authenticated environment | Controlled environment, logged processing | Production environment, logged processing, MFA access |
| **Sharing** | Unrestricted | Internal only | Need-to-know, logged | Named individuals, approved, logged |
| **Archival** | Standard | Standard | Encrypted archive, access maintained | Encrypted archive, separate access control, retention enforced |
| **Disposal** | Standard deletion | Standard deletion | Secure deletion | Cryptographic deletion, verification |

### Retention Policy Framework

| Classification | Default Retention | Extended Retention Trigger | Disposal Method |
|---------------|-------------------|--------------------------|-----------------|
| L1 Public | Indefinite (or project lifecycle) | N/A | Standard deletion |
| L2 Internal | 3 years (or project lifecycle) | Regulatory or legal hold | Standard deletion |
| L3 Confidential | Per regulatory or contractual requirement (default: 3 years) | Legal hold, regulatory requirement | Secure deletion with verification |
| L4 Restricted | Per regulatory or contractual requirement (default: 1 year active + 2 years archive) | Legal hold, regulatory requirement | Cryptographic deletion with certificate |

---

## 6. Agent Data Handling Rules

Agents require special data handling rules because of their autonomous nature and the risk of unintended data exposure.

### Agent Data Access by Classification

| Classification | Agent Access | Conditions | Output Rules |
|---------------|-------------|------------|-------------|
| L1 Public | Allowed | Standard authentication | No restrictions on output |
| L2 Internal | Allowed | Per-task authentication | Output must not leak to external systems |
| L3 Confidential | Per-task grant | Data owner approval, explicit grant | Output filtered for confidential data, no external exposure |
| L4 Restricted | Pre-approved workflow | Security operator + data owner approval, pre-signed workflow | Output strictly filtered, no persistence beyond task, no external exposure |

### Agent Output Filtering

When an agent processes classified data, its outputs must be filtered:

| Rule | Description |
|------|-------------|
| No upward leakage | Agent output classification must not exceed the classification of the data accessed |
| PII redaction | Agent outputs are scanned for PII patterns and redacted before display or logging |
| Secret detection | Agent outputs are scanned for secret patterns and blocked before display |
| Classification tagging | Agent outputs carry a classification tag derived from input data classification |
| External call filtering | Outbound API calls from agents are inspected for classified data in request bodies |

### Agent Data Handling Prohibitions

1. Agents must not store classified data (L3/L4) beyond their task scope.
2. Agents must not include classified data in their conversation history persistence.
3. Agents must not transmit classified data to external services unless explicitly authorized in a pre-approved workflow.
4. Agents must not aggregate classified data from multiple sources without explicit authorization.
5. Agents must not downgrade data classification labels.

---

## 7. Classification Disputes and Escalation

### When Classification is Disputed

1. **Data creator** proposes initial classification.
2. **Data owner** reviews and approves or adjusts.
3. If disputed, **security operator** (O-03) makes the determination.
4. If still disputed, **platform admin** (O-04) makes the final determination.

### Escalation Triggers

| Trigger | Action |
|---------|--------|
| Data creator and data owner disagree | Security operator arbitrates |
| Classification seems too low for the data content | Anyone can request reclassification review |
| Regulatory or legal requirement changes | Data owner initiates reclassification |
| Security incident reveals misclassification | Security operator initiates emergency reclassification |
| New data type enters the system without classification | Default to L3 (Confidential), initiate classification review |

### Reclassification Process

1. Reclassification request submitted with justification.
2. Current data owner reviews.
3. For elevation (raising classification): data owner can approve.
4. For reduction (lowering classification): security operator review required for L3/L4.
5. All affected systems and access controls updated within 48 hours of reclassification.
6. Reclassification logged in audit trail.

---

## Cross-References

| Document | Relationship |
|----------|-------------|
| SECURITY_ARCHITECTURE.md | Asset classification aligning with classifications here |
| ACCESS_CONTROL.md | Role-based access controls governed by data classification |
| AGENT_PERMISSION_MATRIX.md | Agent data access permissions by classification level |
| ENVIRONMENT_MODEL.md | Data handling rules by environment and classification |
| SECRETS_POLICY.md | Secrets as L4 Restricted data |
| SAFE_ACTIONS_MATRIX.md | Action classification informed by data classification |
| INTEGRITY_POLICY.md | Integrity requirements by data classification level |

---

*This document defines how data is classified and handled within ProjectOS. Every piece of data must be classified, and its handling must conform to the requirements of its classification level.*
