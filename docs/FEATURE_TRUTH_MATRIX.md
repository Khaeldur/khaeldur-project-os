# Feature Truth Matrix

## Purpose

This document is the living truth source for what is actually implemented, verified, and real in the project. It replaces assumptions with evidence-backed status tracking.

## Status Vocabulary

| Status | Meaning | Evidence Required |
|---|---|---|
| `WORKING` | Implemented, wired, tested, evidenced | Test results, demo, or verifiable output |
| `PARTIAL` | Real but incomplete — scope and gaps defined | List of what works and what does not |
| `STUB` | Placeholder only — no real logic | Acknowledgment of placeholder status |
| `DEAD` | Exists but disconnected, abandoned, or broken | Explanation of why it is dead |
| `MISLEADING` | Surface suggests a capability that is not real | Description of what it appears to do vs what it actually does |
| `MISSING` | Expected but does not exist | Acknowledgment of absence |
| `NOT VERIFIED` | Exists but has not been verified | Marked for verification |

## Truth Rules

1. **File existence does not equal feature reality.** A file named `auth.py` does not mean authentication works.
2. **UI existence does not equal backend implementation.** A button that renders does not mean the action behind it is wired.
3. **Test names do not equal coverage.** A test file named `test_auth.py` does not mean authentication is tested.
4. **Docs do not equal proof.** A README claiming a feature exists does not make it real.
5. **Output appearance does not equal correctness.** A page that renders does not mean the data is correct.
6. **Feature completion requires evidence.** Every WORKING status must point to verifiable proof.

## Evidence Rules

- Every `WORKING` feature must have at least one evidence artifact (test, demo, log, or screenshot)
- Every `PARTIAL` feature must list what works and what does not
- `STUB` and `MISSING` statuses do not require evidence but must be honestly declared
- `MISLEADING` status must describe the gap between appearance and reality
- Evidence must be updated when features change

## Verification Checklist

When verifying a feature, check:

- [ ] Does the code exist?
- [ ] Does it execute without errors?
- [ ] Is it wired to the system (not orphaned)?
- [ ] Does it produce correct output?
- [ ] Is there a test that exercises it?
- [ ] Does the test pass?
- [ ] Is the documentation accurate?
- [ ] Is the truth status current?

## Feature Truth Matrix — ProjectOS v0.1

| Area | Feature | Status | Evidence | Owner | Last Verified |
|---|---|---|---|---|---|
| **Docs** | ARCHITECTURE.md | WORKING | File exists with real content | core | 2026-03-12 |
| **Docs** | SINGULARITY.md | WORKING | File exists with real content | core | 2026-03-12 |
| **Docs** | FEATURE_TRUTH_MATRIX.md | WORKING | This file | core | 2026-03-12 |
| **Docs** | RULES.md | WORKING | File exists with real content | core | 2026-03-12 |
| **Docs** | SECURITY_ARCHITECTURE.md | WORKING | File exists with real content | core | 2026-03-12 |
| **Docs** | THREAT_MODEL.md | WORKING | File exists with real content | core | 2026-03-12 |
| **Docs** | All other docs | WORKING | Files exist with starter content | core | 2026-03-12 |
| **Manifest** | projectos.yaml | WORKING | Valid YAML, structured content | core | 2026-03-12 |
| **Schema** | projectos.schema.json | WORKING | Valid JSON Schema | core | 2026-03-12 |
| **Schema** | skill.schema.json | WORKING | Valid JSON Schema | core | 2026-03-12 |
| **Schema** | agent.schema.json | WORKING | Valid JSON Schema | core | 2026-03-12 |
| **Schema** | workflow.schema.json | WORKING | Valid JSON Schema | core | 2026-03-12 |
| **Schema** | feature_truth.schema.json | WORKING | Valid JSON Schema | core | 2026-03-12 |
| **Tools** | repo_audit.py | WORKING | Runs, produces output | core | 2026-03-12 |
| **Tools** | stub_scan.py | WORKING | Runs, detects patterns | core | 2026-03-12 |
| **Tools** | secret_scan.py | WORKING | Runs, scans for secrets | core | 2026-03-12 |
| **Tools** | All other tools | WORKING | Runs, lightweight starters | core | 2026-03-12 |
| **Packs** | Domain pack content | STUB | README only, no implementation | — | 2026-03-12 |
| **CLI** | Bootstrap CLI | WORKING | cli/projectos_cli.py -- init, audit, status, check, verify, doctor | core | 2026-03-12 |
| **CLI** | Brownfield adapter | MISSING | Not yet implemented | — | — |
| **Runtime** | Agent runtime | MISSING | Not yet implemented | — | — |
| **Runtime** | Workflow engine | MISSING | Not yet implemented | — | — |
| **Runtime** | Memory persistence | MISSING | Not yet implemented | — | — |
| **CI** | GitHub Actions pipeline | WORKING | ci.yml exists, runs tools | core | 2026-03-12 |

## How to Update This Document

1. When a feature changes status, update its row immediately
2. When adding a new feature, add a new row
3. Always update the `Last Verified` date when re-checking status
4. Never mark something as `WORKING` without evidence
5. Prefer honest `STUB` or `MISSING` over optimistic `PARTIAL`
6. Review this matrix before every release

## Minimum Standards

- This file must exist in every ProjectOS-governed repository
- It must use the universal truth vocabulary (no custom statuses)
- It must be reviewed at least once per release cycle
- Evidence links should be added as the project matures
