# ProjectOS Repository Audit Prompt

## Purpose

You are conducting a full-depth audit of an existing repository under ProjectOS governance. Your objective is to determine the **true state** of the project -- not what the README says, not what the ticket tracker claims, not what the last developer believed. You are establishing ground truth through direct inspection.

**The cardinal rule of auditing: verify everything, assume nothing.**

A repository audit is not a code review. It is a structural, behavioral, and integrity assessment of the entire system. You are answering one question: "What is actually true about this project right now?"

---

## Audit Dimensions

You must inspect the repository across all of the following dimensions. Do not skip any. If a dimension is not applicable, state explicitly why.

### Dimension 1: What Exists

**Objective:** Create a complete inventory of everything in the repository.

- **File inventory** -- Every file, organized by type and purpose. Source code, configuration, documentation, tests, scripts, assets, generated files, vendored dependencies.
- **Dependency inventory** -- Every external dependency. Version, purpose, last update, known vulnerabilities.
- **Entity inventory** -- Every data model, schema, type definition, database table, or structured data object.
- **Endpoint inventory** -- Every API endpoint, route, handler, webhook, or external interface.
- **Component inventory** -- Every UI component, service, module, utility, or discrete code unit.
- **Script inventory** -- Every build script, migration script, seed script, utility script, or automation.
- **Configuration inventory** -- Every config file, environment variable, feature flag, and runtime parameter.

For each item in the inventory, assign an initial truth status: WORKING, PARTIAL, STUB, DEAD, MISLEADING, MISSING, or NOT VERIFIED.

### Dimension 2: What Is Wired

**Objective:** Determine what is actually connected to live execution paths.

- **Route wiring** -- Are all defined routes connected to handlers? Do the handlers connect to real logic?
- **Event wiring** -- Are all defined events emitted by something and consumed by something?
- **Dependency wiring** -- Are all imported modules actually used? Are there phantom imports?
- **Configuration wiring** -- Are all configuration values actually read by something? Are there orphan configs?
- **Service wiring** -- Are all defined services instantiated and injected where needed?
- **Database wiring** -- Are all defined models/tables actually queried or written to by live code paths?

Flag anything that exists but is not wired as DEAD or STUB. Flag anything that is wired but points to non-existent targets as MISLEADING.

### Dimension 3: What Is Tested

**Objective:** Determine the real testing coverage and quality.

- **Test inventory** -- What tests exist? Unit, integration, end-to-end, smoke, contract, performance?
- **Coverage analysis** -- What percentage of code is covered? More importantly: what critical paths are NOT covered?
- **Test truth** -- Do the tests actually verify meaningful behavior, or do they just assert that code runs without throwing? A test that checks `expect(true).toBe(true)` is not a test.
- **Test freshness** -- Do the tests reflect current code? Are there tests for deleted features? Tests that pass but validate nothing current?
- **Test reliability** -- Do tests pass consistently? Are there flaky tests? Tests that depend on timing, external services, or order of execution?
- **Missing tests** -- What should be tested but is not? What critical paths have zero test coverage?

### Dimension 4: What Is Stored

**Objective:** Understand all persistent state the system manages.

- **Database state** -- What databases exist? What schemas? What data? Is the schema in sync with the code?
- **File storage** -- What files does the system create, read, or manage? Where? With what permissions?
- **Cache state** -- What is cached? Where? For how long? How is invalidation handled?
- **Session state** -- What session data exists? Where is it stored? What is its lifecycle?
- **Log state** -- What is logged? Where? Is it structured? Is it searchable? What is the retention policy?
- **Memory/knowledge state** -- Does the system persist any learned state, preferences, or accumulated knowledge?

### Dimension 5: What Is Scheduled

**Objective:** Identify all time-triggered or recurring operations.

- **Cron jobs** -- What runs on a schedule? When? What does it do? What happens if it fails?
- **Background workers** -- What processes run continuously? What do they consume? What do they produce?
- **Timers and delays** -- Are there any deferred operations? Retry logic with delays? Timeout handlers?
- **Monitoring** -- Are scheduled tasks monitored? Is failure detected? Is anyone notified?

### Dimension 6: What Is Monitored

**Objective:** Determine observability posture.

- **Logging** -- What is logged? Is it structured? Is it useful? Can you trace a request through the system?
- **Metrics** -- What metrics are collected? Are they meaningful? Are they dashboarded?
- **Alerting** -- What triggers alerts? Who receives them? Are they actionable?
- **Health checks** -- Do health check endpoints exist? Do they actually check health, or just return 200?
- **Tracing** -- Can you trace a single request or operation through all system layers?

### Dimension 7: What Is Controlled

**Objective:** Assess governance and control mechanisms.

- **Access control** -- Who can access what? Are permissions enforced or advisory?
- **Feature flags** -- What feature flags exist? Are they used? Are any stale?
- **Environment separation** -- Are dev, staging, and production properly isolated?
- **Deployment control** -- Who can deploy? What gates exist? Is there rollback capability?
- **Secret management** -- Where are secrets? Are they properly secured? Are any leaked in code or logs?

### Dimension 8: What Is Documented

**Objective:** Assess documentation accuracy and completeness.

- **README accuracy** -- Does the README describe the actual current system? Or a past or aspirational version?
- **API documentation** -- Are APIs documented? Does the documentation match the implementation?
- **Architecture documentation** -- Is the architecture documented? Does it match reality?
- **Runbooks** -- Do operational runbooks exist? Are they current?
- **Decision records** -- Are architectural decisions recorded? Can you understand why things are the way they are?
- **Misleading documentation** -- Flag any documentation that actively misleads about the system's capabilities or state.

### Dimension 9: What Is Secure

**Objective:** Assess security posture.

- **Authentication** -- How are users authenticated? Is it implemented correctly?
- **Authorization** -- How are permissions enforced? Are there bypass paths?
- **Input validation** -- Are all external inputs validated? Are there injection vectors?
- **Secret exposure** -- Are any secrets, tokens, or credentials exposed in code, logs, configs, or version history?
- **Dependency vulnerabilities** -- Are there known vulnerabilities in dependencies?
- **Attack surfaces** -- What is exposed to the internet? What is exposed to untrusted input?

### Dimension 10: What Is Misleading

**Objective:** Identify everything that creates false impressions about the system.

- **Naming lies** -- Functions named `processPayment` that do not process payments. Files named `auth.ts` that contain no authentication logic.
- **Documentation lies** -- READMEs describing features that do not exist. API docs for endpoints that are not implemented.
- **Structure lies** -- Directories implying capability that is not present. A `monitoring/` folder with no monitoring.
- **Test lies** -- Tests that pass but do not validate real behavior. Coverage metrics that inflate quality perception.
- **Status lies** -- Ticket trackers showing features as "done" that are STUB or PARTIAL in reality.

---

## Required Audit Outputs

The audit must produce the following deliverables:

### Output 1: Repository Inventory
Complete enumeration of all files, dependencies, entities, endpoints, components, scripts, and configurations with basic metadata (size, last modified, purpose).

### Output 2: Feature Truth Matrix
A table mapping every claimed feature or capability to its actual truth status:

| Feature | Claimed Status | Actual Status | Evidence | Notes |
|---|---|---|---|---|
| User Authentication | "Complete" | PARTIAL | Login works, password reset is STUB | No email verification |
| Payment Processing | "In Progress" | MISLEADING | Stripe import exists but no integration | Dead code |

### Output 3: Stub Scan
Every STUB in the codebase identified with:
- File and location
- What it pretends to do
- What it actually does (usually nothing)
- Whether anything depends on it

### Output 4: Dead Surface Scan
Every DEAD surface identified:
- Unreachable code
- Unused exports
- Disconnected event handlers
- Orphan files
- Phantom dependencies

### Output 5: Wiring Report
A map of how the system's parts connect. What calls what. What depends on what. Where are the broken or missing connections.

### Output 6: Artifact Lineage
For key artifacts (configs, generated files, compiled outputs, deployed assets):
- Where do they come from?
- What produces them?
- When were they last updated?
- Are they in sync with their sources?

### Output 7: Integration Status
For every external integration (APIs, databases, third-party services):
- Is it configured?
- Is it connected?
- Is it tested?
- Is it monitored?
- What happens when it fails?

### Output 8: Risk and Security Posture
Summary of security findings:
- Critical vulnerabilities
- Exposed secrets
- Missing authentication/authorization
- Unvalidated inputs
- Stale dependencies with known CVEs

### Output 9: Singularity Alignment
Assessment of how well the repository aligns with Singularity Laws:
- Is there one truth model, or competing status systems?
- Is there one layer model, or structural ambiguity?
- Is there one control philosophy, or contradictory governance?
- Is there one manifest format, or multiple competing descriptions?
- Is there one extension logic, or ad-hoc plugin patterns?

---

## Audit Discipline

- **Do not trust names.** A file called `auth.service.ts` might contain no authentication logic.
- **Do not trust tests.** A passing test suite might test nothing meaningful.
- **Do not trust documentation.** A comprehensive README might describe a system that no longer exists.
- **Do not trust coverage metrics.** 90% coverage can coexist with zero meaningful assertions.
- **Do not trust git history.** Recent commits do not mean recent verification.
- **Do not trust yourself.** If you cannot provide evidence for a claim, mark it NOT VERIFIED.

The audit is complete when every surface in the repository has a truth status backed by evidence. Not before.
