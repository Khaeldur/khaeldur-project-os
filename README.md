# Khaeldur ProjectOS

**A singular AI operating system for truth, control, memory, evaluation, security, and workflow governance.**

---

## What Is ProjectOS?

ProjectOS is a universal operating model for software projects that operate in AI-driven, autonomous, or high-trust environments. It provides a singular, coherent framework for adding truth tracking, control governance, memory management, evaluation discipline, security architecture, and workflow orchestration to any software project — new or existing.

It is not a scaffold generator. It is not a prompt dump. It is not a framework that generates boilerplate and walks away.

ProjectOS is an **operating system layer** that sits on top of your project and gives it verifiable structure, observable behavior, and governable autonomy.

## Why Does It Exist?

Modern software — especially AI-powered software — suffers from a set of compounding problems:

1. **Truth decay.** Features are claimed as done when they are stubs, partial, or misleading. Nobody tracks real status with evidence.
2. **Control absence.** AI agents act without permission models, approval gates, or audit trails.
3. **Memory loss.** Projects forget what was tried, what failed, and what was decided. Context resets on every session.
4. **Evaluation gaps.** There is no systematic way to verify that what was built matches what was intended.
5. **Security theater.** Security is either absent or bolted on as documentation that nobody reads and nothing enforces.
6. **Workflow fragmentation.** Every project reinvents task orchestration, event routing, and operational governance from scratch.

ProjectOS addresses all of these with one coherent model that works across domains.

## What Problems Does It Solve?

- Tracks the real truth status of every feature, component, and integration
- Defines skills, agents, and workflows as first-class governed entities
- Enforces permission boundaries on autonomous agent actions
- Provides memory policies that persist context across sessions
- Structures evaluation so that claims require evidence
- Establishes security architecture, threat models, and misuse models from day one
- Aligns project governance with ISO-shaped audit-friendly structures
- Supports brownfield migration — you can adopt ProjectOS incrementally into existing repos

## The Singularity Principle

Everything in ProjectOS aligns under one singular operating model:

- **One universal core.** One coherent model across all supported domains.
- **One canonical grammar.** Entities, events, skills, agents, workflows, rules, and layers — the same primitives everywhere.
- **One truth model.** WORKING, PARTIAL, STUB, DEAD, MISLEADING, MISSING, NOT VERIFIED — the same vocabulary everywhere.
- **One layer model.** Truth, architecture, operations, intelligence, control, business, documentation, security — the same layers everywhere.
- **One manifest-driven system.** Every project resolves into a single `projectos.yaml` contract.
- **One extension logic.** Domain packs extend the core without forking it.
- **One control philosophy.** Permissions, approvals, observability, provenance, and memory follow one model.
- **No parallel universes.** Extend the singular core. Never create disconnected systems.

See [docs/SINGULARITY.md](docs/SINGULARITY.md) for the full definition.

## Who Is It For?

- Teams building AI-powered applications who need governance from day one
- Solo developers who want structured control without enterprise overhead
- Organizations migrating messy repos toward a universal operating model
- Builders of autonomous agents who need permission and safety boundaries
- Anyone shipping software where truth, trust, and traceability matter

## Supported Domains

ProjectOS supports any software domain through its universal core and optional domain packs:

| Domain | Pack |
|---|---|
| AI applications | `pack-ai-app` |
| Trading systems | `pack-trading` |
| OSINT platforms | `pack-osint` |
| Medical / vision systems | `pack-medical-vision` |
| Content / marketing systems | `pack-content-marketing` |
| Automation tools | `pack-automation` |
| Local-first assistants | `pack-local-assistant` |
| Research platforms | `pack-research` |
| Agentic SaaS products | `pack-agentic-saas` |

## Core Model

### Truth

Every feature, integration, and component has a tracked truth status with evidence requirements:

| Status | Meaning |
|---|---|
| `WORKING` | Verified functional with evidence |
| `PARTIAL` | Partially implemented, scope defined |
| `STUB` | Placeholder only, no real logic |
| `DEAD` | Abandoned or broken, not maintained |
| `MISLEADING` | Appears functional but is not |
| `MISSING` | Expected but does not exist |
| `NOT VERIFIED` | Exists but has not been verified |

### Skills

Discrete, reusable capabilities that agents or workflows can invoke. Each skill has a defined interface, permissions, and truth status.

### Agents

Autonomous or semi-autonomous actors that execute skills within permission boundaries. Agents have defined scopes, approval requirements, and observable behavior.

### Workflows

Structured sequences of skills and agent actions with defined triggers, gates, and completion criteria.

### Memory

Policies for what gets remembered across sessions, how context persists, and how memory decays or consolidates.

### Evaluation

Systematic verification that built artifacts match intended behavior. Claims require evidence. Status requires proof.

### Control

Permission models, approval gates, escalation paths, and governance rules that apply to all agents, workflows, and human operators.

### Observability

Structured logging, tracing, and monitoring that makes system behavior visible and auditable.

### Provenance

Tracking of who created what, when, why, and with what authority. Every artifact has an origin story.

### Security

Threat models, access control, trust zones, secret management, supply chain security, and incident response — structured from the start, not bolted on later.

## Repository Structure

```
/
├── README.md                    # This file
├── LICENSE                      # MIT License
├── projectos.yaml               # Project manifest
├── CONTRIBUTING.md              # Contribution guidelines
├── CODE_OF_CONDUCT.md           # Community standards
├── cli/                         # ProjectOS CLI
│   ├── __init__.py
│   ├── __main__.py              # python -m cli entry point
│   └── projectos_cli.py         # CLI implementation
├── docs/                        # Core documentation
│   ├── ARCHITECTURE.md          # System architecture
│   ├── SINGULARITY.md           # Singularity principle definition
│   ├── FEATURE_TRUTH_MATRIX.md  # Truth tracking matrix
│   ├── RULES.md                 # Universal rules
│   ├── SECURITY_ARCHITECTURE.md # Security architecture
│   ├── THREAT_MODEL.md          # Threat modeling
│   ├── ... (35+ governance docs)
│   └── CORRECTIVE_ACTIONS.md
├── prompts/                     # Universal prompt library
│   └── universal/               # Core system prompts
├── tools/                       # Audit and governance tools
│   ├── repo_audit.py            # Repository structure audit
│   ├── stub_scan.py             # Stub/placeholder scanner
│   ├── secret_scan.py           # Secret detection
│   └── ... (12 tools)
├── schemas/                     # JSON schemas for core entities
│   ├── projectos.schema.json    # Manifest schema
│   ├── skill.schema.json        # Skill definition schema
│   └── ...
├── packs/                       # Domain extension packs
│   ├── pack-ai-app/
│   ├── pack-trading/
│   └── ... (9 domain packs)
├── templates/                   # Reusable templates
├── examples/                    # Usage examples
└── .github/
    └── workflows/
        └── ci.yml               # CI pipeline
```

## CLI

ProjectOS includes a built-in CLI for project governance. No external dependencies required.

```bash
# From the project root:
python -m cli <command>

# Or run the CLI directly:
python cli/projectos_cli.py <command>
```

### Available Commands

| Command | Description |
|---|---|
| `init` | Initialize a new project with ProjectOS structure |
| `audit` | Run all audit tools and produce a combined report |
| `status` | Show project truth status from FEATURE_TRUTH_MATRIX.md |
| `check` | Run release readiness check |
| `verify` | Verify project structure matches manifest |
| `doctor` | Health check of the ProjectOS installation |

### Options

All commands support `--verbose` (`-v`) for detailed output and `--json` for machine-readable output.

```bash
python -m cli audit --verbose          # Detailed audit output
python -m cli status --json            # JSON truth status
python -m cli init ./new-project -n "My Project"  # Initialize a new project
python -m cli audit --tool repo_audit  # Run a specific audit tool
```

## Quick Start

**1. Clone the repository:**

```bash
git clone https://github.com/YOUR_ORG/khaeldur-project-os.git
cd khaeldur-project-os
```

**2. Run the health check:**

```bash
python -m cli doctor
```

**3. Run the full audit:**

```bash
python -m cli audit
```

**4. View truth status:**

```bash
python -m cli status
```

**5. Review the manifest:**

Open `projectos.yaml` and adapt it to your project's domain, stack, and maturity level.

**6. Review the truth matrix:**

Open `docs/FEATURE_TRUTH_MATRIX.md` and begin tracking the real status of your features.

**7. Adopt incrementally:**

You do not need to adopt everything at once. Start with truth tracking and the manifest. Add layers as your project matures.

## Current Maturity

This is the **v0.1 public foundation**. The current state:

| Area | Status |
|---|---|
| Core documentation | WORKING — real content, structured, usable |
| Manifest schema | WORKING — valid, usable, extensible |
| Starter tools | WORKING — lightweight, readable, functional |
| JSON schemas | WORKING — minimal but valid |
| Domain packs | STUB — README definitions only |
| CLI / bootstrap tooling | WORKING — init, audit, status, check, verify, doctor |
| Adapter system | MISSING — planned for brownfield migration |
| Web dashboard | MISSING — not planned for initial release |

## Roadmap Preview

See [docs/ROADMAP.md](docs/ROADMAP.md) for details.

**Near-term:**
- ~~CLI tool for project bootstrapping and auditing~~ (DONE -- `python -m cli`)
- Brownfield adapter for migrating existing repos
- Extended domain pack content
- Community-contributed rules and policies

**Medium-term:**
- Agent runtime with permission enforcement
- Workflow engine with gate and approval support
- Memory persistence layer
- Evaluation harness

**Long-term:**
- Multi-repo governance
- Continuous truth verification in CI/CD
- ISO-aligned audit evidence generation
- Federated ProjectOS instances

## This Is Not a Scaffold Generator

ProjectOS does not generate a folder structure and walk away. It defines a living operating model that governs how your project behaves, how truth is tracked, how agents are controlled, how security is maintained, and how quality is verified.

A scaffold gives you files. ProjectOS gives you a system.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

ProjectOS is designed to grow through community contributions — new domain packs, improved tools, better prompts, tighter schemas, and real-world governance patterns.

## License

This project is licensed under the [MIT License](LICENSE).

---

*Khaeldur ProjectOS — one system, one truth, one direction.*
