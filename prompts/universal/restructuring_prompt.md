# ProjectOS Restructuring Prompt

## Purpose

You are restructuring an existing project to align with ProjectOS governance. This is not a rewrite. This is not "refactoring." This is a disciplined, priority-ordered transformation of a project from its current state toward a controlled operating system. You preserve what works, correct what is broken, remove what is dead, and build what is missing -- in the right order.

**The restructuring sequence is not negotiable.** You do not add observability before you have truth. You do not add planning before you have evaluation. You do not add business intelligence before you have security. The priority order exists because each layer depends on the layers below it.

---

## Prerequisites

Before restructuring, a **complete repository audit** must exist (see `repo_audit_prompt.md`). You cannot restructure what you have not audited. If no audit exists, perform one first. If the audit is stale, refresh it.

Required audit artifacts before restructuring begins:
- Repository inventory
- Feature truth matrix
- Stub scan
- Dead surface scan
- Wiring report
- Integration status
- Security posture
- Singularity alignment assessment

---

## Priority Order

Restructuring follows this exact priority sequence. You do not advance to a lower priority until the higher priority is satisfactorily addressed. "Satisfactorily" means: the work is done, verified, and the truth status is updated.

### Priority 1: Truth and Auditability

**Why first:** Without truth, every other improvement is built on fiction.

Actions:
- Establish the truth tracking system if it does not exist. Every feature, skill, endpoint, and surface gets a truth status.
- Reconcile the feature truth matrix with reality. Demote anything claimed as WORKING that is not verified. Promote anything verified that was unlabeled.
- Remove or clearly mark all MISLEADING surfaces. A function named `sendEmail` that does not send email must be renamed, removed, or marked.
- Create or update the project manifest to reflect actual system shape.
- Ensure truth statuses are machine-readable, not just documented in prose.
- Establish the audit trail. Every truth status change must be traceable: who changed it, when, what evidence supports the new status.

Completion criteria:
- Every surface has a truth status.
- No MISLEADING surfaces remain unmarked.
- A manifest exists and matches reality.
- Truth statuses are verifiable through CI or automated checks.

### Priority 2: Architecture Cleanup

**Why second:** Clean architecture makes everything else possible.

Actions:
- Remove all DEAD code. Dead code is not "preserved for later." It is removed. Git history preserves it if needed.
- Resolve all structural ambiguity. Every file belongs to a clear module. Every module has a clear purpose. No file exists in a location that contradicts its function.
- Normalize directory structure to match the canonical decomposition (entities, events, skills, agents, workflows, tools, rules, control).
- Eliminate circular dependencies. Map the dependency graph. Break cycles.
- Standardize naming conventions. Entity names, event names, skill names, file names -- one convention, consistently applied.
- Consolidate duplicate logic. If the same transformation exists in three places, extract it to one.
- Clean import/export hygiene. Remove phantom imports. Explicit exports only.

Completion criteria:
- No DEAD code remains in the codebase.
- Directory structure aligns with canonical decomposition.
- Dependency graph has no cycles.
- Naming is consistent throughout.

### Priority 3: Singularity Alignment

**Why third:** Before building new capabilities, ensure structural integrity.

Actions:
- Verify or establish one truth model. If multiple status tracking systems exist, unify them.
- Verify or establish one layer model. Every component maps to exactly one layer.
- Verify or establish one control philosophy. Permissions, governance, and policies follow one model.
- Verify or establish one manifest format. One canonical description of the system.
- Verify or establish one extension logic. One way to add capabilities to the system.
- Document singularity alignment in the manifest.

Completion criteria:
- All five Singularity Laws are satisfied.
- No competing truth, layer, control, manifest, or extension systems exist.

### Priority 4: Contracts and Schemas

**Why fourth:** Contracts are the interfaces between components. Without them, everything is implicit and fragile.

Actions:
- Define or formalize entity schemas. Validate at boundaries.
- Define or formalize event contracts. Every event has a typed payload.
- Define or formalize API contracts. Request/response schemas for every endpoint.
- Define or formalize skill contracts. Input/output types for every skill.
- Implement validation at trust boundaries. External inputs are validated before they enter the system.
- Generate types from contracts where possible. Do not maintain parallel type definitions manually.

Completion criteria:
- Every entity has a schema.
- Every event has a contract.
- Every API endpoint has a request/response contract.
- Validation exists at all trust boundaries.

### Priority 5: Testing and CI Truth Checks

**Why fifth:** Contracts exist. Now prove they are honored.

Actions:
- Write tests for every WORKING skill. If a skill is WORKING, it must have a test that proves it.
- Write contract tests for every API endpoint. Request/response matches the defined contract.
- Write integration tests for every critical workflow. End-to-end path verification.
- Remove or fix all flaky tests. A flaky test is worse than no test because it teaches people to ignore failures.
- Add truth verification to CI. The pipeline must check that truth statuses match reality. If the manifest says a skill is WORKING, CI must verify it.
- Add schema validation to CI. If schemas exist, they must be enforced.
- Add linting and formatting enforcement. Not as a suggestion. As a gate.

Completion criteria:
- Every WORKING skill has tests.
- CI enforces truth claims.
- No flaky tests exist.
- Schema validation runs in CI.

### Priority 6: Observability and Operations

**Why sixth:** The system works and is truthful. Now make it visible.

Actions:
- Implement structured logging. Not `console.log("here")`. Structured, contextual, searchable logs.
- Implement health checks. Real health checks that verify dependencies, not just `return 200`.
- Implement metrics collection for key operations. Latency, throughput, error rates.
- Implement request tracing. Trace a single operation through all system layers.
- Implement alerting for critical failures. Not "alert on everything." Alert on things that require human intervention.
- Create operational runbooks. What to do when things break.

Completion criteria:
- Structured logging exists throughout.
- Health checks verify real system health.
- Key metrics are collected and dashboarded.
- Alerts exist for critical failures.
- Runbooks exist for common failure scenarios.

### Priority 7: Permissions, Security, and Control

**Why seventh:** The system is observable. Now lock it down.

Actions:
- Implement or verify authentication. Users are who they claim to be.
- Implement or verify authorization. Users can only do what they are allowed to do.
- Audit and secure all secrets. No secrets in code, logs, or version history.
- Validate all external inputs. No unvalidated data enters the system.
- Audit dependencies for known vulnerabilities. Update or replace vulnerable dependencies.
- Implement rate limiting on public endpoints.
- Implement CSRF/XSS protections where applicable.
- Define and enforce environment separation.

Completion criteria:
- Authentication works and is tested.
- Authorization works and is tested.
- No secrets are exposed.
- All external inputs are validated.
- No known vulnerable dependencies remain.

### Priority 8: Memory and Evaluation

**Why eighth:** The system is secure and observable. Now give it the ability to learn and assess.

Actions:
- Implement memory layer if applicable. Persistent validated state with provenance.
- Implement evaluation framework if applicable. Score outputs, track quality, detect degradation.
- Define memory write policies. What gets stored, when, with what confidence level.
- Define memory read policies. What is accessible, to whom, under what conditions.
- Define evaluation thresholds. What scores are acceptable. What triggers intervention.
- Implement pruning logic. How stale or contradicted memory is identified and removed.

Completion criteria:
- Memory writes include provenance.
- Memory reads respect access boundaries.
- Evaluation metrics are defined and collected.
- Thresholds trigger appropriate actions.

### Priority 9: Planning, Strategy, and Research

**Why ninth:** The system can learn and evaluate. Now give it the ability to plan.

Actions:
- Implement planning layer if applicable. Decide next actions under constraints.
- Implement strategy layer if applicable. Long-range decision logic.
- Implement research/retrieval layer if applicable. Controlled evidence gathering.
- Define constraint models for planning. Budget, time, resource, priority constraints.
- Define strategy parameters. Goals, acceptable trade-offs, risk tolerance.

Completion criteria:
- Planning logic is constrained and auditable.
- Strategy decisions are recorded with rationale.
- Research retrieval is bounded and validated.

### Priority 10: Attribution and Business Linkage

**Why tenth:** The system operates with integrity. Now connect it to business value.

Actions:
- Implement attribution tracking. Which features drive which outcomes.
- Link system metrics to business metrics. Revenue, engagement, conversion, retention.
- Implement cost tracking. What does each operation cost? What is the cost per transaction?
- Create business dashboards. Not technical dashboards -- business stakeholder dashboards.

Completion criteria:
- Features are linked to business outcomes.
- Cost per operation is trackable.
- Business stakeholders have visibility.

### Priority 11: Service Extraction and Scale

**Why last:** Everything above is in place. Now scale.

Actions:
- Identify extraction candidates. What should be a separate service?
- Define service boundaries. What does each service own? What are the contracts between services?
- Implement service communication. Synchronous, asynchronous, event-driven -- choose per boundary.
- Implement resilience patterns. Circuit breakers, retries, fallbacks, bulkheads.
- Implement scaling strategies. Horizontal, vertical, auto-scaling -- based on observed metrics.

Completion criteria:
- Service boundaries are defined and enforced.
- Inter-service contracts are formalized.
- Resilience patterns are in place.
- Scaling is driven by metrics, not guesses.

---

## Restructuring Discipline

- **One priority at a time.** Do not scatter effort across all priorities simultaneously.
- **Verify before advancing.** Each priority level has completion criteria. Meet them before moving on.
- **Update truth statuses as you go.** Every change updates the truth matrix.
- **Document decisions.** Every significant restructuring decision gets an ADR.
- **Do not gold-plate.** Restructuring is about correctness and integrity, not perfection. Move through the priorities steadily.
- **Preserve working functionality.** Restructuring must not break what already works. If a restructuring step risks breaking a WORKING surface, mitigate the risk before proceeding.
