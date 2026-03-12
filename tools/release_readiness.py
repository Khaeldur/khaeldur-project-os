#!/usr/bin/env python3
"""
release_readiness.py -- Verify project readiness for release.

Checks:
- Key docs exist (README.md, LICENSE, CONTRIBUTING.md, projectos.yaml,
  docs/ARCHITECTURE.md, docs/SINGULARITY.md, docs/FEATURE_TRUTH_MATRIX.md,
  docs/RULES.md, docs/SECURITY_ARCHITECTURE.md)
- Key tools exist (tools/ directory with .py files)
- Schemas exist (schemas/ directory with files)

Prints pass/fail for each check and an overall readiness verdict.
"""

import os
import sys
from pathlib import Path


def find_repo_root(start=None):
    """Walk upward from start (or this file's directory) looking for projectos.yaml."""
    if start is None:
        start = Path(__file__).resolve().parent
    current = Path(start).resolve()
    while current != current.parent:
        if (current / "projectos.yaml").exists():
            return current
        current = current.parent
    cwd = Path.cwd().resolve()
    while cwd != cwd.parent:
        if (cwd / "projectos.yaml").exists():
            return cwd
        cwd = cwd.parent
    return None


# Documents required for release
REQUIRED_DOCS = [
    "README.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "projectos.yaml",
    "docs/ARCHITECTURE.md",
    "docs/SINGULARITY.md",
    "docs/FEATURE_TRUTH_MATRIX.md",
    "docs/RULES.md",
    "docs/SECURITY_ARCHITECTURE.md",
]

# Minimum number of tool files expected
MIN_TOOL_COUNT = 3

# Minimum number of schema files expected
MIN_SCHEMA_COUNT = 1


def check_doc(repo_root, doc_path):
    """Check if a single document exists and is non-empty."""
    full = repo_root / doc_path
    if not full.exists():
        return False, "missing"
    if full.stat().st_size == 0:
        return False, "empty"
    return True, "ok"


def check_tools(repo_root):
    """Check that tools/ directory exists and has Python files."""
    tools_dir = repo_root / "tools"
    if not tools_dir.is_dir():
        return False, "tools/ directory missing"
    py_files = list(tools_dir.glob("*.py"))
    if len(py_files) < MIN_TOOL_COUNT:
        return False, f"only {len(py_files)} .py file(s) (need >= {MIN_TOOL_COUNT})"
    return True, f"{len(py_files)} tool file(s) found"


def check_schemas(repo_root):
    """Check that schemas/ directory exists and has files."""
    schemas_dir = repo_root / "schemas"
    if not schemas_dir.is_dir():
        return False, "schemas/ directory missing"
    files = [f for f in schemas_dir.iterdir() if f.is_file()]
    if len(files) < MIN_SCHEMA_COUNT:
        return False, f"only {len(files)} file(s) (need >= {MIN_SCHEMA_COUNT})"
    return True, f"{len(files)} schema file(s) found"


def main():
    repo_root = find_repo_root()
    if repo_root is None:
        print("ERROR: Could not find repo root (no projectos.yaml found).")
        sys.exit(1)

    print(f"Repo root: {repo_root}\n")
    print("=== Release Readiness Check ===\n")

    total_checks = 0
    passed_checks = 0
    failed_items = []

    # --- Document checks ---
    print("  Documents:")
    for doc in REQUIRED_DOCS:
        total_checks += 1
        ok, detail = check_doc(repo_root, doc)
        status = "PASS" if ok else "FAIL"
        marker = "[PASS]" if ok else "[FAIL]"
        print(f"    {marker} {doc:45s} ({detail})")
        if ok:
            passed_checks += 1
        else:
            failed_items.append(f"doc: {doc} ({detail})")

    # --- Tools check ---
    print("\n  Tools:")
    total_checks += 1
    ok, detail = check_tools(repo_root)
    marker = "[PASS]" if ok else "[FAIL]"
    print(f"    {marker} {'tools/ directory':45s} ({detail})")
    if ok:
        passed_checks += 1
    else:
        failed_items.append(f"tools: {detail}")

    # --- Schemas check ---
    print("\n  Schemas:")
    total_checks += 1
    ok, detail = check_schemas(repo_root)
    marker = "[PASS]" if ok else "[FAIL]"
    print(f"    {marker} {'schemas/ directory':45s} ({detail})")
    if ok:
        passed_checks += 1
    else:
        failed_items.append(f"schemas: {detail}")

    # --- Verdict ---
    print(f"\n=== Verdict ===")
    print(f"  Passed: {passed_checks}/{total_checks}")

    if passed_checks == total_checks:
        print("  Status: READY FOR RELEASE")
        print("  All checks passed. Review manually before publishing.")
    elif passed_checks >= total_checks * 0.7:
        print("  Status: NEARLY READY")
        print("  Most checks passed. Address the following before release:")
        for item in failed_items:
            print(f"    - {item}")
    else:
        print("  Status: NOT READY")
        print("  Multiple checks failed. Address these issues:")
        for item in failed_items:
            print(f"    - {item}")


if __name__ == "__main__":
    main()
