# ProjectOS Skill Model

**Document Purpose:** Define what a skill is within ProjectOS, the required properties every skill must have, how skills are composed and governed, and the canonical skill types.

**Owner:** ProjectOS Core Maintainers
**Last Updated:** 2026-03-12
**Status:** Active (Definition phase -- no skill registry exists yet)

---

## 1. Purpose

A skill is a discrete, reusable unit of capability. Skills are the building blocks that agents and workflows use to accomplish work. A skill does one thing well.

The distinction between an agent and a skill is fundamental:
- An **agent** has a mission, makes decisions, and has boundaries.
- A **skill** has a purpose, executes a defined operation, and returns a result.

Skills do not have missions. Skills do not make strategic decisions. Skills do not escalate. They execute, succeed or fail, and report.

---

## 2. Skill Contract: Required Properties

Every skill must define all of the following properties.

### 2.1 Property Table

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string | Yes | Unique identifier. Format: `skill-{domain}-{verb}`, e.g., `skill-data-ingest`. |
| `name` | string | Yes | Human-readable name. |
| `version` | semver | Yes | Skill definition version. Breaking changes require major version bump. |
| `purpose` | string | Yes | A single sentence describing what this skill does. Must be specific: "Ingest CSV files from S3 and validate against a provided schema" not "Handle data." |
| `inputs` | array[InputSpec] | Yes | What data this skill requires. Each input has a name, type, schema reference, and required/optional flag. |
| `outputs` | array[OutputSpec] | Yes | What this skill produces on success. Each output has a name, type, and schema reference. |
| `dependencies` | array[DependencySpec] | Yes | What external systems, libraries, or other skills this skill depends on. Empty array if none. |
| `failure_modes` | array[FailureMode] | Yes | How this skill can fail and what the caller should expect for each failure. Includes: error codes, retry guidance, and whether the failure is transient or permanent. |
| `tests` | array[TestSpec] | Yes | How this skill is tested. Must include: at least one happy-path test, at least one failure-path test, and at least one input validation test. |
| `documentation` | DocSpec | Yes | Skill documentation must include: usage examples, input/output examples, error handling guidance, and known limitations. |
| `timeout` | duration | Yes | Maximum execution time before the skill is considered failed. |
| `idempotent` | boolean | Yes | Whether calling this skill multiple times with the same input produces the same result. Callers depend on this for retry logic. |
| `owner` | string | Yes | Who is responsible for this skill's definition, behavior, and maintenance. |

### 2.2 Property Details

#### Purpose

The purpose must answer: "Given these inputs, what do I get back?" It is a functional description, not a strategic one. Compare:
- Bad: "Supports data processing pipeline."
- Good: "Accepts a JSON payload and a JSON Schema, validates the payload against the schema, and returns a validation report with pass/fail status and a list of violations."

#### Failure Modes

Every skill must enumerate its known failure modes. Unknown failures are still possible, but known ones must be documented. Each failure mode includes:

| Field | Description |
|-------|-------------|
| `code` | A unique error code for this failure mode. |
| `description` | What happened and why. |
| `transient` | Whether the failure is likely to resolve on retry. |
| `retry_guidance` | Whether and how to retry (max retries, backoff strategy). |
| `caller_action` | What the calling agent or workflow should do when this failure occurs. |

#### Idempotency

Skills must honestly declare their idempotency. A skill that writes to a database is not idempotent unless it uses upsert semantics. A skill that sends an email is not idempotent. Incorrectly declaring idempotency is a conformance violation because callers depend on this property for reliability.

---

## 3. Skill Lifecycle

```
Defined --> Registered --> Validated --> Available --> Invoked --> Completed
    |                                                    |           |
    v                                                    v           v
 Rejected                                            Failed     Deprecated
                                                        |
                                                        v
                                                    Retried (if transient)
```

- **Defined:** Skill specification is written.
- **Registered:** Skill is added to the skill registry with a unique ID.
- **Validated:** Skill passes schema validation, dependency checks, and test suite.
- **Available:** Skill is invocable by agents and workflows.
- **Invoked:** Skill is currently executing.
- **Completed:** Skill returned a result (success).
- **Failed:** Skill encountered an error. Failure mode determines next step.
- **Deprecated:** Skill is marked for removal. Existing consumers have a migration window.

---

## 4. Canonical Skill Types

### 4.1 Ingest Skill

| Field | Value |
|-------|-------|
| **Purpose Pattern** | Accept data from an external source, validate its structure, and make it available for downstream processing. |
| **Typical Inputs** | Source location (URL, path, API endpoint), authentication credentials reference, expected schema. |
| **Typical Outputs** | Ingested data artifact, ingestion metadata (record count, schema validation result, timestamp). |
| **Key Failure Modes** | Source unreachable, authentication failure, schema validation failure, size limit exceeded. |
| **Idempotent** | Typically yes if source data has not changed. |

### 4.2 Transform Skill

| Field | Value |
|-------|-------|
| **Purpose Pattern** | Accept data in one format or structure and produce it in another, applying defined transformation rules. |
| **Typical Inputs** | Source data artifact, transformation rules or mapping definition. |
| **Typical Outputs** | Transformed data artifact, transformation report (records processed, records skipped, errors). |
| **Key Failure Modes** | Invalid input data, transformation rule error, output schema violation. |
| **Idempotent** | Yes, if transformation rules are deterministic. |

### 4.3 Generate Skill

| Field | Value |
|-------|-------|
| **Purpose Pattern** | Produce a new artifact (document, report, code, configuration) based on defined inputs and templates or models. |
| **Typical Inputs** | Generation parameters, template or model reference, context data. |
| **Typical Outputs** | Generated artifact, generation metadata (model used, parameters, confidence). |
| **Key Failure Modes** | Model unavailable, context insufficient, output validation failure. |
| **Idempotent** | Not typically idempotent if using non-deterministic models. Must be declared. |

### 4.4 Evaluate Skill

| Field | Value |
|-------|-------|
| **Purpose Pattern** | Assess an artifact against defined criteria and produce a structured evaluation result. |
| **Typical Inputs** | Artifact to evaluate, evaluation criteria, scoring rubric. |
| **Typical Outputs** | Evaluation result (scores, pass/fail, narrative), confidence level. |
| **Key Failure Modes** | Missing evaluation criteria, artifact format mismatch, evaluator error. |
| **Idempotent** | Yes for deterministic rubrics. Not for model-based evaluation. Must be declared. |

### 4.5 Retrieve Skill

| Field | Value |
|-------|-------|
| **Purpose Pattern** | Fetch specific data or artifacts from a storage system based on query parameters. |
| **Typical Inputs** | Query parameters, storage reference, filter criteria. |
| **Typical Outputs** | Retrieved data or artifacts, retrieval metadata (result count, query time). |
| **Key Failure Modes** | Storage unreachable, query timeout, no results found, permission denied. |
| **Idempotent** | Yes, retrieval does not modify state. |

### 4.6 Validate Skill

| Field | Value |
|-------|-------|
| **Purpose Pattern** | Check whether data, configuration, or state meets defined validity rules and report violations. |
| **Typical Inputs** | Data or configuration to validate, validation rules or schema. |
| **Typical Outputs** | Validation result (valid/invalid), list of violations with severity and location. |
| **Key Failure Modes** | Invalid validation rules, input format mismatch. |
| **Idempotent** | Yes. |

### 4.7 Summarize Skill

| Field | Value |
|-------|-------|
| **Purpose Pattern** | Produce a concise summary of a larger body of data, text, or state. |
| **Typical Inputs** | Source material, summary parameters (length, focus, format). |
| **Typical Outputs** | Summary artifact, coverage metadata (what was included/excluded). |
| **Key Failure Modes** | Source too large, format unsupported, summary quality below threshold. |
| **Idempotent** | Depends on whether a deterministic or model-based summarizer is used. |

### 4.8 Score Skill

| Field | Value |
|-------|-------|
| **Purpose Pattern** | Assign a numeric or categorical score to an input based on a defined scoring model. |
| **Typical Inputs** | Item to score, scoring model reference, scoring parameters. |
| **Typical Outputs** | Score value, confidence level, scoring rationale. |
| **Key Failure Modes** | Scoring model unavailable, input incompatible with model, confidence below threshold. |
| **Idempotent** | Yes for deterministic models. Declare explicitly. |

### 4.9 Archive Skill

| Field | Value |
|-------|-------|
| **Purpose Pattern** | Move data or artifacts to long-term storage with appropriate metadata, retention tagging, and retrieval indexing. |
| **Typical Inputs** | Artifact to archive, retention policy reference, metadata tags. |
| **Typical Outputs** | Archive receipt (location, retrieval key, retention expiry). |
| **Key Failure Modes** | Storage full, retention policy undefined, metadata validation failure. |
| **Idempotent** | Yes if archive uses content-addressable storage. |

### 4.10 Alert Skill

| Field | Value |
|-------|-------|
| **Purpose Pattern** | Send a notification to a defined recipient or channel based on a triggering condition. |
| **Typical Inputs** | Alert payload, recipient specification, severity level, routing rules. |
| **Typical Outputs** | Alert delivery confirmation, delivery metadata (channel, timestamp, recipient). |
| **Key Failure Modes** | Recipient unreachable, channel unavailable, rate limit exceeded. |
| **Idempotent** | No. Sending an alert twice sends two alerts. Callers must handle deduplication. |

---

## 5. Skill Composition

Skills can be composed into sequences within workflows, but composition rules apply:

1. **Output-to-input compatibility.** The output schema of skill A must be compatible with the input schema of skill B when A feeds B.
2. **Failure propagation.** If skill A fails, the workflow must handle that failure before invoking skill B. Skills do not handle upstream failures.
3. **No circular dependencies.** Skill A cannot depend on skill B if skill B depends on skill A.
4. **Version pinning.** Workflows must pin skill versions. Floating versions are not permitted in production workflows.

---

## 6. How to Update This Document

1. **Adding a new skill type:** Submit a PR with the skill type definition following the template in Section 4.
2. **Modifying the skill contract:** Requires RFC process. Changes to required properties affect all existing skills.
3. **Deprecating a skill type:** Mark as deprecated with rationale and migration guidance. Remove after two release cycles.

---

## 7. Minimum Standards

- Every skill in ProjectOS must satisfy the full skill contract (Section 2).
- Skills must have passing tests before they can be registered.
- Skills must declare idempotency honestly.
- Skills must document all known failure modes.
- Skills must have a defined timeout.
- Skill documentation must include at least one usage example.
- Skills without an owner are not deployable.
