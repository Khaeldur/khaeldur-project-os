# Pack: Research Platforms

## Purpose

The Research pack extends ProjectOS for systems that support academic research, literature review, evidence synthesis, hypothesis testing, or knowledge graph construction. It addresses the intellectual integrity challenges inherent in platforms where the quality of reasoning depends on the quality, traceability, and honest representation of evidence.

## What This Pack Adds

- **Evidence graph integrity rules** — Requirements for maintaining a verifiable graph of evidence relationships, ensuring that claims can be traced back through their supporting evidence to primary sources without broken links or circular references.
- **Citation quality standards** — Mandatory standards for citation accuracy, completeness, and accessibility, including checks for retracted papers, preprint status, predatory journals, and citation context fidelity.
- **Hypothesis/result separation** — Structural requirements ensuring that hypotheses, experimental designs, raw results, and interpretations are maintained as distinct entities that cannot be conflated or retroactively revised without audit trails.
- **Synthesis traceability** — Rules requiring that synthesized conclusions (literature reviews, meta-analyses, systematic summaries) carry full provenance chains showing exactly which sources contributed to each claim and how conflicting evidence was handled.

## Risk Emphasis

| Risk Area | Concern |
|---|---|
| Evidence graph corruption | Broken provenance chains, circular references, or missing source links that make it impossible to verify the foundation of a claim. |
| Citation degradation | References to retracted papers, predatory journals, misrepresented findings, or inaccessible sources undermining the reliability of research outputs. |
| Hypothesis contamination | Results influencing the framing of hypotheses retroactively, or interpretations being presented as raw findings, violating scientific integrity. |
| Synthesis opacity | Summarized conclusions that cannot be decomposed into their constituent evidence, hiding how conflicting sources were weighted or resolved. |
| Reproducibility failure | Insufficient documentation of methods, parameters, data versions, or computational environments to reproduce reported results. |
| Confirmation bias amplification | Systems that preferentially surface supporting evidence while de-emphasizing contradictory findings, reinforcing rather than testing hypotheses. |

## Layers and Docs Most Affected

- **Truth layer** — Evidence provenance records, citation quality assessments, hypothesis-result separation audits, synthesis traceability chains.
- **Intelligence layer** — Literature search agents, evidence extraction skills, synthesis workflows, citation verification skills.
- **Architecture layer** — Evidence graph data model, citation storage design, versioning for research artifacts.
- **Documentation layer** — Methodology documentation standards, reproducibility checklists, evidence quality rubrics.
- **Control layer** — Gates preventing publication of insufficiently sourced claims, citation quality thresholds.

## Extending the Core

This pack does not fork or replace any core ProjectOS structure. It extends the singular core by:

1. Adding research-specific truth record templates for evidence provenance, citation quality, hypothesis integrity, and synthesis traceability.
2. Introducing evidence graph integrity as a structural validation requirement in the truth and architecture layers.
3. Providing hypothesis/result separation rules that extend the core truth layer's honesty requirements into the research domain.
4. Defining domain-specific failure modes for research platforms (evidence corruption, citation rot, synthesis opacity) that integrate with the standard failure mode vocabulary.
5. Contributing reproducibility documentation standards that extend the documentation layer.

All extensions are additive. Removing this pack returns the project to the base ProjectOS operating model with no structural damage.
