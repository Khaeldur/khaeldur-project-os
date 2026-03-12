# ProjectOS Provenance Policy

**Document Purpose:** Define provenance tracking requirements for ProjectOS: who created what, when, why, with what authority, and how artifact origin is tracked through the system.

**Owner:** ProjectOS Core Maintainers
**Last Updated:** 2026-03-12
**Status:** Active

---

## 1. Purpose

Provenance is the record of origin and custody. In ProjectOS, provenance answers: Who created this? When? Why? With what authority? Using what inputs? Under what conditions?

Without provenance, trust is impossible. An artifact without provenance is an artifact you cannot verify, cannot audit, and cannot trust. A decision without provenance is a decision you cannot explain. A memory without provenance is a rumor.

This policy ensures that every significant action and artifact in ProjectOS carries a complete provenance chain.

---

## 2. Provenance Record Structure

### 2.1 Required Provenance Fields

Every provenance-tracked item must include:

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `provenance_id` | string | Yes | Unique identifier for this provenance record. |
| `subject_id` | string | Yes | The ID of the item this provenance describes (artifact ID, memory ID, decision ID). |
| `subject_type` | enum | Yes | What kind of item this is (artifact, memory, decision, configuration, event). |
| `created_by` | CreatorSpec | Yes | Who or what created this item. See Section 2.2. |
| `created_at` | ISO 8601 | Yes | When the item was created. Timestamp precision to milliseconds. |
| `authority` | AuthoritySpec | Yes | Under what authority the creation occurred. See Section 2.3. |
| `purpose` | string | Yes | Why this item was created. A brief statement of intent. |
| `inputs` | array[InputRef] | Yes | What inputs were used to create this item. References to source artifacts, data, or context. Empty array if no inputs (e.g., original observation). |
| `method` | string | Yes | How the item was created (skill ID, manual action, automated process). |
| `context` | ContextSpec | No | Additional context: environment, trigger event, workflow execution ID, session ID. |
| `integrity_hash` | string | Yes | Hash of the item content at creation time, for tamper detection. |

### 2.2 Creator Specification

| Field | Description |
|-------|-------------|
| `creator_type` | `agent`, `skill`, `workflow`, `operator`, `system`. |
| `creator_id` | Unique identifier of the creator (agent ID, operator ID, etc.). |
| `creator_version` | Version of the creator at the time of creation (for agents, skills, workflows). |

### 2.3 Authority Specification

| Field | Description |
|-------|-------------|
| `authority_type` | What grants the creator the right to create this item: `permission`, `delegation`, `approval`, `emergency`, `system_default`. |
| `authority_ref` | Reference to the specific permission, approval, or delegation that authorizes this action. |
| `authority_scope` | The scope within which this authority applies. |
| `authority_expires` | When this authority expires (if time-limited). |

---

## 3. What Requires Provenance

### 3.1 Mandatory Provenance

| Item Type | Why Provenance Is Required |
|-----------|--------------------------|
| **Artifacts** | Every produced output must be traceable to its creator, inputs, and method. |
| **Memory writes** | Every persistent memory entry must record who wrote it, why, and with what evidence. |
| **Decisions** | Every significant decision (approval, rejection, escalation, configuration change) must record who decided, the alternatives considered, and the rationale. |
| **Configuration changes** | Every change to system configuration must record who changed it, why, and what the previous value was. |
| **Permission grants** | Every permission grant must record who granted it, to whom, and under what authority. |
| **Evaluation results** | Every evaluation must record the evaluator, criteria used, and inputs assessed. |

### 3.2 Provenance Exemptions

| Item Type | Why Provenance Is Not Required |
|-----------|-------------------------------|
| **Debug logs** | High-volume, low-value items. Provenance is implicitly the log source. |
| **Ephemeral computation state** | Intermediate results during skill execution. Not persisted. |
| **Health check responses** | Routine, automated, high-frequency. Source is implicit. |

---

## 4. Artifact Origin Tracking

### 4.1 Origin Chain

Every artifact's provenance must support tracing back to its original inputs. This is the origin chain.

```
Artifact C
  |-- produced by: Workflow W, Step 3
  |-- inputs: Artifact B
        |-- produced by: Skill S, invoked by Agent A
        |-- inputs: Artifact A (original data)
              |-- produced by: Integration I (ingested from external system)
              |-- inputs: External Source (API endpoint, documented)
```

### 4.2 Origin Chain Rules

1. **Chains must be complete.** Every link in the chain must have a provenance record. A broken chain is a provenance gap.
2. **External origins are documented.** When the chain begins at an external system, the external source must be identified (system name, endpoint, access time).
3. **Transformations are recorded.** Each step in the chain that modifies data records what transformation was applied.
4. **Chains are traversable.** Given any artifact, the system must be able to retrieve the complete origin chain programmatically.
5. **Chain depth is bounded.** Origin chains deeper than 20 levels are flagged for review (potential complexity issue).

---

## 5. Provenance Verification

### 5.1 Integrity Verification

Provenance records include integrity hashes. Verification confirms that:
- The item has not been modified since its provenance was recorded.
- The provenance record itself has not been tampered with.
- The claimed creator actually had the claimed authority at the claimed time.

### 5.2 Verification Methods

| Method | What It Verifies | When Used |
|--------|-----------------|-----------|
| **Hash comparison** | Item content matches the integrity hash in the provenance record. | On every artifact retrieval. |
| **Authority validation** | The creator's claimed authority was valid at the creation time. | On audit review. |
| **Chain consistency** | Every input referenced in the origin chain exists and has valid provenance. | On audit review and truth verification. |
| **Timestamp validation** | Creation timestamps are consistent (no future dates, no dates before inputs were created). | Automated, continuous. |

---

## 6. Provenance for AI-Generated Content

AI-generated artifacts require additional provenance metadata:

| Field | Description |
|-------|-------------|
| `model_id` | Identifier of the AI model used. |
| `model_version` | Version of the model at invocation time. |
| `prompt_hash` | Hash of the prompt or instructions given to the model (not the full prompt, for security). |
| `temperature` | Generation parameters that affect output variability. |
| `human_review_status` | Whether the output has been reviewed by a human. Values: `unreviewed`, `reviewed`, `approved`, `rejected`. |

AI-generated content without provenance is indistinguishable from fabrication. This metadata ensures that AI outputs are traceable, evaluatable, and governable.

---

## 7. How to Update This Document

1. **Adding provenance requirements:** Submit a PR. New requirements must justify why existing fields are insufficient.
2. **Modifying provenance structure:** Requires RFC process. Changes affect all provenance records.
3. **Adding exemptions:** Requires governance review. Must justify why provenance is not needed.
4. **Updating AI provenance requirements:** Requires maintainer review.

---

## 8. Minimum Standards

- Every artifact, memory write, decision, configuration change, and permission grant must have a provenance record.
- Provenance records must include all required fields from Section 2.1.
- Origin chains must be complete and traversable.
- Integrity hashes must be present and verifiable.
- AI-generated content must include model provenance metadata.
- Provenance records are immutable. Corrections produce new records referencing the original.
- Provenance gaps are tracked in the Known Gaps register.
- Provenance verification is part of truth verification and audit processes.
- Provenance records follow the Long-term retention class (3 years minimum).
