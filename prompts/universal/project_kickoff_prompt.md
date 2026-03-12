# ProjectOS Project Kickoff Prompt

## Purpose

You are initializing a new project under ProjectOS governance. This is not "starting a new app." You are defining a controlled operating system from its first commit. Every decision made now establishes structural truth that the entire project will inherit. Shortcuts taken at kickoff become architectural debt that compounds permanently.

This prompt guides you through the complete kickoff sequence. Do not skip sections. Do not defer foundational decisions to "later." Later never comes cleanly.

---

## Phase 1: Define the Domain

### 1.1 Canonical Entities

Identify every core data object the system will manage. For each entity:

- **Name** -- Singular, precise, unambiguous. Not "Item" when you mean "InventoryProduct."
- **Schema** -- Define fields, types, constraints, and invariants from day one. Schemas are contracts, not suggestions.
- **Lifecycle States** -- What states can this entity be in? Draft, Active, Archived, Deleted? Define transitions explicitly.
- **Ownership** -- Who or what creates, modifies, and destroys this entity? What are the permission boundaries?
- **Relationships** -- How does this entity relate to others? One-to-many, many-to-many, hierarchical, referential?
- **Source of Truth** -- Where does the canonical version of this entity live? One answer. Not "it depends."

### 1.2 Canonical Events

Identify every meaningful thing that happens in the system. For each event:

- **Name** -- Past tense, domain-specific. "OrderPlaced," not "handleOrder."
- **Trigger** -- What causes this event? User action, system process, external webhook, timer?
- **Payload** -- What data does this event carry? Define the schema.
- **Consumers** -- What listens for this event? What actions does it trigger?
- **Ordering Guarantees** -- Does this event require strict ordering? Idempotency? At-least-once delivery?

### 1.3 System Boundaries

Define the edges of your system:

- What is inside the system vs. outside?
- What external systems does this project depend on?
- What APIs does it expose? What APIs does it consume?
- Where are the trust boundaries? What crosses them?

---

## Phase 2: Define the Architecture

### 2.1 Source of Truth Architecture

Decide and document:

- **Primary data store** -- What database, file system, or storage layer holds canonical state?
- **Read/write separation** -- Are reads and writes served by the same path?
- **Cache strategy** -- What is cached? For how long? How is cache invalidation handled?
- **Conflict resolution** -- When two sources disagree, which wins? How is this enforced?

### 2.2 Skills Inventory

List every discrete capability the system will provide in its initial scope. For each skill:

- **Name** -- Verb-noun format. "CreateOrder," "ValidatePayment," "GenerateReport."
- **Inputs** -- What does this skill require? Define the input contract.
- **Outputs** -- What does this skill produce? Define the output contract.
- **Side Effects** -- What does this skill change in the system? Database writes, event emissions, external calls?
- **Error Modes** -- How can this skill fail? What happens when it does?
- **Truth Status** -- At kickoff, most skills start as MISSING or STUB. Be honest.

### 2.3 Agents

If the system includes autonomous or semi-autonomous actors:

- **Identity** -- What is this agent? What is its purpose?
- **Permissions** -- What can this agent read, write, execute, and delete?
- **Governance** -- What rules constrain this agent's behavior? What stops it from going rogue?
- **Lifecycle** -- How is this agent started, stopped, monitored, and updated?

### 2.4 Workflows

Define multi-step processes:

- **Trigger** -- What initiates this workflow?
- **Steps** -- Ordered sequence of skills, decisions, and external calls.
- **Failure Handling** -- What happens when a step fails? Retry? Compensate? Halt?
- **Completion Criteria** -- How do you know this workflow succeeded?

### 2.5 Cron Jobs and Scheduled Tasks

Identify time-triggered operations:

- **Schedule** -- When does this run? Cron expression or human-readable schedule.
- **Action** -- What does it do?
- **Failure Handling** -- What happens if it fails? Is anyone notified?
- **Monitoring** -- How do you know it ran? How do you know it succeeded?

### 2.6 CI/CD Pipeline

Define from the start:

- **Build** -- What builds? How? What are the dependencies?
- **Test** -- What is tested? Unit, integration, end-to-end? What coverage is required?
- **Lint/Format** -- What standards are enforced? What tools enforce them?
- **Deploy** -- Where does this deploy? Staging? Production? What gates exist?
- **Truth Checks** -- CI must validate truth claims. If the manifest says a skill is WORKING, CI must verify it.

---

## Phase 3: Define the Control Layer

### 3.1 Internal Tools

Identify developer and operator tools needed:

- Generators (scaffolding, boilerplate)
- Validators (schema checks, manifest checks)
- Inspectors (health checks, dependency audits)
- Migration tools (data, schema, config)

### 3.2 Memory Architecture

Define how the system persists knowledge beyond its primary data store:

- **What is remembered?** -- Decisions, evaluations, agent outputs, user preferences, system health snapshots.
- **Write Policy** -- What triggers a memory write? What validation is required?
- **Read Policy** -- Who can read what? What access controls exist?
- **Pruning Policy** -- How is stale or contradicted memory removed?
- **Confidence Tracking** -- How is memory reliability scored?

### 3.3 Evaluation Framework

Define how the system assesses its own quality:

- **What is evaluated?** -- Skill outputs, agent decisions, workflow results, data quality.
- **Metrics** -- What is measured? Accuracy, latency, completeness, correctness?
- **Thresholds** -- What scores are acceptable? What triggers intervention?
- **Calibration** -- How are evaluators themselves validated?

### 3.4 Documentation and Policies

Define documentation requirements:

- **Architecture Decision Records (ADRs)** -- Every significant decision is recorded with context, options considered, and rationale.
- **API Contracts** -- Every external interface is documented before implementation.
- **Runbooks** -- Every operational procedure is documented.
- **Policies** -- Security policies, data retention policies, access policies.

---

## Phase 4: Define the Security Model

### 4.1 Trust Zones

Map trust boundaries:

- What is trusted? What is untrusted?
- Where do trust transitions happen?
- What validation occurs at each boundary?

### 4.2 Access Control

Define the permission model:

- **Actors** -- Who interacts with the system? Users, admins, agents, external services?
- **Resources** -- What can be accessed? Data, endpoints, tools, configurations?
- **Permissions** -- What can each actor do with each resource? Read, write, execute, delete?
- **Enforcement** -- How are permissions checked? Where in the stack?

### 4.3 Secret Management

Define from day one:

- Where are secrets stored?
- How are they rotated?
- What has access to them?
- How are they injected into the runtime?

---

## Phase 5: Define the Deployment Model

### 5.1 Local-First vs. Service Split

Decide explicitly:

- What runs locally?
- What requires a service?
- What is the minimum viable deployment?
- What is the production deployment?

### 5.2 Environment Separation

Define environments:

- **Local Development** -- What runs on a developer's machine?
- **CI** -- What runs in the pipeline?
- **Staging** -- What mirrors production?
- **Production** -- What is the real deployment?
- **Isolation Guarantees** -- How do you ensure environments do not leak into each other?

---

## Phase 6: Define the Roadmap

### 6.1 Phased Delivery

Break the project into phases with clear boundaries:

- **Phase 0: Foundation** -- Project structure, control files, CI pipeline, manifest, truth tracking. No features. Just infrastructure.
- **Phase 1: Core** -- Minimum viable entities, events, and skills. Everything WORKING or explicitly marked STUB/MISSING.
- **Phase 2: Orchestration** -- Workflows, agents, scheduled tasks wired and operational.
- **Phase 3: Higher-Order Layers** -- Memory, evaluation, planning, observability.
- **Phase 4: Hardening** -- Security, resilience, performance, operational maturity.

### 6.2 Success Criteria

For each phase, define:

- What must be WORKING?
- What truth statuses are acceptable?
- What CI checks must pass?
- What documentation must exist?

---

## Kickoff Deliverables

At the end of a kickoff session, the following artifacts must exist:

1. **Project Manifest** -- The canonical description of the system's shape, entities, events, skills, agents, workflows, and layers.
2. **Truth Matrix** -- Every defined skill and surface mapped to its current truth status (most will be MISSING or STUB at kickoff).
3. **Architecture Decision Record #001** -- The foundational architecture decision.
4. **Directory Structure** -- The physical layout of the repository, aligned with the canonical decomposition.
5. **CI Pipeline Definition** -- At minimum: build, test, lint, truth-check.
6. **Security Baseline** -- Trust zones, access model, secret management approach.
7. **Phase 0 Checklist** -- Concrete tasks to complete the foundation before any feature work begins.

---

## Discipline

Do not start writing features before the foundation is laid. A project without a manifest is not a project. A project without truth tracking is a lie in progress. A project without a security model is a vulnerability in production. Build the operating system first. Then build on it.
