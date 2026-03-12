# Supply Chain Security

> ProjectOS Singular Universal Core Framework -- Supply Chain Security Document

## Purpose

This document defines the supply chain security model for the ProjectOS ecosystem. It addresses the trust, provenance, and integrity requirements for all external inputs to the system: code dependencies, model artifacts, build scripts, container images, and release artifacts. Supply chain attacks compromise the system through trusted channels, making verification at every ingestion point essential.

---

## Required Sections

Every revision of this document must contain:

1. Dependency Provenance
2. Model Source Verification
3. Script Trust
4. Image and Container Trust
5. Signed Release Direction
6. Supply Chain Inventory
7. Incident Response for Supply Chain Compromise

---

## How to Update This Document

1. Propose changes via pull request with the label `supply-chain-security`.
2. New supply chain ingestion points must include: source, verification method, trust level, and monitoring.
3. Changes to trust levels or verification methods require security-designated reviewer approval.
4. After merge, verify that all build and deployment pipelines reflect updated verification requirements.

**Last Reviewed:** 2026-03-12
**Revision:** 1.0

---

## Minimum Standards

- All direct dependencies must have a traceable provenance (known publisher, known registry).
- All container images used in production must be pulled by digest, not by mutable tag.
- All model artifacts must have a checksum manifest verified before deployment.
- All CI/CD pipeline definitions must be version-controlled and reviewed.
- Release artifacts for distribution must be signed or have a verifiable integrity chain.

---

## 1. Dependency Provenance

Dependency provenance establishes where a dependency comes from, who published it, and whether it has been tampered with.

### Provenance Requirements by Dependency Type

| Dependency Type | Registry Source | Provenance Check | Trust Verification |
|-----------------|----------------|------------------|--------------------|
| Language packages (npm, pip, cargo, etc.) | Official registry | Lockfile pinning, checksum verification | Publisher identity (where available), download count, maintenance status |
| Internal packages | Private registry / monorepo | Internal build provenance, signed artifacts | Internal CI/CD attestation |
| Container base images | Trusted registry (official images, verified publishers) | Digest pinning, image signing verification | Publisher verification, vulnerability scan |
| System packages | OS vendor repositories | Package signature verification | GPG key verification |
| CI/CD actions/plugins | Official marketplace or pinned source | Commit hash pinning (not tag) | Reviewed and approved action list |

### Dependency Evaluation Criteria

Before adding a new dependency, evaluate:

| Criterion | Minimum Threshold | Assessment Method |
|-----------|-------------------|-------------------|
| Maintenance status | Active maintenance within last 6 months | Commit history, release cadence |
| Known vulnerabilities | No unpatched critical/high CVEs | Vulnerability database check |
| License compatibility | Compatible with project license | Automated license scan |
| Publisher identity | Known, verifiable publisher or organization | Registry profile, linked source repo |
| Transitive dependency count | Reasonable for the functionality provided | Dependency tree analysis |
| Code review | Source code reviewed for unexpected behavior | Manual or automated code inspection for new, unfamiliar packages |

### Dependency Addition Process

1. **Evaluate.** Assess the dependency against the criteria above.
2. **Propose.** Add the dependency in a pull request with justification.
3. **Review.** At least one reviewer evaluates the dependency choice.
4. **Scan.** Automated scanning verifies no known vulnerabilities or license issues.
5. **Lock.** Lockfile is updated and committed with the dependency addition.
6. **Monitor.** Dependency is added to continuous vulnerability monitoring.

---

## 2. Model Source Verification

AI/ML model artifacts are supply chain inputs that require verification comparable to code dependencies.

### Model Artifact Requirements

| Requirement | Description |
|-------------|-------------|
| Source identification | Every model must have a documented source (registry, organization, repository) |
| Checksum manifest | Every model artifact must have a SHA-256 checksum manifest |
| Version tracking | Model versions must be tracked in a manifest file alongside code |
| Provenance record | Model training data sources, training process, and fine-tuning history must be documented |
| Integrity verification | Checksum is verified on download and before deployment |
| License verification | Model license must be verified as compatible with intended use |

### Model Verification Workflow

```
Model Source --> Download --> Checksum Verification --> Vulnerability/Safety Scan --> Staging Deployment --> Validation Testing --> Production Deployment
```

### Model Trust Levels

| Trust Level | Source | Verification | Example |
|-------------|--------|-------------|---------|
| High | Internal training pipeline with full provenance | Full provenance chain, internal signing | Internally trained models |
| Medium | Established vendor or well-known open-source project | Checksum verification, license review, source verification | Models from major providers or well-maintained open-source projects |
| Low | Unknown or unverified source | Full code/weight inspection, sandboxed evaluation, extended testing | Community-contributed models, new/unverified publishers |
| Untrusted | Anonymous or unverifiable source | Not approved for production use | Unverified model files from unknown sources |

---

## 3. Script Trust

Build scripts, deployment scripts, and automation scripts are executable supply chain inputs.

### Script Trust Requirements

| Script Category | Trust Requirement | Storage | Execution Control |
|----------------|-------------------|---------|-------------------|
| Build scripts | Version-controlled, reviewed | Project repository | CI/CD pipeline only |
| Deployment scripts | Version-controlled, reviewed, tested in staging | Project repository | Deployment pipeline only |
| Operational runbooks | Version-controlled, reviewed | Operations repository | Operator execution with audit |
| One-off scripts | Reviewed before execution, not persisted | Temporary, not committed | Manual execution with approval |
| Third-party scripts (install scripts, etc.) | Inspected before execution, checksum verified | Cached locally after verification | CI/CD pipeline with sandboxing |

### Script Trust Rules

1. **No curl-pipe-bash in production.** Downloading and executing scripts from the internet in a single step is prohibited in production and CI/CD environments.
2. **Scripts are code.** All scripts follow the same review process as application code.
3. **Third-party scripts are inspected.** Scripts from external sources are downloaded, inspected, and cached locally before execution.
4. **Script changes are tracked.** All changes to build and deployment scripts are logged in version control with review.
5. **Script execution is audited.** Execution of operational and deployment scripts is logged with identity, timestamp, and parameters.

---

## 4. Image and Container Trust

Container images are the primary deployment artifact. Their integrity is critical to production security.

### Container Image Requirements

| Requirement | Description |
|-------------|-------------|
| Base image source | Use only approved base images from trusted registries |
| Digest pinning | Production images referenced by digest (SHA-256), not by mutable tag |
| Image scanning | All images scanned for vulnerabilities and secrets before registry push |
| Image signing | Production images signed using a content trust mechanism (Cosign, Docker Content Trust, Notation, etc.) |
| Minimal images | Images contain only necessary packages -- no development tools, no unnecessary utilities |
| Non-root execution | Application processes run as non-root users |
| Reproducible builds | Image builds are reproducible -- same source produces same image content |

### Image Trust Chain

```
Base Image (trusted registry, digest-pinned)
  --> Build Stage (CI/CD pipeline, controlled environment)
    --> Scan (vulnerability + secret scan)
      --> Sign (image signature applied)
        --> Registry (signed image pushed)
          --> Deploy (signature verified before pull)
```

### Approved Base Image Registry

| Registry | Trust Level | Usage |
|----------|-------------|-------|
| Official language images (e.g., node:20-slim, python:3.12-slim) | Medium | Application base images |
| Vendor-provided images (e.g., postgres, redis) | Medium | Infrastructure services |
| Internal base images (built from approved sources) | High | Standardized application base |
| Distroless / minimal images | High (preferred) | Production workloads |

### Image Update Policy

- Base images are rebuilt weekly to incorporate OS-level patches.
- Base image updates trigger rebuild and re-scan of all dependent application images.
- Critical vulnerability in a base image triggers immediate rebuild cycle.

---

## 5. Signed Release Direction

Release signing establishes that artifacts distributed to users or downstream systems have not been tampered with after build.

### Signing Strategy

| Artifact Type | Signing Method | Verification Method |
|--------------|----------------|---------------------|
| Container images | Cosign or equivalent | Signature verification at deploy time |
| Binary releases | GPG signature or sigstore | Signature verification on download |
| Package releases | Registry-specific signing (npm provenance, PyPI signatures) | Registry-provided verification |
| Configuration artifacts | Checksum manifest, signed by CI/CD | Checksum verification at deployment |
| Model artifacts | Checksum manifest, signed by ML pipeline | Checksum verification before loading |

### Signing Infrastructure Direction

1. **Signing keys are managed in HSM or equivalent** -- signing keys never exist in plaintext on general-purpose systems.
2. **Signing occurs in CI/CD only** -- release signing is an automated pipeline step, not a manual developer action.
3. **Signature verification is enforced at consumption** -- deployment systems verify signatures before accepting artifacts.
4. **Key rotation follows SECRETS_POLICY.md** -- signing keys have defined rotation schedules.
5. **Transparency log integration** (direction) -- release signatures are recorded in a transparency log for auditability.

---

## 6. Supply Chain Inventory

### Software Bill of Materials (SBOM)

Every release must include or be accompanied by an SBOM.

| SBOM Requirement | Description |
|------------------|-------------|
| Format | SPDX or CycloneDX |
| Coverage | All direct and transitive dependencies |
| Generation | Automated as part of the build pipeline |
| Storage | Stored alongside the release artifact |
| Update | Regenerated on every release |

### Supply Chain Inventory Contents

| Item | Tracked Information |
|------|-------------------|
| Direct dependencies | Name, version, registry, license, checksum |
| Transitive dependencies | Name, version, license (via lockfile) |
| Container base images | Image name, digest, source registry |
| Model artifacts | Name, version, source, checksum, license |
| CI/CD actions | Action name, version/commit hash, source |
| Build tools | Compiler/interpreter version, build tool version |

---

## 7. Incident Response for Supply Chain Compromise

### Supply Chain Incident Triggers

| Trigger | Example | Response |
|---------|---------|----------|
| Compromised dependency detected | Malicious code in an npm package update | Immediate dependency freeze, rollback to last known-good version |
| Compromised base image | Backdoor found in upstream container image | Rebuild all dependent images from known-good base, scan all running instances |
| Compromised CI/CD action | Malicious action version in pipeline | Freeze pipelines, pin to last known-good commit hash, audit recent builds |
| Compromised model artifact | Tampered model weights | Rollback to last verified model version, re-verify checksum chain |
| Compromised build tool | Compiler or build tool backdoor | Rebuild from verified tool source, audit all artifacts built with compromised tool |

### Response Procedure

1. **Detect.** Supply chain compromise detected via scanning, advisory, or external report.
2. **Freeze.** Immediately freeze the affected supply chain input (stop updates, pin to last known-good).
3. **Assess.** Determine if the compromised input was used in any deployed artifact.
4. **Contain.** If deployed, follow containment procedures in INCIDENT_RESPONSE.md.
5. **Remediate.** Replace the compromised input with a verified alternative.
6. **Verify.** Re-scan and re-verify all artifacts that may have been affected.
7. **Document.** Full incident documentation including exposure window and affected artifacts.
8. **Improve.** Update verification procedures to detect similar compromises in the future.

---

## Cross-References

| Document | Relationship |
|----------|-------------|
| SECURITY_ARCHITECTURE.md | Dependency boundaries defined there |
| VULNERABILITY_MANAGEMENT.md | Scanning procedures for supply chain inputs |
| SECRETS_POLICY.md | Signing key management |
| INTEGRITY_POLICY.md | Artifact integrity verification |
| INCIDENT_RESPONSE.md | Incident process for supply chain compromise |

---

*This document governs trust and verification for all external inputs to ProjectOS. No external code, model, image, or script enters the system without meeting the verification requirements defined here.*
