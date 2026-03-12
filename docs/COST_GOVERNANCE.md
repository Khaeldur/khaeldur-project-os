# ProjectOS Cost Governance

**Document Purpose:** Define cost governance for ProjectOS: resource tracking, budget awareness, cost-per-operation tracking, and scaling cost controls.

**Owner:** ProjectOS Core Maintainers
**Last Updated:** 2026-03-12
**Status:** Active (Definition phase -- no cost tracking exists yet; see GAP-013)

---

## 1. Purpose

Every operation has a cost. Agent executions consume compute. Model invocations consume API credits. Storage grows. Integrations call external APIs with usage-based pricing. Without cost governance, systems silently accumulate expenses that become unsustainable.

This document ensures that ProjectOS tracks, attributes, and controls costs at every level. Cost awareness is not an afterthought -- it is an operational requirement.

---

## 2. Cost Categories

### 2.1 Cost Taxonomy

| Category | Description | Examples | Tracking Granularity |
|----------|-------------|---------|---------------------|
| **Compute** | CPU and memory consumed by agent execution, workflow processing, and skill invocation. | Agent runtime, workflow engine overhead, data transformation processing. | Per agent execution, per workflow run, per skill invocation. |
| **Model Invocation** | Costs associated with calling AI/ML models (API fees, token usage). | LLM calls for generation, classification, evaluation. | Per model call (tokens in, tokens out, model ID). |
| **Storage** | Costs for persisting data across all storage tiers. | Artifact storage, memory store, event store, log retention. | Per storage tier, per retention class. |
| **Integration** | Costs for calling external APIs and services. | Cloud provider API calls, monitoring service fees, identity provider lookups. | Per integration, per call. |
| **Network** | Data transfer costs. | Cross-region transfers, egress fees, webhook deliveries. | Per integration, per data volume. |
| **Infrastructure** | Fixed and variable infrastructure costs. | Hosting, databases, message queues, container orchestration. | Per deployment, per service. |

### 2.2 Cost Attributes

Every cost event must record:

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `cost_event_id` | string | Yes | Unique identifier for this cost event. |
| `category` | enum | Yes | One of the categories in Section 2.1. |
| `amount` | float | Yes | Cost amount in the configured currency unit. |
| `currency` | string | Yes | Currency code (e.g., `USD`, `credits`, `tokens`). |
| `source` | string | Yes | What incurred this cost (agent ID, workflow ID, skill ID, integration ID). |
| `operation` | string | Yes | The specific operation (e.g., `model.generate`, `storage.write`, `api.call`). |
| `timestamp` | ISO 8601 | Yes | When the cost was incurred. |
| `context` | object | No | Additional context (workflow execution ID, session ID, environment). |

---

## 3. Cost-Per-Operation Tracking

### 3.1 Operation Cost Matrix (Starter)

| Operation | Cost Components | Measurement | Typical Range |
|-----------|----------------|-------------|---------------|
| Agent execution (full cycle) | Compute + model invocations + storage writes. | Per execution. | Variable. Must be baselined. |
| Skill invocation (no model) | Compute only. | Per invocation. | Low. |
| Skill invocation (with model) | Compute + model invocation. | Per invocation. | Medium to high (model-dependent). |
| Workflow run | Sum of all step costs. | Per run. | Sum of constituent operations. |
| Memory write | Storage + compute for validation. | Per write. | Low. |
| Memory retrieval | Compute for query. | Per retrieval. | Low. |
| Evaluation | Compute + model invocation (if model-based). | Per evaluation. | Medium. |
| Integration call | Network + external API fee. | Per call. | Variable (depends on external pricing). |
| Artifact storage | Storage per GB per month. | Per artifact per month. | Low to medium (retention-dependent). |

### 3.2 Cost Tracking Requirements

1. **All model invocations must be cost-tracked.** Model calls are typically the highest variable cost. Token counts (input and output) must be recorded.
2. **All external API calls must be cost-tracked.** External APIs have usage-based pricing that can spike unexpectedly.
3. **Storage costs must be tracked by tier and retention class.** Long-term and permanent retention accumulates cost that must be visible.
4. **Aggregate costs must be attributable.** Total costs must decompose into per-agent, per-workflow, and per-integration costs.

---

## 4. Budget Awareness

### 4.1 Budget Structure

| Budget Level | Scope | Set By | Enforcement |
|-------------|-------|--------|-------------|
| **System budget** | Total cost across all operations for a time period. | Governance / administrator. | Hard limit: system operations throttled or suspended at limit. |
| **Agent budget** | Per-agent cost limit for a time period. | Agent definition / administrator. | Soft limit: alert at 80%. Hard limit: agent suspended. |
| **Workflow budget** | Per-workflow cost limit for a single run. | Workflow definition. | Hard limit: workflow aborted if exceeded. |
| **Integration budget** | Per-integration cost limit for a time period. | Integration definition / administrator. | Soft limit: alert at 80%. Hard limit: circuit breaker. |
| **Model budget** | Total model invocation cost for a time period. | Administrator. | Soft limit: alert at 80%. Hard limit: model calls blocked. |

### 4.2 Budget Rules

1. **Budgets are defined before deployment.** No agent, workflow, or integration operates without a cost budget.
2. **Budget alerts are mandatory.** Alerts fire at 50%, 80%, and 100% of budget.
3. **Budget overruns are logged and reviewed.** Every budget overrun produces an incident record.
4. **Budget carryover is not permitted.** Unused budget does not roll over. Budgets reset per period.
5. **Emergency budget increases require approval.** Per `CONTROL_POLICY.md` approval levels.

---

## 5. Scaling Cost Controls

### 5.1 Cost Scaling Risks

As ProjectOS scales, costs scale in potentially non-linear ways:

| Scaling Factor | Cost Risk | Mitigation |
|---------------|-----------|------------|
| More agents | Linear increase in compute and model costs. | Per-agent budgets. Agent deduplication. |
| More frequent workflows | Linear increase in operation costs. | Workflow scheduling optimization. Cost-aware triggering. |
| Larger memory store | Storage costs grow with retention. | Decay policy enforcement. Retention class review. |
| More integrations | More external API calls. | Rate limiting. Caching where idempotent. |
| Higher model usage | Non-linear cost growth (larger prompts, more calls). | Token budgets. Prompt optimization. Model selection by cost-quality tradeoff. |
| Multi-repo governance | Multiplied costs across repositories. | Shared resource pooling. Cross-repo deduplication. |

### 5.2 Cost Optimization Strategies

| Strategy | Description | When to Apply |
|----------|-------------|---------------|
| **Caching** | Cache skill results for idempotent operations. Avoid redundant model calls. | When skills are called repeatedly with identical inputs. |
| **Batching** | Batch multiple small operations into fewer larger ones. | When external APIs charge per call regardless of payload size. |
| **Model tiering** | Use smaller, cheaper models for routine tasks. Reserve expensive models for complex tasks. | When task complexity varies and cheaper models are sufficient for simpler tasks. |
| **Retention pruning** | Enforce decay policies aggressively. Do not retain data longer than necessary. | When storage costs are growing beyond budget. |
| **Schedule optimization** | Run non-urgent workflows during off-peak hours if infrastructure pricing varies. | When infrastructure costs are time-sensitive. |
| **Deduplication** | Detect and prevent duplicate work (same inputs, same skills, same outputs). | When agents or workflows may independently trigger the same operations. |

---

## 6. Cost Reporting

### 6.1 Required Reports

| Report | Frequency | Content | Audience |
|--------|-----------|---------|----------|
| **Daily cost summary** | Daily | Total cost by category, top 5 cost sources, budget utilization. | Operators. |
| **Weekly cost trend** | Weekly | Cost trends over time, week-over-week comparison, anomaly flags. | Maintainers. |
| **Monthly cost analysis** | Monthly | Full cost breakdown, attribution by agent/workflow/integration, budget compliance, optimization recommendations. | Governance. |
| **Cost anomaly alert** | Real-time | Triggered when cost rate exceeds 2x baseline for any category. | Operators (immediate). |

### 6.2 Cost Metrics

| Metric | Type | Description |
|--------|------|-------------|
| `projectos_cost_total` | Counter | Total accumulated cost by category. |
| `projectos_cost_rate` | Gauge | Current cost rate (cost per minute/hour) by category. |
| `projectos_budget_utilization` | Gauge | Percentage of budget used, by budget level. |
| `projectos_model_tokens_total` | Counter | Total model tokens consumed (input + output). |
| `projectos_cost_per_operation` | Histogram | Cost distribution per operation type. |

---

## 7. How to Update This Document

1. **Adding a cost category:** Submit a PR with the category definition, examples, and tracking granularity.
2. **Modifying budget rules:** Requires governance review. Budget changes affect operational limits.
3. **Adding optimization strategies:** Submit a PR with the strategy, description, and when to apply.
4. **Updating cost reporting:** Requires maintainer review.

---

## 8. Minimum Standards

- Every operation that incurs variable cost must be tracked.
- All model invocations must record token counts and costs.
- Budgets must be defined for all agents, workflows, and integrations before deployment.
- Budget alerts must fire at 50%, 80%, and 100%.
- Budget overruns must be logged and reviewed.
- Cost reports must be generated at the defined frequencies.
- Cost anomalies must trigger real-time alerts.
- Cost data must be retained for at least 1 year for trend analysis and audit.
- Cost optimization must be reviewed quarterly.
