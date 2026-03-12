# Secrets Policy

> ProjectOS Singular Universal Core Framework -- Secrets Policy Document

## Purpose

This document defines the operational policy for managing secrets within the ProjectOS ecosystem. It specifies what constitutes a secret, how secrets must be stored, when they must be rotated, how to detect leaked secrets, and the incident response process for secret compromise.

A secret is any piece of information that, if disclosed to an unauthorized party, could be used to gain access, impersonate an identity, decrypt data, or otherwise compromise system security.

---

## Required Sections

Every revision of this document must contain:

1. Secret Definition and Classification
2. Storage Requirements
3. Rotation Policy
4. Scanning Requirements
5. Incident Response for Leaked Secrets
6. Secret Lifecycle Management
7. Agent Secret Handling

---

## How to Update This Document

1. Propose changes via pull request with the label `secrets-policy`.
2. Changes to rotation schedules or storage requirements require security-designated reviewer approval.
3. New secret categories must include classification, storage requirement, rotation schedule, and owner.
4. After merge, verify that all secret management tooling reflects the updated policy.

**Last Reviewed:** 2026-03-12
**Revision:** 1.0

---

## Minimum Standards

- No secret may ever be stored in source code, including configuration files checked into version control.
- All secrets must be stored in an approved secret management system.
- All secrets must have a defined rotation schedule.
- Secret scanning must run on every commit and in CI/CD pipelines.
- Leaked secrets must be rotated within the defined SLA (see incident response section).

---

## 1. Secret Definition and Classification

### What Counts as a Secret

| Category | Examples | Classification |
|----------|----------|----------------|
| Authentication Credentials | Passwords, passphrases, bearer tokens | Restricted |
| API Keys | Third-party API keys, internal service API keys | Restricted |
| Cryptographic Keys | Encryption keys, signing keys, TLS private keys | Restricted |
| Certificates | TLS certificates with private keys, code signing certificates | Restricted |
| Database Credentials | Connection strings with passwords, database user credentials | Restricted |
| Cloud Provider Credentials | AWS access keys, GCP service account keys, Azure client secrets | Restricted |
| OAuth Secrets | Client secrets, refresh tokens | Restricted |
| Webhook Secrets | HMAC signing secrets for webhook verification | Confidential |
| Session Secrets | Session signing keys, JWT signing keys | Restricted |
| Recovery Codes | MFA recovery codes, backup access codes | Restricted |
| Internal Tokens | Agent orchestrator tokens, inter-service tokens | Confidential |

### What Does NOT Count as a Secret (but still requires care)

| Item | Classification | Handling |
|------|---------------|----------|
| Public API keys (read-only, rate-limited) | Internal | May be in code if scoped and rate-limited; prefer environment injection |
| Public certificates (no private key) | Public | May be distributed openly |
| Non-sensitive configuration | Internal | Store in config management, version controlled |
| Feature flags | Internal | Store in config management |

---

## 2. Storage Requirements

### Approved Storage

| Storage Type | Approved For | Requirements |
|-------------|-------------|--------------|
| Secret Manager (Vault, AWS Secrets Manager, etc.) | All secrets | Encrypted at rest, access-logged, policy-controlled |
| CI/CD Platform Secret Store | CI/CD pipeline secrets | Scoped to pipeline, not visible in logs, rotatable |
| Hardware Security Module (HSM) | Root keys, signing keys | FIPS-validated, tamper-evident |
| Encrypted Environment Variables (from secret manager) | Application runtime secrets | Injected at deploy time, not persisted to disk |

### Prohibited Storage

| Storage Location | Status | Reason |
|-----------------|--------|--------|
| Source code (any file in version control) | Prohibited | Persists in git history, difficult to fully remove |
| Configuration files in version control | Prohibited | Same as source code |
| Unencrypted environment files (.env committed to repo) | Prohibited | Plaintext in version control |
| Application logs | Prohibited | Logs are widely accessible and often retained |
| Error messages or stack traces | Prohibited | May be exposed to users or monitoring systems |
| Chat messages or documentation | Prohibited | Shared broadly, difficult to revoke |
| Clipboard or shared documents | Prohibited | No access control, no audit trail |
| Browser local storage or cookies | Prohibited for long-lived secrets | Client-side storage is vulnerable to XSS |
| Agent context or conversation history | Prohibited | Agent context may be logged, shared, or leaked through tool calls |

### Storage Access Controls

- Access to the secret store is restricted by role (see ACCESS_CONTROL.md).
- Every secret read and write is logged with identity, timestamp, and secret identifier (not value).
- Secret store access requires authentication via the system's identity provider.
- No human should have standing read access to production secrets -- access is just-in-time and audited.

---

## 3. Rotation Policy

### Rotation Schedules

| Secret Category | Rotation Frequency | Rotation Method | Grace Period |
|----------------|-------------------|-----------------|--------------|
| Database credentials | 90 days | Automated rotation with dual-credential support | 7 days |
| API keys (third-party) | 90 days or per provider policy | Manual rotation with provider, update in secret manager | 7 days |
| API keys (internal) | 90 days | Automated rotation | 7 days |
| TLS certificates | 60 days (or before expiry, whichever is sooner) | Automated renewal (ACME or equivalent) | 14 days before expiry |
| Signing keys | 180 days | Planned rotation with key overlap period | 30 days |
| OAuth client secrets | 90 days | Manual rotation with provider | 7 days |
| Webhook secrets | 90 days | Automated rotation with consumer notification | 7 days |
| CI/CD tokens | 30 days | Automated rotation | 3 days |
| Agent orchestrator tokens | Per-task (no standing tokens) | Generated per task, revoked on completion | None (immediate revocation) |
| Session signing keys | 30 days | Automated rotation with overlap period | 7 days |

### Rotation Principles

1. **Automated rotation is preferred.** Manual rotation is a fallback, not a default.
2. **Rotation must not cause downtime.** Use dual-credential patterns (old and new valid simultaneously during rotation window).
3. **Rotation failures are alerts.** Failed rotation attempts must trigger operational alerts.
4. **Post-rotation verification.** After rotation, verify that the new secret is functional and the old secret is revoked.

---

## 4. Scanning Requirements

### Pre-Commit Scanning

- Secret scanning hooks must be installed in all developer environments.
- Scans must run before every commit using tools aligned with the project's secret patterns.
- Blocked commits must provide clear guidance on how to remediate.

### CI/CD Pipeline Scanning

- Every CI/CD pipeline must include a secret scanning step.
- Scanning must cover: source code, configuration files, build artifacts, container images, and documentation.
- Pipeline must fail if secrets are detected.
- Scan results are logged and reported.

### Repository Scanning

- All repositories must have automated secret scanning enabled.
- Historical scanning must be performed on repository initialization and periodically thereafter.
- Detected secrets in git history must be treated as leaked (rotation required).

### Container and Artifact Scanning

- Container images must be scanned for embedded secrets before push to registry.
- Build artifacts must not contain secrets.
- Environment variable inspection in running containers is restricted to security operators.

### Scan Coverage Requirements

| Scan Type | Frequency | Coverage | Failure Action |
|-----------|-----------|----------|----------------|
| Pre-commit hook | Every commit | Changed files | Block commit |
| CI/CD pipeline scan | Every pipeline run | All pipeline-accessible files | Fail pipeline |
| Repository scan | Daily | Full repository including history | Alert + ticket |
| Container scan | Every image build | Full image layers | Block push to registry |
| Runtime scan | Weekly | Running application configs (non-secret sampling) | Alert + ticket |

---

## 5. Incident Response for Leaked Secrets

### Leak Classification

| Severity | Description | Example | Response SLA |
|----------|-------------|---------|-------------|
| P1 - Critical | Production secret exposed publicly | Production database password in public GitHub repo | Rotate within 1 hour |
| P2 - High | Production secret exposed internally | Production API key in internal logs | Rotate within 4 hours |
| P3 - Medium | Non-production secret exposed | Staging database password in commit history | Rotate within 24 hours |
| P4 - Low | Non-sensitive token exposed | Read-only public API key in documentation | Rotate within 7 days |

### Leak Response Procedure

1. **Detect.** Secret leak detected via scanning, alert, or manual report.
2. **Classify.** Determine severity based on the table above.
3. **Contain.** If the leak is public, immediately revoke the exposed secret. If internal, assess exposure scope.
4. **Rotate.** Generate a new secret and deploy it to all consumers.
5. **Revoke.** Confirm the old secret is no longer valid.
6. **Investigate.** Determine how the leak occurred, what data may have been accessed, and the exposure window.
7. **Remediate.** Fix the root cause (remove from code, update scanning rules, retrain if needed).
8. **Document.** Record the incident in the incident log (see INCIDENT_RESPONSE.md).
9. **Review.** Post-incident review to improve prevention and detection.

### Leak Evidence Preservation

- Capture the leaked secret's location (URL, file path, log entry) before remediation.
- Record the exposure window (earliest possible exposure to revocation).
- Preserve access logs for the compromised credential during the exposure window.
- Document all actions taken in the incident timeline.

---

## 6. Secret Lifecycle Management

### Secret Lifecycle Stages

```
Creation --> Storage --> Distribution --> Usage --> Rotation --> Revocation --> Destruction
```

| Stage | Requirements |
|-------|-------------|
| Creation | Generated with cryptographically secure methods, sufficient entropy |
| Storage | Stored in approved secret manager, encrypted at rest, access-logged |
| Distribution | Injected at runtime, never transmitted in plaintext over untrusted channels |
| Usage | Accessed via secret manager API, never cached in plaintext on disk |
| Rotation | Per rotation schedule, automated where possible, verified post-rotation |
| Revocation | Old secret invalidated, all consumers updated, revocation logged |
| Destruction | Secret permanently deleted from all storage, deletion logged |

---

## 7. Agent Secret Handling

Agents require special secret handling due to their autonomous nature and the risk of secret leakage through tool calls and outputs.

### Agent Secret Rules

1. **No standing secret access.** Agents receive secrets per-task, injected by the orchestrator.
2. **Agents cannot read secrets directly.** Secrets are injected into the agent's execution context, not fetched by the agent.
3. **Agent outputs are filtered.** All agent outputs are scanned for secret patterns before being returned to users or logged.
4. **Agent tool calls are inspected.** Outbound API calls from agents are inspected to ensure secrets are not included in request bodies, URLs, or headers where they should not appear.
5. **Agent secrets are revoked on task completion.** When a task ends, all secrets issued to the agent are revoked.
6. **Agent conversation history does not contain secrets.** If a secret appears in agent context, it is redacted before any persistence or logging.

---

## Cross-References

| Document | Relationship |
|----------|-------------|
| SECURITY_ARCHITECTURE.md | Secret handling architecture that this policy implements |
| ACCESS_CONTROL.md | Roles that govern secret store access |
| VULNERABILITY_MANAGEMENT.md | Secret scanning as part of vulnerability management |
| INCIDENT_RESPONSE.md | Incident process for secret leaks |
| AGENT_PERMISSION_MATRIX.md | Agent secret access permissions |
| SUPPLY_CHAIN_SECURITY.md | Secrets related to supply chain verification (signing keys, registry tokens) |

---

*This document governs all secret handling within ProjectOS. No secret may be created, stored, distributed, or rotated outside the processes defined here.*
