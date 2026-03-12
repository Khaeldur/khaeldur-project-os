# Pack: OSINT Platforms

## Purpose

The OSINT (Open Source Intelligence) pack extends ProjectOS for systems that collect, analyze, correlate, and present intelligence derived from publicly available sources. It addresses the unique challenges of working with unverified information at scale, where the difference between a reliable finding and a dangerous assumption can have serious real-world consequences.

## What This Pack Adds

- **Source reliability framework** — A structured system for rating, tracking, and displaying the reliability of information sources, using established intelligence grading methodologies adapted for automated pipelines.
- **Evidence separation rules** — Mandatory separation between raw collected data, analyst-corroborated findings, and system-generated inferences, preventing downstream consumers from treating speculation as fact.
- **Misinformation handling protocols** — Guidelines for detecting, flagging, quarantining, and annotating potentially false or misleading information encountered during collection.
- **Confidence thresholds** — Configurable minimum confidence levels for automated findings, with clear rules for what actions can be taken at each confidence tier.
- **Escalation correctness** — Rules ensuring that intelligence escalations (alerts, reports, notifications) carry accurate confidence metadata and do not overstate certainty.

## Risk Emphasis

| Risk Area | Concern |
|---|---|
| Source reliability | Treating all sources as equally trustworthy, leading to decisions based on unreliable or fabricated information. |
| Evidence contamination | Mixing raw data with inferences or analyst assessments so that downstream consumers cannot distinguish fact from interpretation. |
| Misinformation propagation | Collecting and redistributing false information without adequate detection, flagging, or quarantine procedures. |
| False confidence | Presenting low-confidence findings with high-confidence framing, causing inappropriate action or escalation. |
| Escalation integrity | Alerts and reports that overstate certainty, omit caveats, or lose provenance metadata during formatting. |
| Collection ethics | Gathering or correlating data in ways that violate privacy norms, legal boundaries, or ethical standards. |

## Layers and Docs Most Affected

- **Truth layer** — Source reliability scores, evidence provenance chains, confidence calibration records.
- **Intelligence layer** — Collection agents, correlation skills, entity resolution workflows.
- **Control layer** — Confidence thresholds for automated actions, escalation gates, quarantine triggers.
- **Security layer** — Collection boundary enforcement, data handling classifications, access controls for sensitive findings.
- **Documentation layer** — Intelligence product templates, source grading methodology, escalation procedures.

## Extending the Core

This pack does not fork or replace any core ProjectOS structure. It extends the singular core by:

1. Adding OSINT-specific truth record templates for source reliability, evidence chains, and confidence calibration.
2. Introducing evidence-tier separation as a structural requirement in the truth and architecture layers.
3. Providing confidence-threshold rules that extend the core control layer's gating mechanisms.
4. Defining domain-specific failure modes for intelligence systems (source compromise, correlation errors, escalation overstatement) that integrate with the standard failure mode vocabulary.
5. Contributing collection-ethics guidelines that extend the core security layer.

All extensions are additive. Removing this pack returns the project to the base ProjectOS operating model with no structural damage.
