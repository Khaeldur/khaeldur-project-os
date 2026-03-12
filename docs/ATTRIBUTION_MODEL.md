# ProjectOS Attribution Model

**Document Purpose:** Define how outcomes are connected to causes with integrity in ProjectOS, including attribution chain structure, confidence levels, and governance of attribution claims.

**Owner:** ProjectOS Core Maintainers
**Last Updated:** 2026-03-12
**Status:** Active

---

## 1. Purpose

Attribution answers: What caused this outcome? Provenance tells you who created something and how. Attribution tells you what difference it made.

Attribution matters because:
- **Improvement requires attribution.** You cannot improve what you cannot attribute. If evaluation scores improve, you need to know which changes caused the improvement.
- **Accountability requires attribution.** When something goes wrong, attribution identifies the contributing factors.
- **Trust requires attribution.** When an agent claims its actions improved a metric, that claim must be verifiable.

Attribution in ProjectOS is not credit assignment for people. It is causal chain tracking for system behavior.

---

## 2. Attribution Chain Structure

### 2.1 What an Attribution Chain Is

An attribution chain connects an observed outcome to the actions, decisions, and conditions that produced it. Each link in the chain represents a causal relationship.

```
Outcome: Compliance score improved from 0.72 to 0.91
  |-- Attributed to: 14 policy violations remediated (direct cause)
        |-- Attributed to: Compliance agent ran remediation workflow (action)
              |-- Attributed to: Compliance agent detected violations via audit scan (trigger)
                    |-- Attributed to: Pack compliance-baseline v0.3 rules activated (enabling condition)
```

### 2.2 Attribution Record Structure

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `attribution_id` | string | Yes | Unique identifier for this attribution record. |
| `outcome` | OutcomeSpec | Yes | What was observed. Includes: metric, before value, after value, observation time. |
| `cause_chain` | array[CauseLink] | Yes | Ordered list of causal links from outcome to root cause. |
| `confidence` | float (0.0-1.0) | Yes | Overall confidence in this attribution. See Section 3. |
| `method` | enum | Yes | How the attribution was determined. See Section 4. |
| `created_by` | string | Yes | Who or what created this attribution record. |
| `created_at` | ISO 8601 | Yes | When the attribution was recorded. |
| `evidence` | array[EvidenceRef] | Yes | Evidence supporting the attribution claim. |
| `alternative_explanations` | array[AlternativeSpec] | No | Other plausible explanations that were considered and their assessed likelihood. |

### 2.3 Cause Link Structure

Each link in the attribution chain:

| Field | Type | Description |
|-------|------|-------------|
| `cause_id` | string | Identifier of the cause (action ID, decision ID, event ID, configuration change ID). |
| `cause_type` | enum | `action`, `decision`, `condition`, `event`, `configuration_change`, `external_factor`. |
| `relationship` | enum | `direct_cause`, `contributing_factor`, `enabling_condition`, `trigger`, `correlation`. |
| `confidence` | float (0.0-1.0) | Confidence that this specific link is causal. |
| `evidence` | array[EvidenceRef] | Evidence for this specific causal link. |
| `temporal_order` | ISO 8601 | When this cause occurred relative to the outcome. Must precede the outcome. |

---

## 3. Confidence Levels

### 3.1 Confidence Scale

| Level | Range | Label | Meaning |
|-------|-------|-------|---------|
| 5 | 0.90-1.00 | Verified | Causal relationship confirmed through controlled testing or direct observation. Outcome does not occur without this cause. |
| 4 | 0.75-0.89 | Strong | Strong evidence of causal relationship. Consistent pattern across multiple observations. Alternative explanations are unlikely. |
| 3 | 0.50-0.74 | Moderate | Reasonable evidence of causal relationship. Some alternative explanations exist. Further verification recommended. |
| 2 | 0.25-0.49 | Weak | Limited evidence. Correlation observed but causal mechanism not confirmed. Multiple alternative explanations plausible. |
| 1 | 0.00-0.24 | Speculative | Minimal evidence. Hypothesis only. Should not be used for decision-making without further investigation. |

### 3.2 Confidence Rules

1. **Confidence must be justified.** A confidence level without evidence is not credible.
2. **Correlation is not causation.** A confidence level of Moderate or below must explicitly acknowledge that the relationship may be correlational.
3. **Confidence degrades over time.** As conditions change, attribution confidence should be re-assessed. What was true six months ago may not be true today.
4. **Aggregate confidence is bounded.** The overall attribution confidence cannot exceed the weakest critical link in the chain.
5. **Over-confidence is a policy violation.** Claiming Verified confidence without controlled testing or direct observation is dishonest.

---

## 4. Attribution Methods

| Method | Description | Typical Confidence |
|--------|-------------|-------------------|
| **Controlled experiment** | Change one variable, observe outcome. Compare to control. | Verified (if well-designed). |
| **Before-after comparison** | Observe metric before and after an action. Control for confounding variables. | Strong to Moderate. |
| **Temporal correlation** | Outcome followed action in time. No confounding variables identified. | Moderate. |
| **Pattern matching** | Outcome matches a known causal pattern from historical data. | Moderate to Weak. |
| **Expert judgment** | A human expert or evaluator agent assesses the causal relationship. | Moderate to Weak (depends on expert calibration). |
| **Inference** | Causal relationship inferred from indirect evidence. | Weak to Speculative. |

---

## 5. Attribution Use Cases in ProjectOS

### 5.1 Agent Performance Attribution

When an agent's evaluation scores change:
- What actions did the agent take between evaluations?
- Which actions are plausibly causal?
- Were there environmental changes that could explain the shift?
- What is the confidence that the agent's actions caused the change?

### 5.2 Workflow Outcome Attribution

When a workflow produces an unexpected result:
- Which step produced the deviation?
- Was the deviation caused by the step implementation, the input data, or an environmental factor?
- Is the deviation reproducible?

### 5.3 System Health Attribution

When a system health metric changes:
- What operational changes preceded the metric change?
- Which change is most likely causal?
- Was the metric change observed in isolation or as part of a broader pattern?

### 5.4 Cost Attribution

When resource costs change:
- Which agents, workflows, or integrations are consuming more resources?
- Is the consumption change caused by increased volume, decreased efficiency, or environmental factors?
- See `COST_GOVERNANCE.md` for detailed cost attribution.

---

## 6. Attribution Governance

### 6.1 Who Can Create Attribution Records

| Creator | Scope | Requirements |
|---------|-------|-------------|
| Evaluator agents | Evaluation score changes for their targets. | Must use a defined attribution method. Must include evidence. |
| Compliance agents | Compliance score changes. | Must reference specific policy violations and remediation actions. |
| Reliability agents | Health metric changes. | Must reference specific events, changes, or conditions. |
| Operator (human) | Any outcome within their operational scope. | Must provide rationale and evidence. |
| System (automated) | System-generated metrics and their direct causes. | Must use automated attribution methods (before-after, temporal correlation). |

### 6.2 Attribution Review

- Attribution records with Verified or Strong confidence may be used for decision-making without additional review.
- Attribution records with Moderate confidence should be reviewed before informing significant decisions.
- Attribution records with Weak or Speculative confidence must not be used for decision-making without further investigation.
- Disputed attributions are flagged and require resolution by a qualified evaluator or human reviewer.

---

## 7. How to Update This Document

1. **Adding an attribution method:** Submit a PR with the method definition, typical confidence range, and example usage.
2. **Modifying confidence levels:** Requires maintainer review. Changes affect how attributions are interpreted.
3. **Adding attribution use cases:** Submit a PR with the use case following the format in Section 5.
4. **Changing governance rules:** Requires governance-level review.

---

## 8. Minimum Standards

- Every significant outcome change in ProjectOS should have an attribution record (or an explicit acknowledgment that attribution has not been determined).
- Attribution records must include confidence levels with justification.
- Confidence levels must be honest. Over-claiming is a policy violation.
- Attribution chains must be evidence-backed.
- Alternative explanations must be considered and documented for Moderate-and-below confidence.
- Attribution records are artifacts and follow artifact governance (provenance, retention, lineage).
- Attribution methods must be declared. Unexplained attributions are not trustworthy.
- Speculative attributions must be clearly labeled and must not drive automated actions.
