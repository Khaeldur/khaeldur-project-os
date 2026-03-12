# ProjectOS Memory Governance Policy

**Document Purpose:** Define what gets remembered in ProjectOS, how memory writes are governed, retrieval rules, decay policy, and the direction for multi-agent memory governance.

**Owner:** ProjectOS Core Maintainers
**Last Updated:** 2026-03-12
**Status:** Active (Definition phase -- no memory persistence exists yet; see GAP-004)

---

## 1. Purpose

Memory in ProjectOS is structured, governed state that persists across agent executions, workflow runs, and sessions. Memory is not a cache. Memory is not a log. Memory is the system's accumulated knowledge -- facts, observations, decisions, and context -- that agents use to reason better over time.

Ungoverned memory is dangerous. Without policy, memory accumulates noise, propagates errors, and creates false confidence. This document ensures that every memory write is justified, sourced, and subject to retention rules.

---

## 2. What Gets Remembered

### 2.1 Memory Categories

| Category | Description | Examples | Retention Default |
|----------|-------------|---------|-------------------|
| **Fact** | A verifiable statement about the system, environment, or domain. | "Repository X has 3 critical vulnerabilities as of 2026-03-12." "Pack compliance-baseline is at version 0.2.1." | Standard (1 year). Refreshed on re-verification. |
| **Observation** | A pattern, trend, or inference drawn from data. | "Deployment frequency has increased 40% over the past quarter." "Agent evaluator-001 consistently scores lower on Saturday runs." | Standard (1 year). Subject to re-evaluation. |
| **Decision** | A record of a choice made, including context, alternatives considered, and rationale. | "Selected retry-with-backoff over circuit-breaker for integration-github based on failure pattern analysis." | Long-term (3 years). Decisions inform future decisions. |
| **Context** | Situational information relevant to ongoing or future operations. | "Organization is preparing for SOC 2 audit in Q3 2026." "Team X prefers YAML over JSON for configuration." | Short-term (30 days) unless promoted. |
| **Error Pattern** | Recurring failure patterns and their known causes. | "Integration-aws-s3 fails with 403 on first call after credential rotation; succeeds on retry." | Standard (1 year). |

### 2.2 What Must Not Be Remembered

| Exclusion | Reason |
|-----------|--------|
| Raw secrets or credentials. | Secrets belong in the secret management system, never in memory. |
| Personally identifiable information (PII) without classification. | PII requires explicit classification and handling per DATA_CLASSIFICATION.md. |
| Unverified claims without sourcing. | Memory must not contain assertions without evidence. |
| Temporary processing state. | Intermediate computation results belong in execution context, not persistent memory. |
| Opinions or preferences without attribution. | Memory stores what was decided and why, not ungrounded preferences. |

---

## 3. Memory Write Requirements

### 3.1 Write Contract

Every memory write must include:

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `memory_id` | string | Yes | Unique identifier. Format: `memory-{source}-{uuid}`. |
| `category` | enum | Yes | One of the categories in Section 2.1. |
| `content` | object | Yes | The memory content, structured per the category schema. |
| `source` | SourceSpec | Yes | What produced this memory: agent ID, workflow ID, operator ID, external source. |
| `evidence` | array[EvidenceRef] | Yes | What evidence supports this memory. At least one reference required. Evidence can be: artifact ID, log entry, external document, observation trace. |
| `confidence` | float (0.0-1.0) | Yes | How confident the source is in this memory's accuracy. |
| `retention_class` | enum | Yes | Retention classification per Section 5. |
| `created_at` | ISO 8601 | Yes | When the memory was created. |
| `created_by` | string | Yes | Who or what created the memory (must match source). |
| `tags` | array[string] | No | Freeform tags for retrieval and categorization. |
| `supersedes` | string | No | If this memory replaces a previous memory, reference the old memory ID. |

### 3.2 Write Validation Rules

1. **Source is mandatory.** A memory without a source is rejected. Anonymous memories are not permitted.
2. **Evidence is mandatory.** A memory without evidence is rejected. The system does not store unsupported claims.
3. **Confidence is honest.** A confidence of 1.0 means the memory is verified fact. A confidence of 0.5 means it is uncertain. Inflated confidence is a policy violation.
4. **Category must match content.** A "fact" must be verifiable. An "observation" must cite the data it was drawn from. A "decision" must include alternatives and rationale.
5. **Duplicates are detected.** Before writing, the memory system checks for existing memories with similar content. Duplicates are either merged (with updated confidence and evidence) or rejected.
6. **Write authority is checked.** Not every agent can write to every memory category. See `CONTROL_POLICY.md` for permission matrix.

---

## 4. Retrieval Rules

### 4.1 Retrieval Contract

Memory retrieval operations must specify:

| Field | Description |
|-------|-------------|
| `requester` | Who is requesting the memory (agent ID, workflow ID, operator ID). |
| `query` | What is being looked for (category, tags, time range, content search). |
| `purpose` | Why this memory is being retrieved. Logged for audit. |
| `minimum_confidence` | Minimum confidence threshold for returned memories. |
| `freshness` | Maximum age of returned memories. |

### 4.2 Retrieval Rules

1. **Access control.** Not every component can access every memory. Retrieval respects the permission model in `CONTROL_POLICY.md`.
2. **Confidence-aware.** Retrieval results include confidence scores. Consumers must handle low-confidence memories appropriately (not treat them as facts).
3. **Freshness-aware.** Stale memories are flagged. Memories past their freshness window are still returned but marked as potentially outdated.
4. **Audit logged.** Every retrieval is logged: who requested what, when, and for what purpose.
5. **No silent fallback.** If no memories match the query, the retrieval returns an explicit empty result. It does not fabricate or interpolate.

---

## 5. Decay Policy

### 5.1 What Decay Means

Decay is the process by which memories lose relevance and are eventually archived or removed. Decay is not deletion -- it is a managed lifecycle.

### 5.2 Decay Schedule

| Retention Class | Active Period | Decay Period | Archive Period | Removal |
|----------------|---------------|-------------|----------------|---------|
| **Ephemeral** | 24 hours | None | None | Removed after active period. |
| **Short-term** | 30 days | 30-60 days: confidence reduced by 0.1. | 60-90 days: archived. | Removed after 90 days unless promoted. |
| **Standard** | 1 year | 1-2 years: flagged as aging. Confidence reduced by 0.1. | 2-3 years: archived. | Removed after 3 years unless promoted. |
| **Long-term** | 3 years | 3-5 years: flagged as aging. | 5+ years: archived. | Reviewed for permanent retention or removal. |
| **Permanent** | Indefinite | No decay. | No archival. | Only removed by governance decision. |

### 5.3 Decay Rules

1. **Decay is automatic.** The memory system applies decay on schedule without requiring manual intervention.
2. **Decay is logged.** Every decay event (confidence reduction, archival, removal) is logged.
3. **Consumers are notified.** Before a memory is archived or removed, registered consumers are notified.
4. **Re-verification resets decay.** If a memory is re-verified (new evidence confirms its accuracy), the decay clock resets.
5. **Promotion is explicit.** Moving a memory to a longer retention class requires justification and approval.
6. **Removal is auditable.** Removed memories are recorded in the audit trail (the fact that they existed and were removed, not necessarily the content).

---

## 6. Multi-Agent Memory Governance (Direction)

As ProjectOS evolves to support multiple agents operating concurrently, memory governance becomes more complex. This section defines the intended direction.

### 6.1 Challenges

- **Conflicting memories.** Two agents may write contradictory memories about the same subject.
- **Attribution.** When an agent writes a memory based on another agent's output, the lineage must be clear.
- **Shared vs. private memory.** Some memories are relevant to all agents. Others are specific to one agent's context.
- **Memory pollution.** A misbehaving agent could flood the memory store with low-quality writes.

### 6.2 Planned Governance Mechanisms

| Mechanism | Description | Target Phase |
|-----------|-------------|-------------|
| **Memory namespaces** | Agents write to their own namespace by default. Cross-namespace writes require elevated permission. | Phase 2 |
| **Conflict resolution** | When two memories contradict, the system flags the conflict and requires resolution (higher-confidence wins, newer-evidence wins, or human resolution). | Phase 2 |
| **Write quotas** | Agents have bounded write rates to prevent memory pollution. | Phase 2 |
| **Memory curator agent** | A dedicated agent (see `AGENTS.md`) that reviews memory writes for quality, consistency, and policy compliance. | Phase 3 |
| **Consensus memories** | Memories that multiple agents agree on are flagged as higher-confidence than single-agent memories. | Phase 3 |

---

## 7. How to Update This Document

1. **Adding a memory category:** Submit a PR with the category definition, description, examples, and default retention.
2. **Changing write requirements:** Requires RFC process. Changes affect all memory producers.
3. **Modifying decay schedules:** Requires governance review. Changes affect all existing memories.
4. **Updating multi-agent direction:** Based on design decisions during Phase 2 and Phase 3 development.

---

## 8. Minimum Standards

- Every memory write must include source, evidence, and confidence.
- Memory writes without evidence are rejected.
- Memory retrieval is access-controlled and audit-logged.
- Decay is enforced automatically on schedule.
- Secrets and unclassified PII must never enter the memory store.
- Memory conflicts must be flagged, not silently overwritten.
- The memory system must be auditable: what was stored, by whom, when, and why.
- Memory store size and growth must be monitored (see `OBSERVABILITY.md`).
