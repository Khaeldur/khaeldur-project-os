# ProjectOS Artifact Model

**Document Purpose:** Define what artifacts are in ProjectOS, how they are produced and consumed, how lineage is tracked, and how retention is governed.

**Owner:** ProjectOS Core Maintainers
**Last Updated:** 2026-03-12
**Status:** Active

---

## 1. Purpose

An artifact is any discrete, identifiable output produced by a ProjectOS component (agent, skill, workflow, or operator action). Artifacts are the tangible results of work. They are produced, consumed, evaluated, stored, and eventually expired.

Without artifact governance, systems accumulate undocumented, untracked outputs that become liabilities: orphaned files, unreferenced reports, unversioned configurations, and stale evidence.

This document ensures that every artifact in ProjectOS has a known producer, defined consumers, tracked lineage, and a retention policy.

---

## 2. Artifact Classification

### 2.1 Artifact Types

| Type | Description | Examples |
|------|-------------|---------|
| **Report** | Structured document summarizing analysis, evaluation, or status. | Compliance report, health report, gap analysis, evaluation summary. |
| **Evidence** | Artifact produced to demonstrate that a condition was verified. | Audit evidence, test results, truth verification output, security scan results. |
| **Data** | Structured data output from processing, transformation, or retrieval. | Processed datasets, query results, aggregated metrics. |
| **Configuration** | Generated or validated configuration for system components. | Generated workflow definitions, validated pack configurations, migration scripts. |
| **Notification** | Alert or message produced for human or system consumption. | Incident alerts, status notifications, approval requests. |
| **Plan** | Structured action plan produced by a planning agent or workflow. | Execution plans, remediation plans, migration plans. |
| **Model Output** | Result produced by an AI/ML model invocation. | Generated text, classifications, predictions, embeddings. |

### 2.2 Artifact Properties

Every artifact must have the following properties:

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string | Yes | Unique identifier. Format: `artifact-{type}-{uuid}`. |
| `type` | enum | Yes | One of the types defined in Section 2.1. |
| `name` | string | Yes | Human-readable name. |
| `version` | string | Yes | Version or generation timestamp. |
| `producer` | ProducerSpec | Yes | What produced this artifact (agent ID, skill ID, workflow ID, or operator ID). |
| `produced_at` | ISO 8601 timestamp | Yes | When the artifact was produced. |
| `schema_ref` | string | Yes | Reference to the schema this artifact conforms to. |
| `content_hash` | string | Yes | Cryptographic hash of the artifact content for integrity verification. |
| `storage_location` | string | Yes | Where the artifact is stored (storage tier and path). |
| `retention_class` | enum | Yes | Retention classification. See Section 5. |
| `consumers` | array[ConsumerSpec] | No | Known consumers of this artifact. Updated as consumers register. |
| `lineage` | LineageSpec | Yes | Provenance chain. See Section 4. |
| `data_classification` | string | Yes | Data classification level per `DATA_CLASSIFICATION.md`. |

---

## 3. Producer/Consumer Relationships

### 3.1 Producer Rules

1. **Every artifact has exactly one producer.** If multiple components collaborate to produce an artifact, the final assembler is the producer.
2. **Producers must be identifiable.** The producer field must resolve to a real component (agent, skill, workflow) or an authenticated operator.
3. **Producers are responsible for initial quality.** The producer must validate the artifact against its schema before storage.
4. **Producers declare the artifact's retention class.** Retention cannot be left undefined.

### 3.2 Consumer Rules

1. **Consumers register their dependency.** When a component starts depending on an artifact type, this dependency is recorded.
2. **Consumers validate on read.** Consumers must validate artifacts against the expected schema before use.
3. **Consumers must handle artifact absence.** If a required artifact does not exist or has expired, the consumer must handle this gracefully (error, fallback, or escalate).
4. **Consumer count informs retention.** Artifacts with active consumers must not be expired even if their base retention period has passed, until consumers are notified and migrated.

### 3.3 Relationship Tracking

| Relationship | Source | Target | Meaning |
|-------------|--------|--------|---------|
| `produces` | Agent, Skill, Workflow | Artifact | The source created the target. |
| `consumes` | Agent, Skill, Workflow | Artifact | The source reads or depends on the target. |
| `evaluates` | Evaluator | Artifact | The source assessed the quality of the target. |
| `derived_from` | Artifact | Artifact | The target was produced using the source as input. |
| `supersedes` | Artifact | Artifact | The source replaces the target (newer version). |

---

## 4. Lineage Tracking

### 4.1 What Lineage Captures

Lineage answers: Where did this artifact come from, and what was used to create it?

| Lineage Field | Description |
|---------------|-------------|
| `source_inputs` | What input artifacts or data were used to produce this artifact. |
| `producer_version` | What version of the producer (agent, skill, workflow) created this artifact. |
| `parameters` | What parameters or configuration were used during production. |
| `parent_artifacts` | If derived from other artifacts, references to the parent artifacts. |
| `production_context` | Relevant context: environment, trigger event, workflow execution ID. |

### 4.2 Lineage Rules

1. **Lineage is mandatory.** Every artifact must have lineage metadata. An artifact without lineage is an orphan.
2. **Lineage is immutable.** Once recorded, lineage cannot be modified. Errors in lineage are corrected by producing a new artifact with correct lineage and superseding the old one.
3. **Lineage is traversable.** Given any artifact, it must be possible to trace back through its entire production chain to the original inputs.
4. **Lineage supports audit.** Lineage metadata must be sufficient for an auditor to understand how an artifact was produced and whether that production was legitimate.

---

## 5. Retention Policy

### 5.1 Retention Classes

| Class | Retention Period | Description | Examples |
|-------|-----------------|-------------|---------|
| **Ephemeral** | 24 hours | Temporary artifacts that are consumed immediately and have no long-term value. | Intermediate processing results, temporary cache entries. |
| **Short-term** | 30 days | Operational artifacts that are useful for recent context but not long-term records. | Daily health reports, routine notifications, working drafts. |
| **Standard** | 1 year | Normal operational artifacts with ongoing reference value. | Evaluation reports, processed datasets, workflow execution records. |
| **Long-term** | 3 years | Artifacts with compliance, audit, or historical significance. | Compliance evidence, audit reports, incident post-mortems. |
| **Permanent** | Indefinite | Artifacts that must be retained indefinitely. | Legal hold materials, foundational policy decisions, architectural decision records. |

### 5.2 Retention Rules

1. **Classification at creation.** Every artifact is classified at creation time. Unclassified artifacts default to Short-term and generate an alert.
2. **No silent expiry.** Before an artifact expires, the system checks for active consumers and alerts if any exist.
3. **Expiry is logged.** Every artifact expiry is recorded in the event store.
4. **Legal hold overrides retention.** If a legal hold applies, the artifact is retained regardless of its retention class.
5. **Retention can be extended, not shortened.** Once classified, retention can be upgraded (Short-term to Standard) but not downgraded without governance review.

---

## 6. How to Update This Document

1. **Adding an artifact type:** Submit a PR with the type definition following the format in Section 2.1.
2. **Modifying retention classes:** Requires governance review. Changes affect all existing artifacts.
3. **Changing lineage requirements:** Requires RFC process. Lineage changes affect all producers.
4. **Adding relationship types:** Requires architecture review.

---

## 7. Minimum Standards

- Every artifact in ProjectOS must have all required properties from Section 2.2.
- Every artifact must have a defined producer, retention class, and lineage.
- Artifacts must be validated against their schema before storage.
- Artifact integrity (content hash) must be verified on retrieval.
- Lineage must be complete and traversable.
- Retention policies must be enforced automatically.
- Artifact expiry must be logged and consumer-aware.
- Orphan artifacts (no producer, no lineage) must be flagged for investigation.
