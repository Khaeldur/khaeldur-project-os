# ProjectOS Evaluation Policy

**Document Purpose:** Define the evaluation model for ProjectOS, including evaluator inventory, score scales, threshold semantics, downstream actions triggered by evaluations, and calibration direction.

**Owner:** ProjectOS Core Maintainers
**Last Updated:** 2026-03-12
**Status:** Active (Definition phase -- no evaluation harness exists yet; see GAP-008)

---

## 1. Purpose

Evaluation determines whether something is good enough. In ProjectOS, evaluation is systematic: every evaluable output has a defined evaluator, a score scale, thresholds that determine what happens next, and a feedback loop for calibration.

Evaluation is not opinion. It is structured assessment against defined criteria. An evaluator that cannot explain its score is not a valid evaluator.

---

## 2. Evaluator Inventory

### 2.1 Evaluator Types

| Evaluator Type | What It Evaluates | Evaluation Basis | Output |
|----------------|------------------|-----------------|--------|
| **Schema Evaluator** | Data, configurations, artifact structure. | Schema validation rules. | Pass/fail + violation list. |
| **Quality Evaluator** | Generated artifacts (reports, code, plans). | Quality rubric (completeness, accuracy, clarity, actionability). | Numeric score (0.0-1.0) per dimension + aggregate. |
| **Compliance Evaluator** | System state, configurations, procedures. | Policy rules and requirements. | Compliance score + violation list + evidence references. |
| **Truth Evaluator** | Claims vs. reality. | Feature Truth Matrix and actual system state. | Truth score (percentage of claims verified as true). |
| **Performance Evaluator** | System behavior under load or over time. | SLO definitions, latency targets, throughput targets. | Pass/fail per SLO + measured values. |
| **Security Evaluator** | System configuration, code, access controls. | Security policies, vulnerability databases, threat models. | Risk score + finding list + severity ratings. |
| **Coverage Evaluator** | Test suites, documentation, monitoring. | Coverage criteria (line, branch, requirement). | Coverage percentage + gap list. |

### 2.2 Evaluator Required Properties

Every evaluator must define:

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string | Yes | Unique identifier. Format: `evaluator-{type}-{domain}`. |
| `name` | string | Yes | Human-readable name. |
| `version` | semver | Yes | Evaluator definition version. |
| `target_type` | string | Yes | What this evaluator assesses (artifact type, agent type, system component). |
| `criteria` | array[CriterionSpec] | Yes | The specific criteria used for evaluation. Each criterion has a name, description, weight, and scoring method. |
| `score_scale` | ScaleSpec | Yes | The scoring system used. See Section 3. |
| `thresholds` | ThresholdSet | Yes | Score thresholds and their meanings. See Section 4. |
| `independence` | IndependenceSpec | Yes | How evaluator independence is maintained. An evaluator must not evaluate its own outputs. |
| `calibration_method` | string | Yes | How this evaluator's accuracy is verified. See Section 6. |
| `owner` | string | Yes | Who is responsible for this evaluator. |

---

## 3. Score Scales

### 3.1 Standard Numeric Scale

The default score scale for quality, compliance, and coverage evaluations:

| Score Range | Label | Interpretation |
|-------------|-------|---------------|
| 0.90 - 1.00 | Excellent | Meets or exceeds all criteria. Ready for production use. |
| 0.75 - 0.89 | Good | Meets most criteria. Minor improvements possible. Acceptable for production with noted caveats. |
| 0.50 - 0.74 | Adequate | Meets minimum criteria. Significant improvements needed. Use with caution. |
| 0.25 - 0.49 | Poor | Below minimum criteria. Major improvements required. Not suitable for production. |
| 0.00 - 0.24 | Failing | Fails fundamental criteria. Must be reworked. |

### 3.2 Binary Scale

For evaluations with clear pass/fail criteria (schema validation, security checks):

| Score | Label | Interpretation |
|-------|-------|---------------|
| 1.0 | Pass | All criteria met. |
| 0.0 | Fail | One or more criteria not met. |

### 3.3 Multi-Dimensional Scoring

Quality evaluations typically use multi-dimensional scoring:

| Dimension | Weight | Description |
|-----------|--------|-------------|
| **Completeness** | 0.25 | Does the output cover all required elements? |
| **Accuracy** | 0.30 | Is the content factually correct and precise? |
| **Clarity** | 0.20 | Is the output understandable and well-structured? |
| **Actionability** | 0.25 | Can a reader act on this output without additional research? |

Aggregate score = weighted sum of dimensional scores.

---

## 4. Threshold Semantics

### 4.1 Threshold Definitions

Thresholds determine what happens when an evaluation score falls in a particular range. Thresholds are not suggestions -- they are decision boundaries.

| Threshold Level | Score Requirement | Downstream Action |
|----------------|------------------|-------------------|
| **Release Gate** | >= 0.90 (Excellent) | Artifact is approved for release or production use. |
| **Production Minimum** | >= 0.75 (Good) | Artifact is usable in production with documented caveats. |
| **Review Required** | >= 0.50 (Adequate) | Artifact requires human review before any use beyond testing. |
| **Rework Required** | >= 0.25 (Poor) | Artifact must be reworked. Not usable. Feedback provided to producer. |
| **Rejection** | < 0.25 (Failing) | Artifact is rejected. Root cause investigation required. |

### 4.2 Threshold Governance

1. **Thresholds are defined per evaluator and target type.** Different artifact types may have different thresholds.
2. **Thresholds can be tightened, not loosened, without governance review.** Raising the bar is always permitted. Lowering it requires justification and approval.
3. **Threshold overrides require explicit approval.** If an artifact below the Production Minimum is needed in production, this requires a documented exception with owner sign-off and a remediation timeline.
4. **Threshold trends are tracked.** If scores are consistently clustering just above a threshold, the evaluation criteria or producer process should be reviewed.

---

## 5. Downstream Actions

### 5.1 Action Matrix

| Evaluation Result | Automated Actions | Required Human Actions |
|-------------------|-------------------|----------------------|
| Score >= Release Gate | Promote artifact. Update status. Notify stakeholders. | None required. |
| Score >= Production Minimum but < Release Gate | Promote with caveats. Generate caveat report. | Review caveat report. Decide if caveats are acceptable. |
| Score >= Review Required but < Production Minimum | Block promotion. Generate review package. Notify reviewer. | Complete review. Decide: approve, reject, or request rework. |
| Score >= Rework Required but < Review Required | Block promotion. Generate feedback for producer. Notify producer. | Producer addresses feedback. Trigger re-evaluation. |
| Score < Rework Required | Block promotion. Generate rejection report. Escalate. | Investigate root cause. Determine if process or producer needs correction. |

### 5.2 Feedback Loops

Evaluations produce feedback that flows back to producers:

1. **Score visibility.** Producers can see their evaluation scores and trends.
2. **Criterion-level feedback.** Producers see which specific criteria scored low, not just the aggregate.
3. **Improvement guidance.** Where possible, evaluators provide specific, actionable recommendations.
4. **Historical comparison.** Producers can compare current scores to previous versions.

---

## 6. Calibration Direction

### 6.1 What Calibration Means

An evaluator is calibrated if its scores accurately reflect the true quality of what it evaluates. Calibration ensures that:
- A score of 0.90 actually means excellent, not just "better than the last run."
- Different evaluators with the same criteria produce consistent results.
- Scores are comparable across time, targets, and contexts.

### 6.2 Calibration Methods

| Method | Description | When Used |
|--------|-------------|-----------|
| **Known-good benchmarking** | Evaluate known-good and known-bad artifacts. Verify that scores align with expected results. | During evaluator development and quarterly thereafter. |
| **Inter-rater comparison** | Run multiple evaluators on the same artifact. Compare scores for consistency. | When multiple evaluators assess similar targets. |
| **Human validation sampling** | Randomly sample evaluator results and have human experts verify. Compare evaluator scores to human assessment. | Quarterly or when evaluation accuracy is questioned. |
| **Score distribution analysis** | Analyze the distribution of scores over time. Flag anomalies (all scores clustering at one value, sudden shifts). | Continuously. |
| **Adversarial testing** | Submit intentionally flawed artifacts and verify that the evaluator detects the flaws. | During evaluator development and after evaluator updates. |

### 6.3 Calibration Requirements

1. **Every evaluator must have a defined calibration method.**
2. **Calibration must be performed at least quarterly.**
3. **Calibration results are recorded and tracked over time.**
4. **Evaluators that fail calibration are suspended until recalibrated.**
5. **Calibration data (known-good samples, human validation results) is retained as evaluation evidence.**

---

## 7. How to Update This Document

1. **Adding an evaluator type:** Submit a PR with the evaluator definition following the template in Section 2.
2. **Modifying score scales:** Requires RFC process. Changes affect all evaluators.
3. **Changing thresholds:** Tightening requires standard PR review. Loosening requires governance review with justification.
4. **Updating calibration requirements:** Requires maintainer review.

---

## 8. Minimum Standards

- Every evaluable output in ProjectOS must have a defined evaluator.
- Evaluators must not evaluate their own outputs.
- Scores must be explainable: an evaluator must provide criterion-level scores, not just aggregates.
- Thresholds are enforced. Below-threshold artifacts do not proceed without documented exceptions.
- Calibration is mandatory. Uncalibrated evaluators are not trusted.
- Evaluation results are artifacts and follow artifact governance (lineage, retention, provenance).
- Evaluation trends are monitored for drift, inflation, or anomalies.
