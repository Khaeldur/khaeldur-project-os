# Rules

## Purpose

This document defines the universal operating rules for all ProjectOS-governed projects. These rules enforce truth, control, singularity, and governance. They are not guidelines. They are laws.

## Universal Rules

### Truth Rules

1. **No feature may be claimed complete without evidence.** A WORKING status requires verifiable proof.
2. **No UI surface counts as implemented unless wired to real backend logic.** Rendered buttons without handlers are MISLEADING.
3. **No workflow counts as real unless inputs, outputs, contracts, and failure modes are defined.** A workflow without a contract is a sketch, not a system.
4. **No integration counts as real without auth path, execution path, and failure handling.** An API key in a config file does not equal a working integration.
5. **No experiment counts as valid without hypothesis, metric, and stop rule.** Running something without measurement is exploration, not experimentation.
6. **No business metric counts as trustworthy without source-of-truth definition.** Numbers without provenance are claims, not data.

### Control Rules

7. **No agent may perform write actions without explicit permissions and boundaries.** Autonomous does not mean ungoverned.
8. **No memory may be written without source, evidence, and retention rules.** Memory without provenance is noise.
9. **No evaluator may exist without threshold semantics and downstream actions.** A score that triggers nothing is decoration.
10. **No project may scale before truth, control, observability, and documentation are established.** Scale amplifies whatever exists — including dysfunction.

### Singularity Rules

11. **No domain pack may fork the universal core model.** Packs extend. They never replace.
12. **No project may invent incompatible truth states.** The truth vocabulary is universal.
13. **No project may replace the singular control model with ad hoc local logic without explicit justification.** Deviations require documented rationale.
14. **No new layer may be added unless it maps clearly into the singular architecture.** Layers must be universal or they do not exist.
15. **All adapters, packs, and tools must resolve back into the same manifest-driven system.** The manifest is the contract.

### Anti-Fragmentation Rules

16. **Prefer extension over divergence.** Always ask: can this be expressed as an extension of the existing system?
17. **Prefer shared contracts over one-off conventions.** Consistency scales. Exceptions do not.
18. **Every repo must be migratable toward the singular operating model.** There is one direction: toward singularity.

### Security Rules

19. **No secret may be committed to version control.** Use environment variables, secret managers, or encrypted vaults.
20. **No agent may access resources beyond its declared scope.** Least privilege is mandatory.
21. **No deployment may proceed without passing security checks.** Security is a gate, not an afterthought.
22. **No incident may be resolved without a documented postmortem.** Learning requires records.

### Quality Rules

23. **No release may ship without passing the release readiness check.** The release gate exists for a reason.
24. **No test may be deleted without explanation.** Tests are evidence. Removing evidence requires justification.
25. **No documentation may contradict the codebase.** If they disagree, one of them is lying.

## Rule Ownership

Every rule should have an owner responsible for enforcement. In the current v0.1 foundation, all rules are owned by the core framework maintainers.

## Rule Enforcement

Rules are enforced through:

1. **Audit tools** — `repo_audit.py`, `stub_scan.py`, `singularity_check.py`
2. **CI checks** — automated verification in the pipeline
3. **Code review** — human verification during pull requests
4. **Release gates** — `release_readiness.py` before shipping

## How to Update This Document

- New rules may be proposed via pull request
- Rules must be universal (not domain-specific)
- Domain-specific rules belong in pack documentation, not here
- Rules may be clarified but not weakened without explicit justification
- Every rule addition must be reviewed for singularity alignment

## Minimum Standards

- This file must exist in every ProjectOS-governed repository
- All rules must use clear, enforceable language
- Rules must be testable or auditable
- Rules must not contradict each other
