# Architecture

## Purpose

This document defines the system architecture of Khaeldur ProjectOS — its current state, target state, canonical entities, universal layer model, module boundaries, and architectural decisions.

## Project Purpose

ProjectOS is a singular AI operating system that adds truth, control, memory, evaluation, security, and workflow governance to software projects. It operates as a local-first framework driven by a manifest (`projectos.yaml`), structured documentation, audit tools, and extensible domain packs.

## Current State

ProjectOS v0.1 is a documentation-and-tooling foundation:

- Core documentation: defined and structured
- Manifest schema: defined and valid
- Audit tools: lightweight Python scripts
- Domain packs: stub-level README definitions
- CLI tooling: not yet implemented
- Agent runtime: not yet implemented
- Workflow engine: not yet implemented
- Memory persistence: not yet implemented

## Target State

The target architecture supports:

1. **Manifest-driven project governance** — every project resolves into `projectos.yaml`
2. **Truth tracking** — every feature has a verified status with evidence
3. **Skill/agent/workflow orchestration** — governed autonomous execution
4. **Memory management** — persistent, policy-governed context
5. **Evaluation discipline** — claims require proof, outputs require scoring
6. **Security architecture** — threat models, access control, incident response from day one
7. **Brownfield migration** — existing repos can adopt ProjectOS incrementally
8. **Multi-domain support** — domain packs extend the universal core

## Canonical Entities

These are the universal primitives that all projects reason about:

| Entity | Description |
|---|---|
| **Feature** | A user-facing or system-facing capability with a truth status |
| **Skill** | A reusable single-purpose unit of work |
| **Agent** | A goal-driven orchestrator that invokes skills within boundaries |
| **Workflow** | A deterministic pipeline with triggers, steps, and contracts |
| **Rule** | An enforceable operating law |
| **Policy** | A governance document that defines behavior boundaries |
| **Control** | A specific measure that enforces a policy |
| **Evidence** | A verifiable artifact that proves a claim |
| **Manifest** | The singular operating contract for a project |
| **Pack** | A domain extension that adds risks, skills, and emphasis |

## Canonical Events

Events that the system recognizes and can act upon:

| Event | Description |
|---|---|
| `feature.status.changed` | A feature's truth status was updated |
| `skill.executed` | A skill completed execution |
| `agent.action.requested` | An agent requested to perform an action |
| `agent.action.approved` | An agent action was approved |
| `agent.action.denied` | An agent action was denied |
| `workflow.started` | A workflow began execution |
| `workflow.completed` | A workflow finished |
| `workflow.failed` | A workflow failed at a step |
| `audit.completed` | An audit tool finished scanning |
| `truth.violation.detected` | A truth claim was found to be unsupported |
| `security.incident.detected` | A security event was identified |

## Universal Layer Model

Every project is reasoned about through eight layers:

### Layer 1: Truth
What is actually working, partial, stubbed, dead, misleading, missing, or unverified.

### Layer 2: Architecture
How the system decomposes into entities, events, modules, and boundaries.

### Layer 3: Operations
What keeps the system alive — cron jobs, retries, health checks, runbooks, queue monitoring.

### Layer 4: Intelligence
What remembers, evaluates, plans, retrieves, and reasons — memory, evaluation, planning, strategy.

### Layer 5: Control
What governs permissions, approvals, kill switches, audit trails, and rollback.

### Layer 6: Business
What connects to users, customers, revenue, attribution, experiments, and outcomes.

### Layer 7: Documentation / Governance
What is written down, what control files are mandatory, what decisions need durable records.

### Layer 8: Security / Trust / Resilience
What are the threats, abuse cases, containment strategies, and survivability measures.

## Module Boundaries

```
projectos.yaml          ← Singular manifest (source of project truth)
docs/                   ← Governance documentation (control files)
tools/                  ← Audit and operational tools
schemas/                ← Validation schemas for core entities
prompts/                ← Universal prompt library
packs/                  ← Domain extension packs
templates/              ← Reusable templates for docs, tools, schemas, CI
examples/               ← Usage examples
.github/workflows/      ← CI pipeline
```

## Source of Truth

| Artifact | Source of Truth |
|---|---|
| Project identity and configuration | `projectos.yaml` |
| Feature status | `docs/FEATURE_TRUTH_MATRIX.md` |
| Architecture decisions | `docs/ARCHITECTURE.md` (ADR section) |
| Security posture | `docs/SECURITY_ARCHITECTURE.md` |
| Rules | `docs/RULES.md` |
| Risk | `docs/RISK_REGISTER.md` |

## Local-First vs Service Split

**Current design: local-first only.**

- All tools run locally via Python
- All state is file-based (YAML, Markdown, JSON)
- No external service dependency for core functionality
- No database required
- No API server required

**Future service mode (planned):**

- Multi-repo governance dashboard
- Team-based truth tracking
- Centralized audit reporting
- Agent runtime with permission enforcement API

The local-first model must remain fully functional even when service mode exists.

## Architecture Decision Records

### ADR-001: Local-First Foundation

**Decision:** ProjectOS v0.1 operates entirely as a local-first, file-based system.

**Rationale:** Minimizes adoption friction. No infrastructure required. Any developer can use it immediately. Service mode can be added later without breaking local-first functionality.

**Status:** Accepted.

### ADR-002: Manifest-Driven Governance

**Decision:** Every project must resolve into a single `projectos.yaml` manifest.

**Rationale:** The manifest is the singular operating contract. It makes projects comparable, auditable, and governable through one consistent structure.

**Status:** Accepted.

### ADR-003: Domain Packs as Extensions

**Decision:** Domain-specific behavior is expressed through packs that extend the universal core.

**Rationale:** Packs prevent the core from becoming bloated with domain-specific logic. They also enforce the singularity principle by requiring alignment with the universal model.

**Status:** Accepted.

## Open Architecture Questions

1. **Agent runtime design** — How should agents be instantiated, bounded, and observed at runtime?
2. **Workflow engine** — Should ProjectOS include its own workflow engine or integrate with existing ones?
3. **Memory persistence** — File-based, SQLite, or pluggable backend?
4. **Multi-repo governance** — How should a single manifest-driven system span multiple repositories?
5. **Pack dependency model** — Can packs depend on other packs, or must they be independent?

## How to Update This Document

- Update the current state section as implementation progresses
- Add ADRs for significant architectural decisions
- Update module boundaries when new top-level directories are added
- Keep the canonical entity and event tables current
- Review open questions quarterly and close resolved ones
