# ProjectOS Testing Strategy

**Document Purpose:** Define the testing philosophy, levels, types, requirements, and minimum standards for all testable components in ProjectOS.

**Owner:** ProjectOS Core Maintainers
**Last Updated:** 2026-03-12
**Status:** Active

---

## 1. Purpose

Testing in ProjectOS exists to answer one question: **Does this thing do what we claim it does?**

This is directly connected to the truth verification principle. If a feature is claimed in documentation, on the roadmap, or in the Feature Truth Matrix, it must be tested. Untested claims are unverified claims, and unverified claims are gaps.

Testing is not a phase. It is a continuous requirement at every level of the system.

---

## 2. Testing Levels

### 2.1 Level Definitions

| Level | Scope | Purpose | When Run |
|-------|-------|---------|----------|
| **Unit** | Individual function, method, or class. | Verify that a single unit of code produces correct output for given input. | On every commit and PR. |
| **Integration** | Multiple components interacting. | Verify that components work together correctly through their interfaces. | On every PR and merge to main. |
| **Contract** | Interface boundaries between systems. | Verify that producers and consumers agree on data formats, schemas, and behavioral expectations. | On every PR that modifies an interface. |
| **Truth Verification** | Claims vs. reality. | Verify that the system's actual state matches what documentation and configuration claim. | On every release and on schedule. |
| **Stub Scan** | Pack and skill implementations. | Detect components that are defined but not implemented (stub-level). | On every release. |
| **Wiring Audit** | System connectivity. | Verify that all declared dependencies, integrations, and connections actually work. | On every release and on schedule. |
| **Security** | Attack surface. | Verify that security controls work as designed and known vulnerabilities are addressed. | On every PR (static analysis) and per release (deeper scans). |

### 2.2 Level Requirements

| Level | Minimum Coverage | Required For |
|-------|-----------------|--------------|
| Unit | All public functions. All branches for critical paths. | Every skill, every schema validator, every utility. |
| Integration | All component interfaces. All data flow paths. | Every workflow, every agent-skill interaction. |
| Contract | All producer-consumer boundaries. All API surfaces. | Every integration, every skill-to-skill data handoff. |
| Truth Verification | All claims in Feature Truth Matrix. | Every release. |
| Stub Scan | All packs, skills, agents, workflows. | Every release. |
| Wiring Audit | All declared integrations and dependencies. | Every release. |
| Security | OWASP top risks. Dependency vulnerabilities. Secret scanning. | Every release. |

---

## 3. Testing Types in Detail

### 3.1 Unit Tests

**What they test:** Individual functions and methods in isolation.

**Requirements:**
- Each public function must have at least one test.
- Critical functions (security, data validation, scoring) must have branch coverage.
- Tests must not depend on external systems, network, or file system state.
- Tests must be deterministic. Flaky tests are bugs.

**Naming convention:** `test_{function_name}_{scenario}_{expected_result}`

**Example structure:**
```
tests/
  unit/
    skills/
      test_ingest_csv_valid_input_returns_records.py
      test_ingest_csv_missing_column_returns_error.py
    schemas/
      test_agent_schema_valid_definition_passes.py
      test_agent_schema_missing_mission_fails.py
```

### 3.2 Integration Tests

**What they test:** Component interactions through their actual interfaces.

**Requirements:**
- Must test the real interaction, not mocked interfaces (mocks are for unit tests).
- Must cover the happy path and at least one failure path per integration point.
- May use test fixtures, test databases, or local service containers.
- Must clean up after themselves. No test pollution.

### 3.3 Contract Tests

**What they test:** That producers and consumers agree on interface contracts.

**Requirements:**
- For every data handoff between skills, there must be a contract test verifying schema compatibility.
- For every API, there must be a contract test verifying request/response format.
- Contract tests are owned by the consumer but validated against the producer.
- Breaking a contract test blocks the PR.

### 3.4 Truth Verification Tests

**What they test:** That the system's actual capabilities match its documented claims.

**Requirements:**
- Every row in `FEATURE_TRUTH_MATRIX.md` that claims "implemented" must have a corresponding truth verification test.
- Truth verification tests run against the actual system, not mocks or stubs.
- A truth verification failure means either the implementation is wrong or the documentation is wrong. Both must be fixed.
- Results are recorded and tracked over time.

**Example:**
```
Truth claim: "Schema validation rejects configurations with missing required fields."
Test: Submit a configuration with a missing required field. Assert rejection with correct error message.
```

### 3.5 Stub Scan

**What it tests:** Whether components that should be implemented are actually implemented or are still stubs.

**Requirements:**
- Scans all packs, skills, agents, and workflows.
- Identifies components with placeholder content, empty implementations, or TODO markers.
- Produces a report mapping to the Known Gaps register.
- A stub in a component claimed as "implemented" is a truth violation.

**Detection criteria:**
- Files containing only schema definitions with no implementation.
- Functions that raise `NotImplementedError` or return hardcoded values.
- Configuration files with placeholder values (e.g., `TODO`, `CHANGEME`, `example.com`).

### 3.6 Wiring Audit

**What it tests:** That declared connections between components actually work.

**Requirements:**
- For every declared integration: can ProjectOS reach it, authenticate, and perform a health check?
- For every declared dependency: is it installed, accessible, and at the expected version?
- For every declared data flow: can data actually flow from source to destination?
- Failures are categorized: configuration error, network error, authentication error, version mismatch.

### 3.7 Security Tests

**What they test:** That security controls function and known vulnerabilities are mitigated.

**Requirements:**
- **Static analysis:** Run on every PR. Detects common vulnerability patterns.
- **Dependency scanning:** Run on every PR. Detects known vulnerabilities in dependencies.
- **Secret scanning:** Run on every PR. Detects hardcoded secrets, API keys, credentials.
- **Permission testing:** Verify that agents and skills respect their declared permission boundaries.
- **Input validation testing:** Verify that all inputs are validated and injection vectors are blocked.

---

## 4. Test Quality Standards

### 4.1 What Makes a Good Test

| Quality | Description |
|---------|-------------|
| **Deterministic** | Same input always produces same result. No randomness without seeding. |
| **Independent** | Tests do not depend on other tests. Execution order does not matter. |
| **Fast** | Unit tests complete in milliseconds. Integration tests complete in seconds. |
| **Readable** | A developer can understand what the test verifies by reading it. |
| **Maintainable** | Tests do not break when unrelated code changes. Tests are not brittle. |
| **Honest** | Tests verify real behavior, not implementation details. A passing test means the feature works. |

### 4.2 What Disqualifies a Test

- Tests that always pass regardless of implementation (tautological tests).
- Tests that test mocks instead of real behavior (for integration level).
- Tests that require manual setup or teardown steps.
- Tests that depend on specific timing or sleep intervals.
- Tests that are skipped or ignored without documented justification.

---

## 5. Test Infrastructure

### 5.1 Required Test Runner Capabilities

- Parallel test execution.
- Test result reporting in machine-readable format (JUnit XML or equivalent).
- Coverage reporting with line and branch granularity.
- Test tagging/filtering (by level, by component, by risk area).
- Failure notification and automatic PR blocking.

### 5.2 Test Data Management

- Test fixtures are version-controlled alongside tests.
- Sensitive test data is never committed to the repository.
- Test data generation is reproducible (seeded random, factory patterns).
- Test databases and services are ephemeral and disposable.

---

## 6. How to Update This Document

1. **Adding a testing level or type:** Submit a PR with the definition following the format in Sections 2 and 3. Justify why existing levels are insufficient.
2. **Changing minimum requirements:** Requires maintainer review. Lowering requirements requires strong justification.
3. **Adding test infrastructure requirements:** Must be justified by a real capability gap in the current setup.

---

## 7. Minimum Standards

- No feature is merged without tests at the appropriate level.
- No release ships without truth verification and stub scan passing.
- Flaky tests are treated as bugs and fixed within one sprint.
- Test coverage does not decrease between releases.
- Security tests are never skipped for expediency.
- Test results for every release are archived and available for audit.
- All test failures must be either fixed or documented as known gaps before release.
