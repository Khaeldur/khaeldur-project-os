# Contributing to Khaeldur ProjectOS

Thank you for considering a contribution to ProjectOS. This project is designed to grow through community contributions while maintaining its singular core identity.

## How to Contribute

### 1. Understand the Singularity Principle

Before contributing, read [docs/SINGULARITY.md](docs/SINGULARITY.md). Every contribution must align with the singular universal core. Contributions that fork the core philosophy, introduce parallel truth vocabularies, or create disconnected sub-frameworks will not be accepted.

### 2. Types of Contributions

**Documentation improvements**
- Fix errors, improve clarity, add missing sections
- All docs must follow the structure defined in their own headers

**Tool improvements**
- Extend existing audit tools with better heuristics
- Add new tools that align with the universal control model
- Tools must be lightweight, readable, and locally runnable

**Schema improvements**
- Extend schemas with useful fields
- Maintain backward compatibility
- Validate against real-world project structures

**Domain packs**
- Extend existing pack definitions
- Propose new domain packs
- Packs must extend the core, never fork it

**Prompt improvements**
- Improve prompt clarity and coverage
- Add new prompts that align with the framework

**Bug fixes and corrections**
- Fix broken tool behavior
- Correct schema validation issues
- Fix CI pipeline issues

### 3. Contribution Process

1. Fork the repository
2. Create a branch with a clear name: `fix/tool-name`, `docs/section-name`, `pack/domain-name`
3. Make your changes
4. Run `python tools/repo_audit.py` to verify structure
5. Run `python tools/singularity_check.py` to verify alignment
6. Submit a pull request with a clear description

### 4. Pull Request Requirements

- Describe what changed and why
- Reference any related issues
- Confirm that your change aligns with the singularity principle
- Confirm that no new parallel frameworks or truth vocabularies were introduced
- Include evidence that tools still pass basic checks

### 5. What Will Not Be Accepted

- Changes that introduce parallel core philosophies
- Domain-specific truth vocabularies that diverge from the universal model
- Tools that require external service dependencies for core functionality
- Documentation that claims ISO certification, compliance, or enterprise-readiness
- Contributions that prioritize marketing language over technical accuracy

## Code Style

- Python tools: readable, minimal, well-commented
- Documentation: structured markdown, clear section hierarchy
- Schemas: valid JSON Schema, minimal but useful
- YAML: consistent indentation, commented sections

## Questions

Open an issue if you are unsure whether a contribution aligns with the framework. It is better to ask first than to build something that conflicts with the singular core.

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
