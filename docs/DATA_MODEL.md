# ProjectOS Data Model

**Document Purpose:** Define the canonical data entities, their relationships, storage patterns, schema governance, and migration strategy for all data managed by ProjectOS.

**Owner:** ProjectOS Core Maintainers
**Last Updated:** 2026-03-12
**Status:** Active

---

## 1. Purpose

Every system has a data model, whether or not it is documented. This document ensures that ProjectOS has an explicit, governed data model so that all components agree on what data exists, what it means, how it is structured, and how it evolves.

The data model is the contract between producers and consumers. If two components disagree about what a field means, the data model is the authority.

---

## 2. Canonical Entities

### 2.1 Entity Overview

| Entity | Description | Primary Key Format | Owner |
|--------|-------------|-------------------|-------|
| **Agent** | An autonomous entity with a mission, boundaries, and observable behavior. | `agent-{domain}-{name}` | Agent System |
| **Skill** | A discrete, reusable unit of capability. | `skill-{domain}-{verb}` | Skill Registry |
| **Workflow** | A governed sequence of steps producing defined outputs. | `workflow-{domain}-{name}` | Workflow Engine |
| **Pack** | A bundle of policies, schemas, and checks for a governance domain. | `pack-{domain}` | Pack System |
| **Artifact** | Any produced output: reports, data files, evaluations, evidence packages. | `artifact-{type}-{uuid}` | Artifact System |
| **Memory** | A stored fact, observation, or decision with provenance metadata. | `memory-{source}-{uuid}` | Memory System |
| **Evaluation** | A structured assessment of quality, compliance, or correctness. | `eval-{evaluator}-{target}-{timestamp}` | Evaluation System |
| **Integration** | A connection to an external system with auth, health, and execution contracts. | `integration-{system}-{instance}` | Integration System |
| **Event** | A recorded occurrence within the system (trigger, state change, failure). | `event-{source}-{uuid}` | Event Bus |
| **Configuration** | A set of parameters governing system behavior for a given scope. | `config-{scope}-{version}` | Configuration System |

### 2.2 Entity Relationships

```
Pack ----[contains]----> Schema Definitions
Pack ----[enforces]----> Configuration
Agent ---[uses]--------> Skill
Agent ---[executes]----> Workflow
Agent ---[produces]----> Artifact
Agent ---[writes]------> Memory
Agent ---[triggers]----> Event
Workflow -[invokes]----> Skill
Workflow -[produces]---> Artifact
Workflow -[emits]------> Event
Skill ---[produces]----> Artifact
Skill ---[consumes]----> Integration
Evaluation [evaluates]-> Artifact | Agent | Workflow
Memory --[references]--> Artifact | Event | Evaluation
```

### 2.3 Entity Detail: Core Fields

Every entity shares a set of core metadata fields:

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | string | Yes | Unique identifier following the entity's key format. |
| `version` | semver | Yes | Entity definition version. |
| `created_at` | ISO 8601 timestamp | Yes | When the entity was created. |
| `created_by` | string | Yes | Who or what created the entity (user ID, agent ID, system). |
| `updated_at` | ISO 8601 timestamp | Yes | When the entity was last modified. |
| `updated_by` | string | Yes | Who or what last modified the entity. |
| `status` | enum | Yes | Current lifecycle status. Values are entity-specific. |
| `tags` | array[string] | No | Freeform tags for categorization and filtering. |
| `metadata` | object | No | Entity-specific extended metadata. Schema varies by entity type. |

---

## 3. Storage Patterns

### 3.1 Storage Strategy

ProjectOS uses a tiered storage approach:

| Tier | Purpose | Characteristics | Examples |
|------|---------|----------------|----------|
| **Configuration Store** | Entity definitions, schemas, policies. | Version-controlled. Declarative. Git-backed. | Agent definitions, pack schemas, workflow definitions. |
| **Operational Store** | Runtime state, execution records, current status. | Transactional. Queryable. Low-latency. | Agent execution state, workflow progress, integration health. |
| **Artifact Store** | Produced outputs, evidence, reports. | Content-addressable. Immutable after write. Retained per policy. | Evaluation reports, compliance evidence, generated documents. |
| **Memory Store** | Facts, observations, decisions with provenance. | Append-primary. Governed by memory policy. | Agent observations, decision records, historical context. |
| **Event Store** | System events in chronological order. | Append-only. Ordered. Replayable. | Triggers, state changes, failures, alerts. |

### 3.2 Storage Principles

1. **Separation of definition and state.** Entity definitions (what something is) live in the Configuration Store. Entity runtime state (what something is doing) lives in the Operational Store.
2. **Immutability where possible.** Artifacts and events are immutable after creation. Changes produce new versions, not mutations.
3. **Provenance on every write.** Every data write records who, when, why, and with what authority. See `PROVENANCE_POLICY.md`.
4. **Schema enforcement.** Data entering any store must validate against its entity schema. Invalid data is rejected with actionable errors.
5. **Retention-aware.** Every stored item has a retention classification. See `ARTIFACTS.md` for artifact retention.

---

## 4. Schema Governance

### 4.1 Schema Lifecycle

```
Proposed --> Reviewed --> Approved --> Published --> Active --> Deprecated --> Retired
```

- **Proposed:** Schema change is submitted as a PR with rationale.
- **Reviewed:** Schema change is reviewed for backward compatibility, consistency, and necessity.
- **Approved:** Schema change is accepted by maintainers.
- **Published:** Schema is available in the schema registry.
- **Active:** Schema is in production use.
- **Deprecated:** Schema is marked for replacement. Consumers have a migration window.
- **Retired:** Schema is removed. All consumers have migrated.

### 4.2 Schema Change Rules

| Change Type | Backward Compatible | Process Required |
|-------------|--------------------|--------------------|
| Add optional field | Yes | Standard PR review. |
| Add required field with default | Yes | Standard PR review. |
| Add required field without default | No | Migration plan required. Major version bump. |
| Remove field | No | Deprecation period required. Major version bump. |
| Rename field | No | Treat as remove + add. Major version bump. |
| Change field type | No | Migration plan required. Major version bump. |
| Add enum value | Yes | Standard PR review. |
| Remove enum value | No | Migration plan required. Major version bump. |

### 4.3 Schema Validation Requirements

- All schemas are defined in a machine-readable format (JSON Schema or equivalent).
- Validation runs at write time for all stores.
- Validation errors include: which field failed, why, and what was expected.
- Schemas are versioned alongside the entities they govern.
- The schema registry is the single source of truth for all entity schemas.

---

## 5. Migration Strategy

### 5.1 When Migrations Are Required

A data migration is required when:
- A schema change is backward-incompatible.
- A storage tier is being changed or upgraded.
- Entity relationships are being restructured.
- Data from an external system is being onboarded.

### 5.2 Migration Requirements

| Requirement | Description |
|-------------|-------------|
| **Reversibility** | Every migration must have a rollback path. If the migration fails, the previous state must be restorable. |
| **Testing** | Migrations must be tested against representative data before execution. Test data must include edge cases. |
| **Dry run** | Migrations must support a dry-run mode that reports what would change without changing it. |
| **Progress tracking** | Long-running migrations must report progress (records processed, estimated time remaining). |
| **Data validation** | Post-migration validation must confirm that all migrated data passes the new schema. |
| **Audit trail** | Migration execution is recorded: who initiated it, when, what changed, success/failure. |

### 5.3 Migration Execution Process

1. Propose migration with rationale and rollback plan.
2. Review migration for correctness and safety.
3. Execute dry run on test data.
4. Execute dry run on production data (read-only).
5. Execute migration with monitoring.
6. Validate migrated data.
7. Confirm success or rollback.
8. Document migration outcome.

---

## 6. Data Classification

Data managed by ProjectOS is classified per `DATA_CLASSIFICATION.md`. The data model respects classification by:

- Storing classified data only in approved storage tiers.
- Enforcing access controls based on classification level.
- Applying encryption requirements based on classification.
- Respecting retention requirements based on classification.

---

## 7. How to Update This Document

1. **Adding a new entity:** Submit a PR with the entity definition following the format in Section 2. Include: description, primary key format, core fields, relationships.
2. **Modifying an existing entity:** Follow schema change rules in Section 4.2. Include migration plan if backward-incompatible.
3. **Adding a storage tier:** Requires architecture review. Must justify why existing tiers are insufficient.
4. **Updating migration strategy:** Based on operational learnings. Document what changed and why.

---

## 8. Minimum Standards

- Every entity in ProjectOS must be defined in this document or a linked extension.
- Every entity must have a defined schema in the schema registry.
- Every data write must validate against the entity schema.
- Every data write must include provenance metadata.
- Schema changes must follow the governance process in Section 4.
- Backward-incompatible changes must include migration plans.
- Storage tier selection must be justified and documented.
- Data classification must be respected by all storage and access patterns.
