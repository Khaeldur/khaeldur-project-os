# Examples

## Purpose

This directory will contain usage examples for different domains as the ProjectOS project matures. Each example will demonstrate how to configure and operate ProjectOS for a specific type of project, using the appropriate domain pack and core layer configuration.

## Status

This directory is currently a placeholder. Examples will be added as the core schemas, rules, and pack definitions stabilize.

## Planned Examples

The following examples are planned, each corresponding to a supported domain pack:

- **AI Application** (`example-ai-app/`) — A sample AI-powered application demonstrating prompt injection defenses, model routing governance, output evaluation, and tool-use control configuration.

- **Trading System** (`example-trading/`) — A sample trading system demonstrating backtest truth enforcement, stale data detection, risk caps, kill switches, and live/sim environment separation.

- **OSINT Platform** (`example-osint/`) — A sample intelligence platform demonstrating source reliability tracking, evidence separation, confidence thresholds, and escalation correctness.

- **Medical/Vision System** (`example-medical-vision/`) — A sample medical imaging system demonstrating dataset provenance, annotation quality tracking, human review gates, and non-autonomy safeguards.

- **Content/Marketing Platform** (`example-content-marketing/`) — A sample content management system demonstrating rights verification, regulated claims screening, auto-publish prevention, and brand safety controls.

- **Automation Tooling** (`example-automation/`) — A sample automation pipeline demonstrating retry standards, task graph clarity, integration reliability patterns, and runbook requirements.

- **Local-First Assistant** (`example-local-assistant/`) — A sample local assistant demonstrating the permission model, per-surface gating, sensitive context protection, and operator sovereignty enforcement.

- **Research Platform** (`example-research/`) — A sample research tool demonstrating evidence graph integrity, citation quality standards, hypothesis/result separation, and synthesis traceability.

- **Agentic SaaS** (`example-agentic-saas/`) — A sample multi-tenant SaaS platform demonstrating tenant isolation, RBAC integration, quota controls, action auditability, and billing integrity.

## Contributing Examples

When adding a new example, ensure it includes:

1. A `projectos.yaml` manifest configured for the relevant domain and packs.
2. At least one sample truth record demonstrating the truth layer in use.
3. At least one sample skill or agent definition using the appropriate schema.
4. A brief README explaining the example's scope and how to explore it.
