# ProjectOS Roadmap

**Document Purpose:** Define the strategic direction, phased goals, and delivery timeline for ProjectOS from its current v0.1 foundation through maturity. This roadmap is the single source of truth for what is planned, what is in progress, and what is deferred.

**Owner:** ProjectOS Core Maintainers
**Last Updated:** 2026-03-12
**Status:** Active

---

## 1. Purpose

This roadmap translates the ProjectOS vision into actionable phases. Every item listed here must trace back to the singular universal core framework defined in `SINGULARITY.md`. Features that do not serve the core framework do not belong on this roadmap.

The roadmap serves three audiences:
- **Contributors** who need to know what to build next and why.
- **Adopters** who need to understand what is available now versus what is planned.
- **Governance reviewers** who need to verify that planned work aligns with stated principles.

---

## 2. Current State: v0.1 Foundation

The v0.1 foundation establishes the structural skeleton of ProjectOS. It includes:

- Core directory structure and project layout
- Foundational policy documents (security, integrity, access control)
- Singularity framework definition
- Stub-level packs (not yet functional)
- Schema definitions (draft)
- No executable CLI, no agent runtime, no workflow engine

**What v0.1 proves:** The conceptual model holds together. The policy framework is coherent. The directory structure supports the intended architecture.

**What v0.1 does not prove:** That any of this works in practice. That is the job of the phases below.

---

## 3. Phased Timeline

### Phase 1: Near-Term (v0.2 -- v0.4)

**Objective:** Make ProjectOS usable for a single operator on a single repository.

| Milestone | Target | Description | Dependencies |
|-----------|--------|-------------|--------------|
| CLI Foundation | v0.2 | Scaffold, init, validate, status commands. The CLI is the primary interface for all ProjectOS operations. | None |
| Pack Activation | v0.2 | Promote at least 3 packs from stub to functional: compliance-baseline, reliability-baseline, security-baseline. Each pack must pass its own truth verification. | CLI Foundation |
| Brownfield Adapter | v0.3 | Enable ProjectOS adoption in existing repositories without requiring greenfield structure. Detect existing configs, map to ProjectOS schema, generate gap reports. | CLI Foundation, Pack Activation |
| Extended Packs | v0.3 | Add packs for: observability, cost-governance, incident-response, data-classification. Each must meet minimum pack standards. | Pack Activation |
| Schema Validation | v0.4 | All schemas enforced at CLI level. Invalid configurations rejected with actionable error messages. | CLI Foundation |
| Truth Verification CLI | v0.4 | `projectos verify` command that runs Feature Truth Matrix checks against actual repository state. | CLI Foundation, Schema Validation |

**Phase 1 Exit Criteria:**
- A new user can run `projectos init` on an existing repo and get a meaningful gap report.
- At least 6 packs are functional (not stub).
- `projectos verify` produces accurate truth/gap reports.
- All Phase 1 features have unit and integration tests.

---

### Phase 2: Medium-Term (v0.5 -- v0.8)

**Objective:** Enable automated operations, persistent state, and evaluatable outcomes.

| Milestone | Target | Description | Dependencies |
|-----------|--------|-------------|--------------|
| Agent Runtime | v0.5 | Core agent execution engine. Agents can be defined, scheduled, triggered, observed, and terminated. See `AGENTS.md`. | Phase 1 complete |
| Skill Registry | v0.5 | Skills are registered, versioned, dependency-checked, and invocable by agents. See `SKILLS.md`. | Agent Runtime |
| Workflow Engine | v0.6 | Multi-step workflows with defined triggers, contracts, failure handling, and recovery. See `WORKFLOWS.md`. | Agent Runtime, Skill Registry |
| Memory Persistence | v0.6 | Structured memory store with write policies, evidence requirements, retention rules, and retrieval contracts. See `MEMORY_POLICY.md`. | Agent Runtime |
| Evaluation Harness | v0.7 | Pluggable evaluators that score agent outputs, workflow results, and system state. Score scales, thresholds, and downstream actions defined. See `EVALUATION_POLICY.md`. | Agent Runtime, Workflow Engine |
| Dashboard Foundation | v0.8 | Read-only operational dashboard: system health, agent status, workflow state, evaluation scores, gap tracking. | All Phase 2 milestones |

**Phase 2 Exit Criteria:**
- An agent can be defined, triggered, execute a workflow using skills, write to memory, and be evaluated.
- The full cycle (trigger -> execute -> evaluate -> persist) is observable and auditable.
- Dashboard displays real system state, not mock data.
- All Phase 2 features have contract tests in addition to unit and integration tests.

---

### Phase 3: Long-Term (v0.9 -- v1.x)

**Objective:** Enable multi-repository governance, continuous verification, and organizational-scale adoption.

| Milestone | Target | Description | Dependencies |
|-----------|--------|-------------|--------------|
| Multi-Repo Governance | v0.9 | A single ProjectOS instance governs multiple repositories. Aggregated truth matrices, cross-repo policies, unified dashboards. | Phase 2 complete |
| Continuous Truth Verification | v0.9 | Truth verification runs on every commit, PR, and scheduled interval. Drift detection with automated alerting. | Multi-Repo Governance |
| ISO-Aligned Audit Evidence | v1.0 | Generate audit evidence packages aligned with ISO 27001, SOC 2, and similar frameworks. Evidence is generated from actual system state, not templates. No certification claimed. | Continuous Truth Verification |
| Federated Instances | v1.x | Multiple ProjectOS instances coordinate across organizational boundaries. Shared policy libraries, federated dashboards, cross-instance trust. | Multi-Repo Governance |
| Advanced Agent Patterns | v1.x | Multi-agent coordination, agent-to-agent delegation, conflict resolution, collaborative planning. | Phase 2 Agent Runtime |
| Ecosystem Packs | v1.x | Community-contributed packs with a submission, review, and trust-scoring pipeline. | Extended Packs, Evaluation Harness |

**Phase 3 Exit Criteria:**
- ProjectOS can govern 10+ repositories from a single control plane.
- Audit evidence generation produces substantive artifacts traceable to real state.
- Federated instances can share policies and aggregate dashboards.
- Community pack pipeline has at least 5 externally contributed packs passing quality gates.

---

## 4. What Is Explicitly Not On This Roadmap

- **SaaS hosting of ProjectOS.** ProjectOS is designed to run where you run it.
- **AI model training or fine-tuning.** ProjectOS orchestrates agents; it does not build models.
- **Compliance certification services.** ProjectOS generates evidence; it does not certify.
- **Replacing existing CI/CD systems.** ProjectOS integrates with them; it does not replace them.

---

## 5. Required Sections for Roadmap Updates

Every roadmap update must include:

1. **Justification** -- Why is this item being added, moved, or removed?
2. **Traceability** -- Which core framework principle does this serve?
3. **Dependencies** -- What must be complete before this can begin?
4. **Exit Criteria** -- How do we know this is done?
5. **Owner** -- Who is responsible for delivery?

---

## 6. How to Update This Document

1. Propose changes via pull request.
2. Each proposed change must include justification and traceability to `SINGULARITY.md`.
3. Changes to Phase 1 require one maintainer approval.
4. Changes to Phase 2 or Phase 3 require two maintainer approvals.
5. Removing items requires explicit documentation of why and where the need went.
6. Version the document header on every merge.

---

## 7. Minimum Standards

- Every roadmap item must have a target version.
- Every roadmap item must have defined exit criteria.
- No item may exist without a traceable link to a core framework principle.
- Items without an owner for more than 30 days must be flagged in the Known Gaps register.
- The roadmap must be reviewed and affirmed (or updated) at least once per release cycle.
