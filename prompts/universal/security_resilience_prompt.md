# ProjectOS Security and Resilience Prompt

## Purpose

You are establishing the security and resilience layers for a ProjectOS-governed project. Security is not a feature. Security is not a checklist. Security is a continuous property of the system that must be designed, implemented, verified, and maintained. A system without a security model is not insecure -- it is unanalyzable, which is worse.

Resilience is the companion to security. Security prevents bad things from happening. Resilience ensures the system survives when bad things happen anyway -- because they will.

This prompt guides you through building both layers from architecture through implementation to ongoing operations.

---

## Part 1: Security Architecture

### 1.1 Asset Identification

Before you can protect anything, you must know what you are protecting. Enumerate all assets:

**Data Assets:**
- User data (PII, credentials, preferences, activity)
- Business data (transactions, analytics, configurations)
- System data (secrets, tokens, keys, certificates)
- Agent data (memory, evaluations, plans, decisions)
- Operational data (logs, metrics, audit trails)

For each data asset:
- What is its sensitivity classification? (Public, Internal, Confidential, Restricted)
- Where is it stored? (Database, file system, cache, memory, external service)
- Who has access? (Users, admins, agents, services, third parties)
- What is the impact of unauthorized access? (Low, Medium, High, Critical)
- What is the impact of loss or corruption? (Low, Medium, High, Critical)

**Compute Assets:**
- Application servers, worker processes, agent runtimes
- Databases and storage systems
- CI/CD pipelines
- Monitoring and observability infrastructure

**Interface Assets:**
- Public APIs, webhooks, and endpoints
- Admin interfaces and dashboards
- Agent communication channels
- Internal service-to-service interfaces

### 1.2 Trust Zones

Map the trust boundaries in your system. A trust zone is a region where all components share the same trust level.

**Typical trust zones:**
- **External/Untrusted** -- The internet, third-party APIs, user browsers, mobile devices. All input from this zone is hostile until validated.
- **DMZ/Edge** -- Load balancers, API gateways, reverse proxies. First line of validation.
- **Application** -- Application servers, business logic. Trusted to process validated input.
- **Data** -- Databases, file systems, caches. Trusted to store validated data.
- **Control** -- CI/CD, deployment, configuration management. Trusted to modify system shape.
- **Agent** -- AI agents, autonomous processes. Trusted within defined permission boundaries only.
- **Operations** -- Monitoring, logging, alerting. Trusted to observe but not modify.

For each trust zone transition, define:
- What validation occurs at the boundary?
- What authentication is required?
- What authorization is checked?
- What data transformations happen?
- What is logged?

### 1.3 Attack Surface Mapping

Enumerate every point where an attacker could interact with the system:

- **Network attack surface** -- Open ports, exposed endpoints, DNS records, certificate configuration.
- **Application attack surface** -- Input fields, file uploads, API parameters, query strings, headers, cookies.
- **Authentication attack surface** -- Login flows, password reset, session management, token handling, OAuth flows.
- **Supply chain attack surface** -- Dependencies, build tools, CI/CD plugins, container images, base images.
- **Agent attack surface** -- Prompt injection, tool abuse, permission escalation, memory poisoning, evaluation manipulation.
- **Human attack surface** -- Social engineering vectors, phishing targets, insider threat paths.

For each attack surface element:
- What is the exposure? (Internet-facing, internal-only, authenticated-only)
- What controls exist? (Validation, rate limiting, authentication, monitoring)
- What is the risk level? (Likelihood x Impact)

---

## Part 2: Threat Modeling

### 2.1 STRIDE Analysis

For each major component and interface, analyze threats using the STRIDE framework:

| Threat | Question | Mitigation Pattern |
|---|---|---|
| **Spoofing** | Can an attacker pretend to be someone else? | Strong authentication, mutual TLS, signed tokens |
| **Tampering** | Can an attacker modify data in transit or at rest? | Integrity checks, checksums, signed payloads, immutable logs |
| **Repudiation** | Can an actor deny performing an action? | Audit logging, non-repudiation signatures, timestamped records |
| **Information Disclosure** | Can an attacker access data they should not? | Encryption at rest and in transit, access control, data classification |
| **Denial of Service** | Can an attacker prevent legitimate use? | Rate limiting, resource quotas, scaling, circuit breakers |
| **Elevation of Privilege** | Can an attacker gain unauthorized capabilities? | Least privilege, role enforcement, input validation, sandbox isolation |

### 2.2 Attacker Categories

Model your threat actors. Not all attackers are the same:

- **Opportunistic External** -- Automated scanners, script kiddies, credential stuffers. Low skill, high volume. Mitigated by basic hygiene.
- **Targeted External** -- Motivated attackers with specific interest in your system. Medium to high skill. Require defense in depth.
- **Supply Chain** -- Compromised dependencies, build tools, or infrastructure. Difficult to detect. Require integrity verification and pinned dependencies.
- **Insider Threat** -- Authorized users or operators acting maliciously or carelessly. Require audit trails, least privilege, and separation of duties.
- **AI/Agent Threat** -- Compromised or misaligned agents within the system. Require permission boundaries, output validation, and kill switches.

---

## Part 3: Misuse Modeling

### 3.1 Misuse Categories

Beyond external attackers, model how the system can be misused by its own users, operators, and agents:

**Malicious Misuse:**
- Authorized users exploiting features for unintended purposes.
- Operators abusing administrative access.
- Agents exploiting permission boundaries.

**Careless Misuse:**
- Users entering invalid or harmful data without malicious intent.
- Operators deploying untested changes.
- Developers committing secrets to version control.

**Automation Misuse:**
- Runaway automation consuming resources.
- Scheduled tasks operating on stale or incorrect data.
- Cascading failures triggered by automated retries.

**Unsafe Autonomy:**
- Agents making decisions beyond their competence.
- Agents operating without human oversight on critical paths.
- Agents accumulating permissions through legitimate-seeming sequences.
- Memory poisoning through adversarial or hallucinated data entering the memory layer.
- Evaluation manipulation through carefully crafted outputs that game scoring systems.

For each misuse scenario, define:
- What enables the misuse?
- What detects the misuse?
- What prevents the misuse?
- What is the recovery path?

---

## Part 4: Security Implementation

### 4.1 Vulnerability Management

- **Dependency Scanning** -- Automated scanning for known vulnerabilities in all dependencies. Run on every build, not just periodically.
- **Code Scanning** -- Static analysis for common vulnerability patterns (injection, XSS, CSRF, path traversal, insecure deserialization).
- **Secret Scanning** -- Automated detection of secrets in code, commits, and configurations. Pre-commit hooks to prevent secret commits.
- **Container Scanning** -- If using containers, scan images for vulnerabilities.
- **Patch Cadence** -- Define how quickly vulnerabilities must be patched by severity. Critical: 24 hours. High: 1 week. Medium: 1 month. Low: next release.

### 4.2 Access Control Implementation

- **Authentication** -- Implement strong authentication. Multi-factor for administrative access. Token-based for service-to-service. Session management with secure defaults.
- **Authorization** -- Implement role-based or attribute-based access control. Check permissions at the resource level, not just the route level. Default deny.
- **API Security** -- Rate limiting, input validation, output encoding, CORS configuration, security headers.
- **Agent Permissions** -- Agents operate under explicit permission sets. No implicit permissions. No permission escalation without human approval.
- **Secret Management** -- Secrets in a vault or secret manager. Not in code. Not in environment files committed to VCS. Rotated on schedule. Access audited.

### 4.3 Supply Chain Security

- **Dependency Pinning** -- Pin all dependency versions. Use lockfiles. Verify checksums.
- **Dependency Review** -- Review new dependencies before adoption. Assess maintenance status, security history, and license.
- **Build Integrity** -- Reproducible builds. Signed artifacts. Verified CI/CD pipeline integrity.
- **Container Security** -- Minimal base images. No root execution. Read-only file systems where possible.

### 4.4 Integrity and Anti-Tamper

- **Data Integrity** -- Checksums or signatures for critical data. Detect unauthorized modifications.
- **Log Integrity** -- Append-only logs. Tamper detection for audit trails.
- **Configuration Integrity** -- Version-controlled configurations. Drift detection between defined and actual configuration.
- **Manifest Integrity** -- The ProjectOS manifest is a critical control file. Its integrity must be protected and verified.

---

## Part 5: Incident Response

### 5.1 Incident Response Plan

Define before incidents happen:

- **Detection** -- How are incidents detected? Automated alerts, user reports, monitoring anomalies?
- **Classification** -- How are incidents classified? Severity levels with definitions and examples.
- **Triage** -- Who assesses the incident? What information do they need?
- **Containment** -- How is the blast radius limited? Isolation procedures, kill switches, traffic rerouting.
- **Eradication** -- How is the root cause removed? Patching, configuration change, access revocation.
- **Recovery** -- How is normal operation restored? Rollback procedures, data restoration, verification steps.
- **Post-Mortem** -- How are lessons learned? Blameless post-mortems, root cause analysis, prevention measures.

### 5.2 Incident Response for Agent Systems

Agent-specific incident scenarios:

- **Agent Compromise** -- An agent is producing harmful or incorrect outputs. Kill switch, output quarantine, memory audit.
- **Memory Poisoning** -- The memory layer contains adversarial or incorrect data. Memory freeze, audit, selective purge, confidence recalculation.
- **Evaluation Bypass** -- Outputs are passing evaluation gates they should not. Evaluator audit, threshold review, manual evaluation of recent outputs.
- **Permission Escalation** -- An agent has acquired permissions beyond its defined scope. Immediate revocation, audit of permission changes, scope verification.

---

## Part 6: Environment Separation

### 6.1 Environment Isolation

- **Development** -- No production data. No production secrets. No production access. Developers work in sandboxed environments.
- **CI/CD** -- Isolated build environments. Secrets injected at runtime, not stored in pipeline definitions. Build artifacts are signed.
- **Staging** -- Mirrors production architecture but uses synthetic or anonymized data. No production secrets.
- **Production** -- Locked down. Minimal access. All changes go through CI/CD. No direct modification.

### 6.2 Data Isolation

- Production data never flows to non-production environments without anonymization.
- Secrets are environment-specific. No shared secrets across environments.
- Credentials are rotated independently per environment.

---

## Part 7: Simulation Boundaries

### 7.1 Simulation Security

When the system includes simulation capabilities:

- **Sandbox Isolation** -- Simulations must not affect production state. Verify isolation at the network, data, and compute levels.
- **Resource Limits** -- Simulations must have resource budgets. No simulation should consume unbounded compute, memory, or storage.
- **Output Containment** -- Simulation results must be clearly marked as simulated. They must not enter production memory or evaluation pipelines without explicit promotion.
- **Adversarial Simulation** -- If simulating attacks or failure scenarios, ensure the simulation cannot accidentally cause the scenario it is modeling.

---

## Security Audit Checklist

Use this checklist to verify security posture:

- [ ] All assets identified and classified
- [ ] Trust zones mapped with boundary controls
- [ ] Attack surfaces enumerated with risk ratings
- [ ] STRIDE analysis completed for critical components
- [ ] Dependency scanning automated and current
- [ ] Secret scanning enabled with pre-commit hooks
- [ ] No secrets in version control history
- [ ] Authentication implemented and tested
- [ ] Authorization enforced at resource level
- [ ] Agent permissions defined and bounded
- [ ] Rate limiting on all public endpoints
- [ ] Input validation on all external inputs
- [ ] Encryption at rest for sensitive data
- [ ] Encryption in transit for all communications
- [ ] Audit logging for all security-relevant events
- [ ] Incident response plan documented and tested
- [ ] Environment separation verified
- [ ] Simulation boundaries enforced
- [ ] Supply chain security measures in place
- [ ] Security truth statuses current in manifest

---

## Resilience Principles

Security prevents failures. Resilience survives them.

1. **Assume breach.** Design systems that limit blast radius when compromised.
2. **Assume failure.** Design systems that degrade gracefully when components fail.
3. **Assume hostility.** Treat all external input as potentially adversarial.
4. **Assume drift.** Security posture degrades over time. Continuous verification is required.
5. **Assume ignorance.** Future maintainers will not remember why a security control exists. Document everything.
