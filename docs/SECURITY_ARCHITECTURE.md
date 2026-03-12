# Security Architecture

> ProjectOS Singular Universal Core Framework -- Security Architecture Document

## Purpose

This document defines the foundational security architecture for the ProjectOS ecosystem. It establishes trust zones, asset boundaries, control surfaces, and the structural principles that all other security documents derive from. Every component, agent, workflow, and environment must operate within the boundaries defined here.

This is the root security reference. All security decisions trace back to this document.

---

## Required Sections

Every revision of this document must contain:

1. Trust Zones
2. Asset Inventory
3. Attack Surface Map
4. Control Boundaries
5. Environment Separation Model
6. Least Privilege Direction
7. Authentication and Authorization Model
8. Secret Handling Architecture
9. Dependency Boundaries

---

## How to Update This Document

1. Propose changes via pull request with the label `security-architecture`.
2. Changes require review from at least two maintainers, one of whom must hold a security-designated role.
3. Every change must include a rationale section in the PR description.
4. After merge, update the `Last Reviewed` date and increment the revision counter.
5. Notify all downstream document owners (THREAT_MODEL.md, ACCESS_CONTROL.md, ENVIRONMENT_MODEL.md) of structural changes.

**Last Reviewed:** 2026-03-12
**Revision:** 1.0

---

## Minimum Standards

- All trust zone boundaries must be explicitly defined -- implicit trust is a defect.
- Every asset must have an identified owner and a classification level (see DATA_CLASSIFICATION.md).
- Attack surfaces must be enumerated, not assumed.
- Least privilege is a direction, not a destination -- continuous tightening is expected.
- Secret handling must never rely on obscurity alone.

---

## 1. Trust Zones

Trust zones define regions of equivalent trust. Traffic and data crossing zone boundaries must be authenticated, authorized, and logged.

| Zone ID | Zone Name | Trust Level | Description |
|---------|-----------|-------------|-------------|
| TZ-0 | Public Internet | Untrusted | All external traffic, user-facing endpoints, public APIs |
| TZ-1 | Edge / Gateway | Low Trust | Load balancers, CDN nodes, WAF, API gateways |
| TZ-2 | Application Layer | Conditional Trust | Application servers, agent runtimes, workflow executors |
| TZ-3 | Data Layer | Elevated Trust | Databases, object stores, caches, search indices |
| TZ-4 | Control Plane | High Trust | Orchestration, CI/CD, secret managers, identity providers |
| TZ-5 | Audit / Compliance | Restricted | Audit logs, integrity records, compliance evidence stores |

### Zone Transition Rules

- **TZ-0 to TZ-1:** Rate limiting, TLS termination, request validation.
- **TZ-1 to TZ-2:** Authentication required. All requests carry identity context.
- **TZ-2 to TZ-3:** Authorization enforced per-operation. No direct public access.
- **TZ-2 to TZ-4:** Elevated authorization. Agent actions in TZ-4 require explicit approval gates.
- **Any to TZ-5:** Append-only access. No delete operations. Write access restricted to system-level emitters.

### Zone Boundary Enforcement

Every zone boundary must enforce:

1. **Identity verification** -- Who is making the request?
2. **Authorization check** -- Is this identity permitted this action in this zone?
3. **Payload validation** -- Does the request conform to expected schemas?
4. **Logging** -- Is the crossing recorded in the audit trail?

---

## 2. Asset Inventory

Assets are anything of value that requires protection. Each asset has an owner, a classification, and a trust zone residence.

| Asset Category | Examples | Trust Zone | Classification | Owner |
|----------------|----------|------------|----------------|-------|
| Source Code | Application repos, config-as-code | TZ-4 | Confidential | Engineering Lead |
| Secrets | API keys, tokens, certificates, signing keys | TZ-4 | Restricted | Security Lead |
| User Data | PII, preferences, activity logs | TZ-3 | Confidential / Restricted | Data Owner |
| Model Artifacts | Trained models, weights, fine-tuning data | TZ-3 | Confidential | ML Lead |
| Audit Logs | Access logs, change records, decision trails | TZ-5 | Restricted | Compliance Lead |
| Configuration | Environment configs, feature flags, policies | TZ-4 | Internal | Operations Lead |
| Agent State | Agent memory, context windows, tool results | TZ-2 | Confidential | Agent Platform Lead |
| Build Artifacts | Container images, compiled binaries, packages | TZ-4 | Internal | Release Lead |
| Documentation | Architecture docs, runbooks, policies | TZ-2 | Internal | Documentation Owner |

---

## 3. Attack Surface Map

The attack surface is the sum of all points where an unauthorized actor could attempt to interact with the system.

### External Attack Surfaces

| Surface | Entry Point | Zone | Mitigation |
|---------|-------------|------|------------|
| Public API | HTTPS endpoints | TZ-0 to TZ-1 | WAF, rate limiting, input validation, authentication |
| Web Application | Browser-facing UI | TZ-0 to TZ-1 | CSP headers, XSS protection, CSRF tokens |
| Webhook Receivers | Inbound event endpoints | TZ-0 to TZ-2 | Signature verification, IP allowlisting |
| Agent Tool Interfaces | External tool calls by agents | TZ-2 to TZ-0 | Output sanitization, action gating, approval workflows |

### Internal Attack Surfaces

| Surface | Entry Point | Zone | Mitigation |
|---------|-------------|------|------------|
| Service-to-Service Communication | Internal APIs, gRPC, message queues | TZ-2 to TZ-3 | mTLS, service mesh authorization |
| CI/CD Pipeline | Build triggers, deployment scripts | TZ-4 | Signed commits, pipeline-as-code, restricted runners |
| Secret Store Access | Vault API, environment variable injection | TZ-4 | Least privilege policies, audit logging, rotation |
| Agent Runtime | Agent execution context, tool invocations | TZ-2 | Sandboxing, permission matrix, output filtering |
| Database Access | Query interfaces, admin consoles | TZ-3 | Network segmentation, query parameterization, access logging |

### Supply Chain Attack Surfaces

| Surface | Entry Point | Mitigation |
|---------|-------------|------------|
| Package Dependencies | npm, pip, cargo registries | Lockfile governance, vulnerability scanning, provenance checks |
| Container Base Images | Docker Hub, registry pulls | Image signing, digest pinning, scanning |
| Model Downloads | Model registries, HuggingFace, etc. | Checksum verification, manifest validation |
| CI/CD Actions | GitHub Actions, pipeline plugins | Pinned versions, reviewed marketplace actions |

---

## 4. Control Boundaries

Control boundaries define where security controls are enforced. Each boundary is a decision point.

### Boundary Types

- **Network Boundary:** Firewalls, security groups, network policies.
- **Identity Boundary:** Authentication checkpoints -- where identity is established or verified.
- **Authorization Boundary:** Permission enforcement points -- where allowed actions are determined.
- **Data Boundary:** Encryption at rest/in transit boundaries, data masking points.
- **Execution Boundary:** Sandboxes, container isolation, process-level separation.
- **Approval Boundary:** Human-in-the-loop gates for dangerous or irreversible actions.

### Control Enforcement Matrix

| Boundary | Enforcement Mechanism | Failure Mode | Monitoring |
|----------|----------------------|--------------|------------|
| Network | Security groups, NACLs, service mesh | Deny by default | Flow logs, connection metrics |
| Identity | OAuth 2.0 / OIDC, mTLS, API keys | Reject unauthenticated | Auth failure alerts |
| Authorization | RBAC / ABAC policy engine | Deny by default | Authorization audit log |
| Data | TLS 1.3, AES-256 at rest | Reject unencrypted | Certificate monitoring |
| Execution | Container isolation, seccomp, AppArmor | Kill process on violation | Runtime anomaly detection |
| Approval | Workflow gates, manual confirmation | Block until approved | Pending approval alerts |

---

## 5. Environment Separation Model

Environments are isolated operational contexts. Cross-environment data flow is controlled and audited. See ENVIRONMENT_MODEL.md for the full environment specification.

### Separation Principles

1. **No production data in non-production environments** without explicit anonymization and approval.
2. **No non-production credentials with production access.**
3. **Network isolation** between environment tiers -- production, staging, dev, and sandbox cannot route to each other by default.
4. **Separate secret stores** per environment.
5. **Separate identity providers or scoped identity** per environment where feasible.

### Environment Trust Hierarchy

```
Production (highest trust, tightest controls)
  |
Staging (production-like, restricted access)
  |
Development (relaxed controls, synthetic data only)
  |
Sandbox / Eval / Red-Team (isolated, disposable, no production connectivity)
```

---

## 6. Least Privilege Direction

Least privilege is treated as a continuous improvement vector, not a binary state.

### Principles

1. **Start with zero access.** Every identity begins with no permissions.
2. **Grant minimum required.** Permissions are scoped to the narrowest necessary action, resource, and time window.
3. **Prefer temporary grants.** Time-bounded access is preferred over permanent grants.
4. **Audit and reclaim.** Unused permissions are identified and revoked on a regular cadence.
5. **Escalation requires justification.** Privilege escalation is logged, justified, and time-limited.

### Application to Agents

Agents operate under stricter least privilege constraints than human operators:

- Agents receive per-task permission grants, not role-based standing access.
- Agent tool access is scoped to the current workflow context.
- Agent write operations require explicit gating (see AGENT_PERMISSION_MATRIX.md).
- Agent actions in production environments require approval unless explicitly listed as safe (see SAFE_ACTIONS_MATRIX.md).

---

## 7. Authentication and Authorization Model

### Authentication (AuthN)

| Actor Type | AuthN Method | Token Lifetime | MFA Required |
|------------|-------------|----------------|--------------|
| Human User | OAuth 2.0 / OIDC | Session-based (configurable) | Yes (production) |
| Service Account | mTLS or signed JWT | Short-lived (< 1 hour) | N/A |
| CI/CD Pipeline | OIDC federation or scoped token | Per-job (minutes) | N/A |
| Agent Runtime | Scoped bearer token, signed by orchestrator | Per-task (minutes) | N/A |
| External Integration | API key + HMAC signature | Rotated on schedule | N/A |

### Authorization (AuthZ)

Authorization uses a layered model:

1. **Role-Based Access Control (RBAC):** Coarse-grained role assignments (admin, operator, viewer, agent).
2. **Attribute-Based Access Control (ABAC):** Fine-grained policies based on resource attributes, environment, time, and request context.
3. **Policy-as-Code:** Authorization policies are version-controlled, reviewed, and deployed through CI/CD.

### Authorization Decision Flow

```
Request --> Identity Extraction --> Role Lookup --> ABAC Policy Evaluation --> Decision (Allow/Deny) --> Audit Log
```

Every authorization decision is logged with: identity, action, resource, decision, timestamp, and policy version.

---

## 8. Secret Handling Architecture

See SECRETS_POLICY.md for operational procedures. This section defines the structural model.

### Secret Categories

| Category | Examples | Storage | Access Pattern |
|----------|----------|---------|----------------|
| Infrastructure Secrets | Database passwords, service account keys | Secret manager (Vault, AWS Secrets Manager, etc.) | Injected at runtime, never in code |
| Application Secrets | API keys, encryption keys, signing keys | Secret manager with application-scoped policies | Fetched by application at startup or per-request |
| CI/CD Secrets | Deploy keys, registry tokens, signing certificates | CI/CD platform secret store with pipeline-scoped access | Available only during pipeline execution |
| Agent Secrets | Tool API keys, external service tokens | Orchestrator-managed, per-task scoped | Injected into agent context, revoked on task completion |
| User Secrets | User passwords, personal tokens | Hashed in database (bcrypt/argon2), never stored plaintext | Verified on authentication, never retrievable |

### Secret Flow Principles

1. **Secrets never appear in source code, logs, or error messages.**
2. **Secrets are injected, not embedded.** Runtime injection via secret manager or environment variable (from secure source).
3. **Secrets have defined rotation schedules** (see SECRETS_POLICY.md).
4. **Secret access is audited.** Every read from the secret store is logged.
5. **Leaked secrets are treated as security incidents** (see INCIDENT_RESPONSE.md).

---

## 9. Dependency Boundaries

Dependencies are external code that the project trusts to execute within its boundaries. This trust must be bounded and verified.

### Dependency Trust Model

| Dependency Type | Trust Level | Verification | Update Policy |
|-----------------|-------------|--------------|---------------|
| Language Runtime | High (but verify) | Checksum verification, signed releases | Track LTS, patch within SLA |
| Direct Dependencies | Conditional | Lockfile pinning, vulnerability scanning, license check | Review changelogs, test before merge |
| Transitive Dependencies | Low | Lockfile integrity, scanning coverage | Monitor via dependency graph |
| Container Base Images | Conditional | Digest pinning, image scanning | Rebuild on base image update |
| CI/CD Plugins | Low | Version pinning, source review | Pin to commit hash, not tag |
| Model Artifacts | Conditional | Checksum manifest, provenance record | Validate before deployment |

### Dependency Boundary Rules

1. **All dependencies must be declared** -- no implicit or untracked dependencies.
2. **Lockfiles are authoritative** -- unlocked installs in CI/CD are a build failure.
3. **New dependencies require review** -- adding a dependency is a security-relevant change.
4. **Dependency updates are tested** -- automated testing gates dependency version changes.
5. **Abandoned or unmaintained dependencies are flagged** for replacement.

See SUPPLY_CHAIN_SECURITY.md for the full supply chain verification model and VULNERABILITY_MANAGEMENT.md for scanning and remediation procedures.

---

## Cross-References

| Document | Relationship |
|----------|-------------|
| THREAT_MODEL.md | Threats map to assets and zones defined here |
| MISUSE_MODEL.md | Misuse scenarios operate against the surfaces defined here |
| ACCESS_CONTROL.md | Roles and permissions implement the AuthZ model here |
| SECRETS_POLICY.md | Operational secret handling implements the architecture here |
| ENVIRONMENT_MODEL.md | Environments implement the separation model here |
| SUPPLY_CHAIN_SECURITY.md | Supply chain controls implement dependency boundaries here |
| INTEGRITY_POLICY.md | Integrity controls protect the assets defined here |
| INCIDENT_RESPONSE.md | Incidents are classified against the zones and assets here |
| SAFE_ACTIONS_MATRIX.md | Action safety is evaluated within the control boundaries here |
| AGENT_PERMISSION_MATRIX.md | Agent permissions implement least privilege direction here |

---

*This document is the security architecture root for ProjectOS. All security-relevant decisions must be traceable to the zones, boundaries, and principles defined here.*
