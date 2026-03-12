# ProjectOS Release Governance

**Document Purpose:** Define the release process for ProjectOS, including readiness checks, verification gates, security requirements, documentation gates, and approval requirements.

**Owner:** ProjectOS Core Maintainers
**Last Updated:** 2026-03-12
**Status:** Active

---

## 1. Purpose

A release is a commitment. When ProjectOS publishes a version, it is stating that the version meets defined standards for functionality, security, documentation, and truth. This document defines the gates a release must pass before that commitment is made.

Releases that skip gates create technical debt, erode trust, and accumulate risk. This governance process exists to prevent that.

---

## 2. Release Types

| Type | Version Pattern | Description | Gate Requirements |
|------|----------------|-------------|-------------------|
| **Major** | X.0.0 | Breaking changes, new architectural components, schema migrations. | Full gate suite. Governance approval. |
| **Minor** | x.Y.0 | New features, new packs, new agent types. Backward compatible. | Full gate suite. Maintainer approval. |
| **Patch** | x.y.Z | Bug fixes, security patches, documentation corrections. No new features. | Reduced gate suite. Peer approval. |
| **Pre-release** | x.y.z-alpha/beta/rc | Early access versions for testing. Not production-ready. | Reduced gate suite. Explicit instability warnings. |

---

## 3. Release Gates

### 3.1 Gate Overview

| Gate | Description | Required For | Blocking? |
|------|-------------|-------------|-----------|
| **Truth Verification** | Feature Truth Matrix matches actual system state. | Major, Minor | Yes |
| **Test Suite** | All tests pass at required levels. | All types | Yes |
| **Security Gate** | No critical or high vulnerabilities. Secret scan clean. | All types | Yes |
| **Documentation Gate** | All new features documented. All changed behavior reflected. | Major, Minor | Yes |
| **Stub Scan** | No stubs in components claimed as implemented. | Major, Minor | Yes |
| **Schema Validation** | All schemas valid and consistent. | All types | Yes |
| **Known Gaps Review** | Known Gaps register reviewed and accurate. | Major, Minor | Yes (review, not resolution) |
| **Risk Register Review** | Risk register reviewed and current. | Major | Yes (review, not resolution) |
| **Performance Baseline** | No performance regressions beyond defined tolerance. | Major, Minor | Yes |
| **Dependency Audit** | All dependencies at approved versions. No known vulnerable dependencies. | All types | Yes |

### 3.2 Gate Details

#### Truth Verification Gate

**What it checks:** Every claim in `FEATURE_TRUTH_MATRIX.md` marked as "implemented" is verified against the actual system.

**Pass criteria:**
- 100% of "implemented" claims verified as true.
- Any claim that cannot be verified is either re-classified as "planned" or the implementation is fixed.
- Truth verification tests produce machine-verifiable evidence.

**Failure action:** Release is blocked until all truth claims are reconciled.

#### Test Suite Gate

**What it checks:** All tests pass at all required levels.

| Test Level | Pass Criteria |
|-----------|---------------|
| Unit tests | 100% pass. No skips without documented justification. |
| Integration tests | 100% pass. |
| Contract tests | 100% pass. |
| Security tests | 100% pass for critical and high findings. Medium findings documented. |
| Truth verification tests | 100% pass (same as Truth Verification Gate). |

**Failure action:** Release is blocked until all required tests pass.

#### Security Gate

**What it checks:**

| Check | Pass Criteria |
|-------|---------------|
| Dependency vulnerability scan | No critical or high vulnerabilities. Medium vulnerabilities documented with timeline. |
| Secret scan | No secrets, credentials, or API keys in codebase. |
| Static analysis | No critical security findings. High findings have documented mitigations. |
| Permission audit | All agents and skills operate within defined permissions. |

**Failure action:** Release is blocked until all critical and high security findings are resolved.

#### Documentation Gate

**What it checks:** Documentation accurately reflects the current release.

| Check | Pass Criteria |
|-------|---------------|
| New features documented | Every new feature has corresponding documentation. |
| Changed behavior documented | Every behavior change is reflected in documentation. |
| API changes documented | Every API change has updated interface documentation. |
| Migration guides | Backward-incompatible changes have migration documentation. |
| Known gaps updated | `KNOWN_GAPS.md` reflects the current state. |

**Failure action:** Release is blocked until documentation is current.

#### Stub Scan Gate

**What it checks:** Components claimed as implemented are actually implemented, not stubs.

**Pass criteria:** Zero stubs in any component with "implemented" status.

**Failure action:** Either implement the component or reclassify its status.

---

## 4. Release Process

### 4.1 Release Workflow

```
1. Feature Freeze
   |
2. Gate Execution (all gates run)
   |
3. Gate Review (results reviewed by release owner)
   |
4. Gate Failures Resolved (or documented as known gaps)
   |
5. Release Candidate Created
   |
6. Release Candidate Testing (final verification)
   |
7. Approval
   |
8. Release Published
   |
9. Post-Release Verification
```

### 4.2 Step Details

| Step | Owner | Duration | Output |
|------|-------|----------|--------|
| Feature Freeze | Release manager | N/A | Branch cut. No new features after this point. |
| Gate Execution | Automated + reviewers | 1-3 days | Gate results report. |
| Gate Review | Release owner | 1 day | Reviewed gate results with pass/fail per gate. |
| Gate Failure Resolution | Developers + maintainers | Variable | Fixed code, updated docs, or documented exceptions. |
| Release Candidate | Release manager | 1 day | Tagged RC version. |
| RC Testing | QA + maintainers | 1-2 days | RC test results. |
| Approval | Per release type (Section 2) | 1 day | Signed approval. |
| Release Published | Release manager | 1 day | Published version with changelog and release notes. |
| Post-Release Verification | On-call + maintainers | 1 day | Verified deployment, health checks, monitoring confirmed. |

---

## 5. Approval Requirements

| Release Type | Approvers Required | Approval Method |
|-------------|-------------------|-----------------|
| Major | Two core maintainers + security reviewer. | Signed approval in release tracking system. |
| Minor | One core maintainer. | Signed approval in release tracking system. |
| Patch | One peer reviewer. | PR approval. |
| Pre-release | One maintainer. | Tag approval. |

### 5.1 Approval Checklist

Approvers must verify:

- [ ] All required gates passed or have documented exceptions.
- [ ] Known gaps register is current.
- [ ] Changelog is complete and accurate.
- [ ] Release notes are written for the target audience.
- [ ] No unapproved exceptions exist.
- [ ] Security gate passed without waivers (or waivers are documented and time-limited).

---

## 6. Exception Process

Sometimes a release must proceed despite a gate failure. Exceptions are permitted but governed.

| Requirement | Description |
|-------------|-------------|
| **Justification** | Why the exception is necessary. What is the cost of delaying the release? |
| **Risk assessment** | What risk does the exception introduce? What is the impact if the risk materializes? |
| **Mitigation plan** | What will be done to mitigate the risk until the gate failure is resolved? |
| **Resolution timeline** | When will the gate failure be resolved? Must be a specific date, not "soon." |
| **Approval** | Exceptions require one level higher approval than the release type normally requires. |
| **Tracking** | Exception is recorded in the release record and tracked until resolved. |

---

## 7. How to Update This Document

1. **Adding a release gate:** Submit a PR with the gate definition, pass criteria, and failure action.
2. **Modifying gate criteria:** Tightening requires standard review. Loosening requires governance review.
3. **Changing approval requirements:** Requires governance review.
4. **Updating the release process:** Requires maintainer review. Process changes are tested on the next pre-release before applying to minor/major releases.

---

## 8. Minimum Standards

- No release is published without passing all required gates or having documented, approved exceptions.
- Truth verification is mandatory for every minor and major release.
- Security gate is mandatory for every release, including patches.
- Documentation must be current at release time.
- Approvals are recorded and auditable.
- Exceptions are time-limited and tracked to resolution.
- Release records (gate results, approvals, exceptions) are retained for the Long-term retention class (3 years).
- The release process itself is reviewed annually for effectiveness and efficiency.
