# ProjectOS Open-Source Product Blueprint Prompt

## Purpose

You are designing the open-source product shape for ProjectOS. This is not a code dump. This is not a framework announcement. This is the design of a product that developers, teams, and organizations will adopt to govern their projects as controlled operating systems.

The product must serve two fundamentally different adoption paths:

1. **Greenfield** -- Starting a new project from scratch under ProjectOS governance.
2. **Brownfield** -- Adopting ProjectOS governance for an existing project with history, debt, and established patterns.

Both paths must lead to the same destination: a project that satisfies the Singularity Laws, has truthful status tracking, clean canonical decomposition, and the ability to evolve through controlled layers.

---

## Part 1: Core Framework

### 1.1 What the Core Provides

The core framework is the minimal, non-optional foundation. It includes:

- **Manifest Schema** -- The canonical format for describing a project's shape. Entities, events, skills, agents, workflows, cron, CI, tools, rules, layers, truth statuses. Machine-readable, human-editable, version-controlled.
- **Truth Engine** -- The system for tracking, validating, and enforcing truth statuses. Reads from the manifest. Produces truth reports. Integrates with CI.
- **Canonical Decomposition Model** -- The standard layer and category definitions. What the canonical categories are. How components map to them.
- **Singularity Checker** -- Automated detection of singularity violations. Scans the project for competing truth models, layer models, control philosophies, manifest formats, and extension patterns.
- **Base CLI** -- Command-line interface for interacting with all of the above.

### 1.2 What the Core Does NOT Provide

The core is deliberately minimal. It does not include:

- Domain-specific logic (that belongs in domain packs).
- Advanced layers (that belongs in layer packs).
- Opinionated tooling choices (that belongs in tool packs).
- Deployment configurations (that belongs in ops packs).

The core is the operating system kernel. Everything else is a loadable module.

---

## Part 2: Bootstrap Installer

### 2.1 Greenfield Bootstrap

For new projects, the bootstrap installer:

1. **Scaffolds the directory structure** aligned with canonical decomposition.
2. **Creates the initial manifest** with project metadata and empty category declarations.
3. **Installs the base CLI** and configures it for the project.
4. **Sets up the truth engine** with initial configuration.
5. **Creates the CI pipeline skeleton** with truth-checking stages.
6. **Generates the initial control files** (gitignore, editorconfig, linting config, etc.).
7. **Produces a Phase 0 checklist** -- concrete tasks to complete the foundation.

The bootstrap does not generate application code. It generates the governance infrastructure that application code will be built within.

### 2.2 Brownfield Bootstrap

For existing projects, the bootstrap installer:

1. **Scans the existing repository** to understand its current structure, dependencies, and patterns.
2. **Generates an initial compatibility report** -- what aligns with ProjectOS, what conflicts, what is missing.
3. **Creates the manifest** pre-populated with discovered components mapped to canonical categories (with NOT VERIFIED status).
4. **Installs the CLI** without modifying existing project structure.
5. **Produces an adoption roadmap** -- phased steps to achieve singularity alignment without disrupting the existing project.

The brownfield bootstrap never modifies existing files. It adds governance alongside the existing project and produces a plan for integration.

---

## Part 3: Brownfield Adapter

### 3.1 Purpose

The brownfield adapter is the tooling for incrementally bringing an existing project under ProjectOS governance. It is the most critical adoption tool because most real projects are brownfield.

### 3.2 Capabilities

- **Structure Mapping** -- Maps existing directory structure to canonical decomposition. Identifies what maps cleanly, what needs reorganization, and what does not fit.
- **Truth Extraction** -- Examines existing tests, CI results, and code to infer initial truth statuses for discovered features and components.
- **Dependency Analysis** -- Maps the dependency graph and identifies circular dependencies, unused dependencies, and vulnerability exposure.
- **Safe Adaptation** -- Applies non-destructive changes that bring the project closer to alignment without breaking existing functionality. Renames are opt-in. Restructuring is opt-in. Nothing is forced.
- **Progress Tracking** -- Tracks adoption progress: what percentage of the codebase is under governance, what remains ungoverned, what truth statuses have been verified vs. inferred.

### 3.3 Safety Constraints

The brownfield adapter operates under strict safety rules:

- **No destructive changes without explicit confirmation.** It never deletes, renames, or restructures without the user approving each change.
- **Rollback capability.** Every adaptation step is reversible.
- **Incremental adoption.** The project does not need to be fully governed in one pass. Partial governance is valid and expected.
- **Existing CI preservation.** The adapter adds to existing CI, it does not replace it.

---

## Part 4: Domain Packs

### 4.1 Concept

Domain packs provide pre-defined entity schemas, event catalogs, skill templates, and workflow patterns for specific application domains.

### 4.2 Examples

- **Web Application Pack** -- User entity, Session entity, authentication skills, CRUD workflows, common API patterns.
- **E-Commerce Pack** -- Product, Order, Cart, Payment entities. Checkout workflow. Inventory events.
- **SaaS Pack** -- Tenant, Subscription, Billing entities. Onboarding workflow. Usage tracking events.
- **API Service Pack** -- Request/Response contracts, rate limiting rules, versioning patterns.
- **Data Pipeline Pack** -- Source, Transform, Sink entities. Pipeline workflow. Quality check events.

### 4.3 Pack Contract

Every domain pack must satisfy:

- **Manifest Extension** -- The pack adds to the manifest using the canonical format.
- **Singularity Compliance** -- The pack does not introduce its own truth model, layer model, or governance. It extends the existing singular models.
- **Truth-Aware** -- All provided components come with truth statuses (typically STUB at installation, requiring user implementation).
- **Documented** -- Every entity, event, skill, and workflow in the pack is documented.
- **Removable** -- Packs can be cleanly removed without leaving orphaned references.

---

## Part 5: Prompt Pack

### 5.1 Concept

The prompt pack provides the system prompts, instruction documents, and agent directives that govern AI behavior within ProjectOS projects. This includes the prompts you are reading right now.

### 5.2 Contents

- Universal prompts (master system, kickoff, audit, restructuring, etc.)
- Domain-specific prompts (tailored to specific pack domains)
- Agent prompts (specific instructions for specific agent types)
- Evaluation prompts (instructions for quality assessment agents)
- Security prompts (instructions for security-focused agents)

### 5.3 Prompt Governance

Prompts are version-controlled, tested, and treated as first-class code:

- Prompts have truth statuses (a prompt that references non-existent features is MISLEADING).
- Prompts are tested (prompt tests verify that agents following the prompt produce expected behavior patterns).
- Prompts are versioned (when the framework evolves, prompts are updated in sync).

---

## Part 6: Audit Tools

### 6.1 Concept

Standalone tools for assessing project health, truth accuracy, and singularity alignment.

### 6.2 Tools

- **Truth Auditor** -- Scans the project and verifies truth statuses against evidence. Detects WORKING claims with no tests, MISSING features with existing code, DEAD surfaces still referenced.
- **Singularity Scanner** -- Detects violations of all five Singularity Laws. Produces a report with severity ratings and correction suggestions.
- **Stub Scanner** -- Finds all stubs in the codebase. Reports what they pretend to do and what depends on them.
- **Dead Surface Scanner** -- Finds unreachable code, unused exports, disconnected handlers, orphan files.
- **Wiring Checker** -- Verifies that routes connect to handlers, events connect to consumers, services connect to dependencies.
- **Dependency Auditor** -- Checks for outdated, vulnerable, unused, and circular dependencies.

---

## Part 7: Documentation and Control Pack

### 7.1 Concept

Templates, generators, and validators for project documentation.

### 7.2 Contents

- ADR template and generator
- API contract template
- Runbook template
- Policy document templates (security, data, access)
- Manifest documentation generator (auto-generates human-readable docs from the manifest)
- Changelog generator (derives changelogs from manifest truth status changes)

---

## Part 8: Security Pack

### 8.1 Concept

Security assessment, monitoring, and enforcement tools.

### 8.2 Contents

- Threat model template and generator
- Secret scanner (pre-commit hook and CI check)
- Dependency vulnerability checker
- Permission model validator
- Attack surface mapper
- Security posture report generator

---

## Part 9: CLI Design

### 9.1 Greenfield CLI Mode

Commands for starting new projects:

```
projectos init [--domain <pack>]
```
Initialize a new ProjectOS-governed project. Optionally install a domain pack. Runs the bootstrap installer.

```
projectos pack add <pack-name>
```
Install a domain pack, prompt pack, security pack, or any extension pack. Validates singularity compliance before installation.

```
projectos doctor
```
Run comprehensive health checks: manifest freshness, truth accuracy, singularity alignment, dependency health, CI alignment. Produces a health report with actionable findings.

### 9.2 Brownfield CLI Mode

Commands for adopting ProjectOS in existing projects:

```
projectos scan
```
Scan an existing repository. Produce an inventory, initial truth matrix, and compatibility report. Non-destructive.

```
projectos report
```
Generate a detailed report of the current project state: what exists, what is wired, what is tested, what is truthful, what is misleading.

```
projectos adapt [--safe] [--dry-run]
```
Apply non-destructive adaptations to bring the project toward ProjectOS governance. With `--safe`, only the most conservative changes are applied. With `--dry-run`, changes are previewed but not applied.

```
projectos singularity-check
```
Run singularity analysis. Detect violations of all five laws. Produce a report with severity ratings and correction paths.

### 9.3 Release CLI Mode

Commands for validating release readiness:

```
projectos release-check [--level <level>]
```
Verify that the project meets release criteria. Level determines strictness: `minimal` (no critical truth violations), `standard` (all claimed features verified), `strict` (full singularity alignment, no PARTIAL or STUB in release scope).

```
projectos doctor --ci
```
Run health checks in CI mode. Exit with non-zero code on failures. Suitable for pipeline integration.

---

## Part 10: Monorepo Structure

### 10.1 Repository Layout

```
projectos/
  packages/
    core/                    # Manifest schema, truth engine, singularity checker
    cli/                     # Command-line interface
    bootstrap/               # Greenfield and brownfield bootstrap logic
    adapter/                 # Brownfield adapter
    audit/                   # Audit tools (truth, singularity, stub, dead, wiring)
    security/                # Security pack
    docs/                    # Documentation and control pack
  packs/
    domain/
      web-app/               # Web application domain pack
      ecommerce/             # E-commerce domain pack
      saas/                  # SaaS domain pack
      api-service/           # API service domain pack
      data-pipeline/         # Data pipeline domain pack
    prompts/
      universal/             # Universal prompt pack
      domain/                # Domain-specific prompts
      agents/                # Agent-specific prompts
  tests/
    core/                    # Core package tests
    cli/                     # CLI tests
    integration/             # Cross-package integration tests
    packs/                   # Pack compliance tests
  docs/
    guide/                   # User guide
    reference/               # API and CLI reference
    architecture/            # Architecture documentation
    adrs/                    # Architecture Decision Records
  examples/
    greenfield/              # Example greenfield project
    brownfield/              # Example brownfield adoption
  manifest.yaml              # ProjectOS's own manifest (self-governed)
```

### 10.2 Self-Governance

ProjectOS governs itself. Its own manifest tracks its own features with truth statuses. Its own CI runs its own truth checks. Its own singularity checker validates its own alignment. This is not optional. A governance framework that does not govern itself has no credibility.

---

## Part 11: Adoption Strategy

### 11.1 Adoption Funnel

1. **Awareness** -- Developer encounters ProjectOS through content, community, or a colleague.
2. **Trial** -- Developer runs `projectos scan` on an existing project. Gets a free health report with no commitment.
3. **Adoption** -- Developer either starts a new project with `projectos init` or begins brownfield adoption with `projectos adapt --safe`.
4. **Governance** -- Developer integrates ProjectOS into CI, begins using truth tracking and singularity checks daily.
5. **Expansion** -- Developer installs packs, adds advanced layers, extends the framework.
6. **Advocacy** -- Developer recommends ProjectOS to others based on concrete benefits.

### 11.2 Key Adoption Principles

- **Zero-cost entry.** Running `scan` and `report` costs nothing and provides immediate value.
- **Non-destructive by default.** Nothing modifies the existing project without explicit approval.
- **Incremental value.** Even partial adoption provides value. You do not need full singularity alignment to benefit from truth tracking.
- **Framework-agnostic.** ProjectOS works with any language, any framework, any stack. It governs structure and truth, not implementation choices.
- **Self-documenting.** The manifest and truth matrix serve as living documentation of the project.

### 11.3 Anti-Patterns to Avoid

- **Boil-the-ocean adoption.** Do not try to fully govern a large existing project in one sprint. Incremental is correct.
- **Governance theater.** Do not add ProjectOS artifacts without actually using them. A manifest that nobody updates is worse than no manifest.
- **Tool worship.** ProjectOS is a governance philosophy implemented as tools. The tools serve the philosophy. The philosophy does not serve the tools.
- **Singularity zealotry.** Perfect singularity alignment is a goal, not a prerequisite for getting value. Do not let perfect be the enemy of governed.

---

## Part 12: Public Positioning

### 12.1 What ProjectOS Is

- A governance framework for treating any project as a controlled operating system.
- A truth-tracking system that tells you what actually works in your codebase.
- A structural integrity checker that prevents architectural fragmentation.
- A set of tools that make project health visible, measurable, and enforceable.

### 12.2 What ProjectOS Is Not

- Not a web framework. Not a build tool. Not a CI platform.
- Not opinionated about your tech stack, language, or deployment model.
- Not a replacement for your existing tools. It governs the project that uses those tools.
- Not an AI agent framework, although it governs how AI agents operate within projects.

### 12.3 Core Value Propositions

**For individual developers:**
- Know the true state of your project at any time.
- Stop guessing what works. Start knowing.
- Reduce time spent reverse-engineering your own codebase.

**For teams:**
- Shared vocabulary for project health (WORKING, PARTIAL, STUB, DEAD, MISLEADING, MISSING).
- Single source of truth for what the system is and what it does.
- Automated detection of structural drift and fragmentation.

**For organizations:**
- Consistent governance across all projects.
- Auditable project state for compliance and risk management.
- Reduced onboarding time for new team members.
- Measurable project health metrics.

### 12.4 Tagline Candidates

- "Your project is an operating system. Govern it like one."
- "Truth-tracked. Singularity-aligned. Structurally sound."
- "Stop guessing what works. Start knowing."

---

## Implementation Priority

Build and release in this order:

1. **Core + CLI + Bootstrap** -- The minimum product. `projectos init` and `projectos doctor` work.
2. **Audit Tools** -- `projectos scan`, `projectos report`, `projectos singularity-check` work. This is the brownfield entry point.
3. **Brownfield Adapter** -- `projectos adapt` works. This is the key adoption unlock.
4. **Prompt Pack** -- Universal prompts available. AI agents can be governed.
5. **First Domain Pack** -- One domain pack (web application or API service) demonstrates the extension model.
6. **Security Pack** -- Security assessment and enforcement tools available.
7. **Documentation Pack** -- Templates and generators for project documentation.
8. **Additional Domain Packs** -- Expand the pack ecosystem based on community demand.

Each release must self-govern: its own manifest must be current, its own truth statuses must be accurate, and its own singularity alignment must be verified.
