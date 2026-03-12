# Pack: AI Application

## Purpose

The AI Application pack extends ProjectOS for systems that integrate large language models, generative AI, or other foundation models as core components. It addresses the unique trust, safety, and governance challenges that emerge when AI models are part of the application's decision-making or content-generation pipeline.

## What This Pack Adds

- **Prompt injection resilience rules** — Structured guidelines and checks for defending against direct and indirect prompt injection across all model interaction surfaces.
- **Model routing governance** — Controls for how requests are dispatched to models, including model selection criteria, fallback chains, and version pinning requirements.
- **Output evaluation framework** — Standards for evaluating model outputs before they reach users or downstream systems, including confidence thresholds, format validation, and toxicity filtering.
- **Provenance tracking** — Requirements for tracking the origin of generated content, including which model, which version, which prompt template, and which input data produced a given output.
- **Memory policy** — Rules governing what context an AI system retains, for how long, and under what conditions it must forget or refresh its state.
- **Tool-use control** — Guardrails for AI agents that invoke external tools, APIs, or skills, including permission boundaries, confirmation gates, and blast-radius limits.

## Risk Emphasis

| Risk Area | Concern |
|---|---|
| Prompt injection | Malicious inputs that hijack model behavior through crafted prompts embedded in user data, documents, or external sources. |
| Model drift | Silent degradation of model quality over time due to distribution shifts, provider changes, or fine-tuning regressions. |
| Output trust | Generated content that is plausible but factually incorrect, biased, or harmful, presented with false confidence. |
| Provenance gaps | Inability to trace which model, prompt, or input produced a specific output, blocking audit and debugging. |
| Memory leakage | Sensitive information persisting in model context, vector stores, or caches beyond its intended lifecycle. |
| Tool misuse | AI agents executing destructive or unauthorized actions through tool invocation without adequate gating. |

## Layers and Docs Most Affected

- **Truth layer** — Output evaluation results, model accuracy tracking, hallucination rates.
- **Intelligence layer** — Agent definitions, skill compositions, model routing logic.
- **Security layer** — Prompt injection defenses, tool-use permissions, data isolation.
- **Control layer** — Approval gates for tool use, human-in-the-loop checkpoints, kill switches for autonomous behavior.
- **Operations layer** — Model versioning, deployment rollback, observability for inference pipelines.

## Extending the Core

This pack does not fork or replace any core ProjectOS structure. It extends the singular core by:

1. Adding AI-specific truth record templates for tracking model behavior and output quality.
2. Introducing additional skill and agent schema fields relevant to model-backed capabilities (e.g., `model_id`, `prompt_template_ref`, `output_evaluator`).
3. Providing supplementary rules that layer on top of the core truth, architecture, and security rules.
4. Defining domain-specific failure modes for AI systems that integrate with the standard failure mode vocabulary.
5. Contributing observability hooks tailored to inference latency, token usage, and evaluation metrics.

All extensions are additive. Removing this pack returns the project to the base ProjectOS operating model with no structural damage.
