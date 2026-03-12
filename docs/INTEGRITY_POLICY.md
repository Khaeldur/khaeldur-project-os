# Integrity Policy

> ProjectOS Singular Universal Core Framework -- Integrity Policy Document

## Purpose

This document defines the integrity verification model for the ProjectOS ecosystem. Integrity means that data, code, configuration, and artifacts have not been tampered with, corrupted, or modified without authorization. This policy establishes the mechanisms for detecting and preventing unauthorized changes across all system components.

Integrity is a continuous property, not a point-in-time check. The controls defined here must run continuously or on a defined schedule to maintain confidence that the system is operating on verified, untampered inputs.

---

## Required Sections

Every revision of this document must contain:

1. Artifact Hashing
2. Configuration Drift Checks
3. Audit Log Integrity
4. Model and Dataset Manifest Checks
5. Integrity Monitoring and Alerting
6. Integrity Incident Response

---

## How to Update This Document

1. Propose changes via pull request with the label `integrity-policy`.
2. Changes to hashing algorithms or integrity check schedules require security-designated reviewer approval.
3. New artifact types must include: artifact category, hashing method, verification schedule, and owner.
4. After merge, verify that all integrity monitoring configurations reflect the updated policy.

**Last Reviewed:** 2026-03-12
**Revision:** 1.0

---

## Minimum Standards

- All production artifacts must have a verifiable integrity hash.
- Configuration drift must be detected within 1 hour of occurrence.
- Audit logs must use tamper-evident storage (append-only with integrity chaining).
- Model artifacts must have a checksum manifest verified before every deployment.
- Integrity check failures must generate immediate alerts.

---

## 1. Artifact Hashing

Every artifact that is built, stored, or deployed must have a cryptographic hash for integrity verification.

### Hashing Requirements

| Artifact Type | Hash Algorithm | When Generated | When Verified | Storage |
|--------------|---------------|----------------|---------------|---------|
| Container images | SHA-256 (digest) | At build time | At deploy time (digest pull) | Container registry metadata |
| Binary releases | SHA-256 | At build time in CI/CD | At download / install time | Checksum file alongside release |
| Package releases | SHA-256 or registry-native | At publish time | At install time (lockfile hash) | Registry metadata, lockfile |
| Configuration bundles | SHA-256 | At bundle creation | At deployment time | Config management system |
| Database migrations | SHA-256 | At commit time | Before migration execution | Migration manifest |
| Model artifacts | SHA-256 | At training/export time | Before deployment, before inference load | Model manifest |
| Lockfiles | SHA-256 | At commit time | In CI/CD before install | Lockfile integrity check in pipeline |
| Audit log segments | SHA-256 with chain | At segment close | On read, on compliance review | Log storage metadata |

### Hash Verification Process

```
Artifact Created --> Hash Computed --> Hash Stored (alongside or in manifest) --> Artifact Transmitted --> Hash Re-Computed at Destination --> Compare --> Accept or Reject
```

### Hash Failure Response

| Failure Type | Severity | Response |
|-------------|----------|----------|
| Hash mismatch on deploy | Critical | Block deployment, alert security team, investigate |
| Hash mismatch on download | High | Reject artifact, alert, re-fetch from source |
| Missing hash for production artifact | High | Block promotion to production, generate hash retroactively |
| Hash mismatch in audit log | Critical | Preserve evidence, trigger incident response |

---

## 2. Configuration Drift Checks

Configuration drift occurs when the actual configuration of a running system diverges from the declared or expected configuration. Drift may indicate tampering, unauthorized changes, or operational errors.

### Drift Detection Scope

| Configuration Type | Declared Source | Drift Check Method | Check Frequency |
|-------------------|-----------------|-------------------|-----------------|
| Application configuration | Config-as-code in version control | Compare running config against declared config | Every deployment + hourly |
| Infrastructure configuration | Infrastructure-as-code (Terraform, Pulumi, etc.) | Plan/diff against actual state | Every deployment + daily |
| Security group / firewall rules | IaC or policy-as-code | Actual rules vs. declared rules | Hourly |
| IAM policies and roles | Policy-as-code | Actual policies vs. declared policies | Hourly |
| Container runtime configuration | Deployment manifests (Kubernetes, etc.) | Running state vs. declared manifests | Continuous (controller reconciliation) |
| Feature flags | Feature flag management system | Flag state vs. expected state | On change + daily audit |
| DNS and routing | IaC or declared routing tables | Actual resolution vs. expected | Hourly |

### Drift Response

| Drift Category | Severity | Response |
|---------------|----------|----------|
| Security-relevant drift (firewall, IAM, auth config) | High | Immediate alert, auto-revert if safe, manual investigation |
| Application config drift | Medium | Alert, investigate, revert or update declaration |
| Infrastructure drift | Medium | Alert, plan correction, apply in next maintenance window |
| Feature flag drift | Low | Alert, investigate, reconcile |

### Drift Prevention

1. **Immutable infrastructure preferred.** Replace rather than modify running systems.
2. **Config-as-code required.** All configuration is declared in version control.
3. **Manual changes are prohibited in production.** All production changes go through the deployment pipeline.
4. **Drift detection is automated.** No reliance on manual audits for drift detection.

---

## 3. Audit Log Integrity

Audit logs are the evidentiary foundation for security investigations, compliance, and accountability. Their integrity must be protected against tampering.

### Audit Log Integrity Requirements

| Requirement | Description |
|-------------|-------------|
| Append-only storage | Audit logs are written to append-only storage. No updates or deletes. |
| Integrity chaining | Log entries are chained using cryptographic hashes. Each entry includes the hash of the previous entry. |
| Tamper detection | Any gap, modification, or reordering of log entries is detectable by chain verification. |
| Off-site backup | Audit logs are replicated to a secondary storage system outside the primary environment's blast radius. |
| Retention | Audit logs are retained for a minimum of 1 year (or as required by applicable policy). |
| Access restriction | Audit logs reside in TZ-5 (see SECURITY_ARCHITECTURE.md). Write access is restricted to system-level emitters. Read access is restricted to security and compliance roles. |

### Log Integrity Chain

```
Entry N:
  - Timestamp
  - Event Data
  - Actor Identity
  - Hash(Entry N-1)
  - Hash(Entry N) = SHA-256(Timestamp + Event Data + Actor Identity + Hash(Entry N-1))
```

### Log Integrity Verification

| Verification Type | Frequency | Method |
|-------------------|-----------|--------|
| Chain continuity check | Hourly | Verify hash chain from latest entry to known checkpoint |
| Volume anomaly check | Hourly | Compare log volume against expected baseline |
| Gap detection | Hourly | Check for missing sequence numbers or timestamp gaps |
| Full chain verification | Daily | Verify complete hash chain from origin to current |
| Off-site comparison | Daily | Compare primary and backup log hashes |

### Log Integrity Failure Response

- Hash chain break: Critical alert, preserve both copies, investigate tampering.
- Volume anomaly: High alert, investigate log pipeline for drops or injection.
- Gap detection: High alert, investigate missing entries, check log pipeline health.

---

## 4. Model and Dataset Manifest Checks

Model artifacts and datasets require integrity verification comparable to code and infrastructure artifacts.

### Model Manifest Requirements

Every deployed model must have a manifest containing:

| Field | Description |
|-------|-------------|
| Model ID | Unique identifier for the model |
| Version | Version string or hash |
| Source | Training pipeline, provider, or repository |
| Checksum | SHA-256 hash of the model artifact |
| Training Data Checksum | SHA-256 hash of the training dataset (or dataset manifest) |
| Training Config | Hash of the training configuration used |
| Created Date | Timestamp of artifact creation |
| Validated Date | Timestamp of last validation pass |
| Validation Results | Summary of evaluation metrics at validation time |

### Dataset Manifest Requirements

| Field | Description |
|-------|-------------|
| Dataset ID | Unique identifier |
| Version | Version string or hash |
| Source | Origin (internal pipeline, external provider, public dataset) |
| Checksum | SHA-256 hash of the dataset |
| Record Count | Number of records (for data integrity verification) |
| Schema Hash | Hash of the dataset schema |
| License | License under which the dataset is used |

### Model/Dataset Verification Schedule

| Check | Frequency | Action on Failure |
|-------|-----------|-------------------|
| Manifest presence | Every deployment | Block deployment if missing |
| Checksum verification | Every deployment, every load | Block load if mismatch |
| Training data checksum | Every model update | Alert, investigate data integrity |
| Evaluation metric drift | Every deployment | Alert if metrics deviate beyond threshold |
| Schema consistency | Every dataset update | Block processing if schema changed unexpectedly |

---

## 5. Integrity Monitoring and Alerting

### Monitoring Coverage

| Monitor | Target | Alert Threshold | Alert Severity |
|---------|--------|-----------------|----------------|
| Artifact hash verification | All deployed artifacts | Any mismatch | Critical |
| Configuration drift | All production configuration | Any unauthorized change | High |
| Audit log chain integrity | Audit log storage | Any chain break | Critical |
| Model manifest verification | All deployed models | Missing manifest or hash mismatch | High |
| Lockfile integrity | All repositories | Unexpected lockfile change | High |
| File integrity monitoring | Critical system files | Any unauthorized modification | Critical |

### Alert Routing

| Severity | Notification | Response Time |
|----------|-------------|---------------|
| Critical | Immediate page to security on-call + incident channel | < 15 minutes |
| High | Alert to security team + ticket creation | < 1 hour |
| Medium | Ticket creation + team notification | < 4 hours |
| Low | Logged for review | Next business day |

---

## 6. Integrity Incident Response

Integrity violations are treated as security incidents. The response follows INCIDENT_RESPONSE.md with additional integrity-specific steps.

### Integrity-Specific Response Steps

1. **Preserve evidence.** Capture the current state of the artifact, configuration, or log before any remediation.
2. **Identify scope.** Determine what was modified, when, and the potential blast radius.
3. **Assess intent.** Determine if the modification was malicious, accidental, or due to system error.
4. **Restore integrity.** Revert to the last known-good state from a verified backup or rebuild from source.
5. **Verify restoration.** Re-run integrity checks to confirm the system is back to a verified state.
6. **Root cause analysis.** Determine how the integrity violation occurred and what controls failed.
7. **Improve controls.** Update monitoring, access controls, or processes to prevent recurrence.

---

## Cross-References

| Document | Relationship |
|----------|-------------|
| SECURITY_ARCHITECTURE.md | Assets and zones whose integrity is protected here |
| SUPPLY_CHAIN_SECURITY.md | Supply chain verification generating the hashes verified here |
| INCIDENT_RESPONSE.md | Incident process for integrity violations |
| VULNERABILITY_MANAGEMENT.md | Lockfile integrity as part of vulnerability management |
| SECRETS_POLICY.md | Signing key integrity for artifact signing |
| ENVIRONMENT_MODEL.md | Environment boundaries where drift checks are enforced |

---

*This document defines how ProjectOS verifies that its components have not been tampered with. Integrity is a continuous requirement, not a one-time check.*
