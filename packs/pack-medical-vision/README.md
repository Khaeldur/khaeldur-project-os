# Pack: Medical and Vision Systems

## Purpose

The Medical/Vision pack extends ProjectOS for systems that process medical imagery, clinical data, or computer vision outputs where the results directly inform healthcare decisions. It enforces the heightened rigor required when system outputs can affect patient safety, clinical workflows, or diagnostic accuracy.

## What This Pack Adds

- **Dataset provenance tracking** — Mandatory provenance records for all training, validation, and test datasets, including collection methodology, demographic representation, consent status, and version history.
- **Annotation quality standards** — Requirements for tracking annotator qualifications, inter-annotator agreement metrics, review processes, and annotation versioning.
- **Evaluator truth enforcement** — Rules ensuring that model evaluation metrics are honestly reported, including subgroup performance breakdowns, failure case analysis, and comparison against clinically meaningful baselines.
- **Human review requirements** — Mandatory human-in-the-loop checkpoints for specified decision categories, with clear rules for when automated outputs can and cannot proceed without clinical review.
- **Out-of-distribution detection** — Requirements for detecting and flagging inputs that fall outside the model's training distribution, preventing confident predictions on unfamiliar data.
- **Non-autonomy safeguards** — Hard constraints preventing the system from making autonomous clinical decisions, ensuring all outputs are framed as decision support rather than directives.

## Risk Emphasis

| Risk Area | Concern |
|---|---|
| Dataset bias | Models trained on unrepresentative data that perform poorly on underrepresented populations or edge-case presentations. |
| Annotation errors | Incorrect or inconsistent ground-truth labels propagating through training and evaluation, creating silently unreliable models. |
| Evaluation theater | Metrics that look good on aggregate but hide dangerous failures in specific subgroups, rare conditions, or edge cases. |
| Autonomous overreach | System outputs being treated as clinical decisions rather than decision support, bypassing required human judgment. |
| Distribution shift | Real-world inputs differing from training data in ways the model cannot detect, producing confident but wrong predictions. |
| Regulatory compliance | Failure to maintain the documentation, traceability, and validation records required by medical device regulations. |

## Layers and Docs Most Affected

- **Truth layer** — Dataset provenance records, annotation quality metrics, evaluation truth, subgroup performance breakdowns.
- **Control layer** — Human review gates, non-autonomy constraints, out-of-distribution flagging thresholds.
- **Security layer** — Patient data handling, consent tracking, access controls for clinical data.
- **Documentation layer** — Regulatory submission artifacts, clinical validation reports, intended use statements.
- **Architecture layer** — Data pipeline isolation, model versioning, inference pipeline design for clinical deployment.

## Extending the Core

This pack does not fork or replace any core ProjectOS structure. It extends the singular core by:

1. Adding medical-specific truth record templates for dataset provenance, annotation quality, evaluator integrity, and clinical validation status.
2. Introducing non-autonomy constraints as a first-class concept in the control layer, with mandatory human review gates.
3. Providing out-of-distribution detection requirements that extend the core architecture layer's input validation patterns.
4. Defining domain-specific failure modes for medical/vision systems (misdiagnosis, demographic bias, distribution shift) that integrate with the standard failure mode vocabulary.
5. Contributing regulatory documentation templates that extend the documentation layer for compliance needs.

All extensions are additive. Removing this pack returns the project to the base ProjectOS operating model with no structural damage.
