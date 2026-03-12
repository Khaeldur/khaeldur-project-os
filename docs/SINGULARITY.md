# Singularity

> The highest law of the framework.

## Purpose

The Singularity Principle exists to prevent ProjectOS from fragmenting into disconnected mini-frameworks, incompatible packs, duplicated rules, conflicting workflows, or inconsistent maturity models across projects.

Without singularity, every domain pack becomes its own universe. Every project invents its own truth vocabulary. Every team builds its own control model. The framework loses coherence and becomes a prompt collection.

With singularity, every project can be upgraded, compared, audited, and evolved through the same universal system.

## The Ten Invariant Laws

### 1. One Universal Core

There must be one coherent operating model across all supported domains. The core defines truth, control, architecture, memory, evaluation, observability, provenance, and security. Domain packs extend this core. They never replace it.

### 2. One Canonical Grammar

All projects should be explainable through the same core primitives:

- Canonical entities
- Canonical events
- Skills
- Agents
- Workflows
- Cron jobs
- CI / continuous verification
- Internal tools
- Rules
- Markdown control files
- Higher-order layers
- Security / resilience controls

### 3. One Truth Model

All projects must use the same truth language:

| Status | Meaning |
|---|---|
| `WORKING` | Implemented, wired, tested, evidenced |
| `PARTIAL` | Real but incomplete |
| `STUB` | Placeholder or shallow implementation |
| `DEAD` | Exists but disconnected or unused |
| `MISLEADING` | Surface suggests a capability that is not real |
| `MISSING` | Not implemented |
| `NOT VERIFIED` | Claimed or assumed without proof |

No project may invent incompatible truth states. If a domain requires additional granularity, it must be expressed as metadata on these statuses, not as replacement statuses.

### 4. One Layer Model

All projects should be reasoned about through the same major layers:

1. **Truth** — what is actually real
2. **Architecture** — how the system is decomposed
3. **Operations** — what keeps the system alive
4. **Intelligence** — what remembers, evaluates, plans, and reasons
5. **Control** — what governs permissions, approvals, and boundaries
6. **Business** — what connects to users, revenue, and outcomes
7. **Documentation / Governance** — what is written down and enforced
8. **Security / Trust / Resilience** — what survives adversity

### 5. One Manifest-Driven System

Each project may differ in domain and maturity, but must still resolve into a single `projectos.yaml` manifest that declares its identity, layers, rules, and governance posture.

### 6. One Extension Logic

Domain packs may extend the system by:
- Adding domain-specific risks, skills, agents, or workflows
- Emphasizing certain layers or controls
- Providing domain-specific templates

Domain packs may NOT:
- Replace the truth vocabulary
- Define incompatible permission models
- Create parallel layer structures
- Introduce disconnected manifest formats

### 7. One Control Philosophy

Permissions, approvals, observability, provenance, memory, and evaluation must follow one consistent control model across all projects and packs.

### 8. One Documentation Logic

All projects share the same control-file philosophy:
- `docs/` contains governance and architecture documentation
- Each doc has a defined purpose, required sections, and update rules
- Docs are living artifacts, not write-once files

### 9. One Migration Direction

Every messy repo should be adaptable toward the same universal operating model. The migration path is always:
1. Audit current state
2. Install truth tracking
3. Add control files
4. Define skills, agents, workflows
5. Establish security posture
6. Align to manifest

### 10. No Parallel Universes

Prefer extending the singular core over creating disconnected systems. If two packs need different behaviors, the difference must be expressed as configuration or extension, not as a fork.

## Anti-Fragmentation Rules

1. No pack may define its own truth vocabulary
2. No pack may create a parallel manifest format
3. No pack may introduce a layer that does not map to the universal layer model
4. No tool may require a pack-specific configuration that bypasses the manifest
5. No prompt may contradict the singularity laws
6. No contributor may introduce a "domain-specific core" that replaces the universal core
7. No CI check may enforce pack-local rules that conflict with universal rules

## Extension Rules

To extend the framework without breaking singularity:

1. Define your extension as a pack under `packs/`
2. Declare what risks, skills, agents, or workflows the pack adds
3. Map all additions to the universal layer model
4. Use the universal truth vocabulary
5. Resolve into the same `projectos.yaml` manifest structure
6. Document how the pack relates to the universal core

## Migration Direction

All repos should move toward the singular operating model over time:

```
Scattered files → Audited structure → Truth tracking → Control files →
Skills/agents/workflows → Security posture → Manifest-driven governance →
Singular operating system
```

## How to Update This Document

This document may only be updated to:
- Clarify existing laws (not weaken them)
- Add new anti-fragmentation rules
- Add new extension guidance
- Reflect new universal primitives added to the core

Changes that weaken singularity require explicit justification and community review.
