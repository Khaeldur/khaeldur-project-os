# ProjectOS Advanced Layers Prompt

## Purpose

You are implementing higher-order layers within a ProjectOS-governed project. These layers sit above the foundational system (entities, events, skills, workflows) and provide the intelligence, governance, and strategic capabilities that transform a codebase from a reactive tool into an adaptive operating system.

Higher-order layers are not optional enhancements. They are the mechanisms through which a system becomes self-aware, self-correcting, and strategically coherent. However, they must be built on a solid foundation. Do not implement advanced layers until the base system has truth tracking, clean architecture, singularity alignment, contracts, tests, and observability in place.

---

## Layer Catalog

Each layer below is defined with its purpose, requirements, implementation guidance, and governance constraints. Layers are presented in dependency order -- earlier layers should generally be implemented before later ones.

---

### Layer 1: Memory

**Purpose:** Persist validated state beyond the immediate execution context. Memory is how the system accumulates knowledge, retains decisions, and avoids repeating work.

**What memory is NOT:** Memory is not a cache. Memory is not a log. Memory is not a dump of everything that happened. Memory is curated, validated, confidence-scored persistent knowledge.

**Implementation Requirements:**
- **Write Policy** -- Every memory write must specify: what is being stored, who/what requested it, what evidence supports it, a confidence score (0.0 to 1.0), and a timestamp.
- **Confidence Scoring** -- Not all memories are equally reliable. A memory derived from verified ground truth has higher confidence than a memory derived from a single agent's inference. Track this explicitly.
- **Provenance Chain** -- Every memory entry must be traceable to its source. What produced this knowledge? What inputs were used? When was it last validated?
- **Read Access Control** -- Not all consumers should read all memory. Define access boundaries. An analytics agent may read performance memory but not security memory.
- **Pruning Policy** -- Memory must be prunable. Define criteria for expiration: time-based (older than X), confidence-based (below threshold Y), contradiction-based (superseded by newer evidence), relevance-based (no reads in Z time).
- **Conflict Resolution** -- When two memory entries contradict each other, define resolution: newer wins, higher confidence wins, human review required, both retained with conflict flag.

**Governance Constraints:**
- Memory writes must go through a validation gate. No raw, unvalidated writes.
- Memory must not grow unbounded. Enforce size or entry count limits.
- Pruned entries must be logged (what was removed, why, when) for auditability.

---

### Layer 2: Evaluation

**Purpose:** Assess the quality, correctness, and reliability of system outputs, agent decisions, and process results.

**What evaluation is NOT:** Evaluation is not "did it crash?" Evaluation is a structured assessment against defined criteria with quantified results.

**Implementation Requirements:**
- **Evaluator Definition** -- Each evaluator has: a name, what it evaluates, what metrics it produces, what thresholds define acceptable/unacceptable.
- **Threshold Semantics** -- Define what scores mean. Is 0.8 good? Depends on the context. A safety evaluator at 0.8 might be catastrophic. A style evaluator at 0.8 might be excellent. Define semantics per evaluator.
- **Calibration** -- Evaluators must be calibrated. Compare evaluator outputs against ground truth. Track calibration drift over time. An evaluator that was accurate six months ago may not be accurate now.
- **Multi-Dimensional Scoring** -- Complex outputs may need multiple evaluation dimensions: correctness, completeness, safety, relevance, format compliance. Do not collapse multi-dimensional quality into a single number without documenting the trade-offs.
- **Feedback Loops** -- Evaluation results must feed back into the system. Low scores trigger re-processing, human review, or degraded confidence in downstream consumers.
- **Evaluation Registry** -- Maintain a registry of all evaluators: what they evaluate, their current calibration status, their threshold definitions, their failure modes.

**Governance Constraints:**
- Evaluators cannot evaluate themselves. Circular evaluation is meaningless.
- Threshold changes must be documented with rationale (ADR).
- Evaluator calibration must be refreshed on a defined schedule.

---

### Layer 3: Planning

**Purpose:** Determine what the system should do next, given current state, constraints, and objectives.

**What planning is NOT:** Planning is not a to-do list. Planning is constrained optimization under uncertainty.

**Implementation Requirements:**
- **Constraint Model** -- Define all constraints the planner operates under: time budgets, resource limits, priority orderings, dependency chains, permission boundaries.
- **Objective Function** -- What is the planner optimizing for? Throughput? Quality? Cost? Speed? Define it explicitly. If there are multiple objectives, define their relative weights.
- **State Assessment** -- The planner must read current system state before making decisions. What is done? What is in progress? What is blocked? What has failed?
- **Action Space** -- Define the set of actions the planner can choose from. The planner does not invent arbitrary actions. It selects from a defined catalog of possible next steps.
- **Horizon** -- How far ahead does the planner plan? One step? Five steps? Define the planning horizon and the re-planning trigger (when does the plan get revised?).
- **Explainability** -- Every plan must be explainable. Why was this action chosen? What alternatives were considered? What constraints eliminated them?

**Governance Constraints:**
- Plans must be reviewable before execution. No opaque planning.
- The planner cannot override permission boundaries.
- Plan changes must be logged with rationale.

---

### Layer 4: Strategy

**Purpose:** Long-range decision logic that governs system direction, investment priorities, and acceptable trade-offs.

**Implementation Requirements:**
- **Goal Hierarchy** -- Define the system's goals at multiple levels: immediate (this sprint), medium-term (this quarter), long-term (this year). Goals must be non-contradictory or explicitly prioritized when they conflict.
- **Trade-Off Registry** -- Document known trade-offs. Speed vs. quality. Cost vs. completeness. Security vs. usability. For each, define the system's current stance and the conditions under which it would change.
- **Risk Tolerance** -- Define what risks the system is willing to take. High risk tolerance for experimental features? Low risk tolerance for data integrity? Document it.
- **Investment Allocation** -- When resources are limited (they always are), strategy defines allocation. What percentage goes to new features vs. maintenance vs. debt reduction vs. exploration?
- **Pivot Triggers** -- Define conditions under which the strategy itself should change. Market shift, technology change, performance degradation below threshold, security incident.

**Governance Constraints:**
- Strategy changes require human approval.
- Strategy must be documented in a living document, not embedded in code.
- Strategy decisions must reference evaluation data, not intuition alone.

---

### Layer 5: Retrieval and Knowledge

**Purpose:** Controlled evidence gathering from internal and external sources to support decision-making.

**Implementation Requirements:**
- **Source Registry** -- Define all knowledge sources: internal databases, documentation, external APIs, search engines, knowledge bases. Each source has a trust level.
- **Query Governance** -- Retrieval must be bounded. Maximum query count, maximum token consumption, maximum cost per retrieval session. Unbounded retrieval is a resource and security risk.
- **Relevance Filtering** -- Retrieved information must be filtered for relevance before consumption. Not everything found is useful.
- **Freshness Tracking** -- Track when information was retrieved and when its source was last updated. Stale knowledge must be flagged.
- **Citation** -- Every piece of retrieved knowledge used in a decision must cite its source with timestamp and retrieval context.

**Governance Constraints:**
- Retrieval cannot access restricted data without authorization.
- External retrieval must respect rate limits and terms of service.
- Retrieved information enters memory only after validation.

---

### Layer 6: Human Command Center

**Purpose:** Humans remain above automation at all times. This layer defines how humans interact with, override, and govern the automated system.

**Implementation Requirements:**
- **Override Mechanisms** -- Every automated decision must be overridable by an authorized human. No "autonomous-only" paths for critical operations.
- **Approval Gates** -- Define which operations require human approval before execution. Deployments, data deletions, strategy changes, security modifications.
- **Escalation Paths** -- When the system encounters uncertainty beyond its confidence threshold, it must escalate to a human. Define escalation triggers and routing.
- **Audit Dashboard** -- Humans must have visibility into what the system has done, is doing, and plans to do. Real-time, not after-the-fact.
- **Kill Switch** -- Every autonomous process must have a kill switch. Humans can halt any automated operation at any time.

**Governance Constraints:**
- Human override always wins. No automated system can override a human decision.
- Escalation must be timely. A human who sees an escalation three days later is not governing.
- The audit dashboard must be complete and current. Stale dashboards are worse than no dashboard.

---

### Layer 7: Business Integration

**Purpose:** Connect system operations to business outcomes and metrics.

**Implementation Requirements:**
- **Revenue Attribution** -- Link features and operations to revenue impact.
- **Cost Accounting** -- Track operational costs at the feature and transaction level.
- **Customer Impact Mapping** -- Connect system behavior to customer experience metrics.
- **ROI Calculation** -- For each major system investment, track actual return vs. projected return.

---

### Layer 8: Attribution and Provenance

**Purpose:** Track the origin, authorship, and transformation history of every artifact and decision.

**Implementation Requirements:**
- **Artifact Provenance** -- Every output (report, decision, recommendation, generated content) must trace back to its inputs, the process that created it, and the agent or human who initiated it.
- **Decision Provenance** -- Every decision must record what information was considered, what alternatives existed, and why this option was chosen.
- **Transformation Lineage** -- When data is transformed, track the chain: raw input, each transformation step, final output.
- **Authorship Tracking** -- Distinguish between human-authored, AI-generated, and hybrid content.

---

### Layer 9: Permissions and Control

**Purpose:** Fine-grained access control and governance for all system operations.

**Implementation Requirements:**
- **Role-Based Access** -- Define roles with specific permission sets. No implicit permissions.
- **Resource-Level Control** -- Permissions apply at the resource level, not just the API level.
- **Temporal Permissions** -- Support time-limited access grants.
- **Audit Log** -- Every permission check (granted or denied) is logged.
- **Least Privilege** -- Default to denying. Grant only what is required.

---

### Layer 10: Observability

**Purpose:** Complete visibility into system behavior, health, and performance at all layers.

**Implementation Requirements:**
- **Layer-Aware Monitoring** -- Monitor not just the base system but each advanced layer. Is memory growing? Are evaluations calibrated? Is planning producing actionable plans?
- **Cross-Layer Tracing** -- Trace a single operation through all layers it touches.
- **Anomaly Detection** -- Detect when system behavior deviates from historical norms.
- **Dashboard Hierarchy** -- Different stakeholders need different views. Operators need technical dashboards. Business needs outcome dashboards. Security needs risk dashboards.

---

### Layer 11: Simulation

**Purpose:** Test hypothetical scenarios without affecting production state.

**Implementation Requirements:**
- **Sandboxed Execution** -- Simulations run in isolated environments with no production side effects.
- **Scenario Definition** -- Define simulation inputs, constraints, and expected observation points.
- **Result Analysis** -- Simulation outputs are evaluated using the same evaluation framework as production outputs.
- **Boundary Enforcement** -- Simulations cannot escape their sandbox. No accidental writes to production.

---

### Layer 12: Recommendation

**Purpose:** Suggest actions, configurations, or decisions to humans or other system components.

**Implementation Requirements:**
- **Recommendation Basis** -- Every recommendation cites the evidence, evaluation, and reasoning that supports it.
- **Alternative Presentation** -- Recommendations include alternatives with trade-off analysis.
- **Confidence Indication** -- Recommendations carry a confidence level.
- **Feedback Integration** -- Track whether recommendations were accepted, rejected, or modified. Use this feedback to improve future recommendations.

---

### Layer 13: Policy and Legal Intelligence

**Purpose:** Ensure system behavior complies with applicable policies, regulations, and legal requirements.

**Implementation Requirements:**
- **Policy Registry** -- Maintain a registry of all applicable policies with their scope, enforcement mechanism, and compliance status.
- **Compliance Checking** -- Automated checks for policy compliance at relevant decision points.
- **Regulatory Tracking** -- Monitor changes in applicable regulations.
- **Audit Support** -- Generate compliance evidence and reports on demand.

---

### Layer 14: Digital Twin

**Purpose:** Maintain a live model of the system that can be queried for current state, predicted behavior, and impact analysis.

**Implementation Requirements:**
- **State Synchronization** -- The twin reflects actual system state with minimal lag.
- **What-If Queries** -- Support querying the twin for hypothetical scenarios without affecting the real system.
- **Drift Detection** -- Detect when the twin diverges from reality and trigger re-synchronization.

---

### Layer 15: Research

**Purpose:** Systematic exploration of new approaches, technologies, and capabilities.

**Implementation Requirements:**
- **Hypothesis-Driven** -- Research starts with a hypothesis and produces evidence for or against it.
- **Bounded** -- Research has time and resource budgets. Open-ended exploration must be explicitly authorized.
- **Documented** -- Research findings are recorded regardless of outcome. Negative results are results.
- **Transition Path** -- Successful research has a defined path to production integration.

---

### Layer 16: Quality Firewall

**Purpose:** Prevent low-quality outputs from reaching consumers, downstream systems, or production.

**Implementation Requirements:**
- **Gate Definition** -- Define quality gates at critical output points. What must pass before an output is released?
- **Rejection Handling** -- When a quality gate rejects an output, define what happens: retry, fallback, escalation, failure.
- **Quality Metrics** -- Track pass/fail rates at each gate. Monitor for degradation.

---

### Layer 17: Collaboration

**Purpose:** Enable multiple agents, humans, and systems to work together coherently.

**Implementation Requirements:**
- **Shared State** -- Define what state is shared between collaborators and how conflicts are resolved.
- **Communication Protocols** -- Define how collaborators communicate: events, messages, shared documents, APIs.
- **Role Assignment** -- Define who is responsible for what in collaborative workflows.
- **Conflict Resolution** -- When collaborators disagree, define the resolution mechanism.

---

### Layer 18: Model Management

**Purpose:** Govern AI/ML models used within the system.

**Implementation Requirements:**
- **Model Registry** -- Track all models: version, training data, performance metrics, deployment status.
- **Version Control** -- Models are versioned. Rollback is possible.
- **Performance Monitoring** -- Track model performance over time. Detect drift.
- **A/B Testing** -- Support comparing model versions in production.
- **Retirement** -- Define when and how models are retired.

---

### Layer 19: Truth Unification

**Purpose:** The meta-layer that ensures all other layers operate from the same truth model.

**Implementation Requirements:**
- **Cross-Layer Consistency** -- Verify that truth statuses, confidence scores, and state assessments are consistent across all layers.
- **Conflict Detection** -- When layers disagree about system state, detect and flag the conflict.
- **Reconciliation** -- Define the process for resolving cross-layer truth conflicts.
- **Singularity Enforcement** -- Continuously verify that the one-truth-model principle holds across all advanced layers.

---

## Implementation Order

The recommended implementation order balances dependencies and impact:

1. Memory (foundation for all learning)
2. Evaluation (foundation for all quality assessment)
3. Quality Firewall (prevent bad outputs early)
4. Observability (see what is happening)
5. Permissions and Control (govern access)
6. Human Command Center (keep humans in charge)
7. Planning (decide what to do next)
8. Attribution and Provenance (track everything)
9. Strategy (long-range direction)
10. Retrieval and Knowledge (controlled evidence)
11. Recommendation (suggest actions)
12. Business Integration (connect to value)
13. Collaboration (multi-agent work)
14. Simulation (test hypotheticals)
15. Model Management (govern AI/ML)
16. Policy and Legal Intelligence (compliance)
17. Digital Twin (live system model)
18. Research (systematic exploration)
19. Truth Unification (meta-consistency)

This order is a recommendation, not a mandate. Specific project needs may justify reordering. But if you reorder, document why (ADR) and ensure dependencies are still satisfied.
