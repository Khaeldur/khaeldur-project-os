#!/usr/bin/env python3
"""
repo_audit.py -- Check for presence of major docs and inventory file counts by area.

Audits the repository structure for expected documentation files and directories,
flags obviously missing core structure, and prints a summary report.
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
    # Fallback: try cwd
    cwd = Path.cwd().resolve()
    while cwd != cwd.parent:
        if (cwd / "projectos.yaml").exists():
            return cwd
        cwd = cwd.parent
    return None


# Core docs expected at docs/ or repo root
EXPECTED_DOCS = [
    "docs/ARCHITECTURE.md",
    "docs/SINGULARITY.md",
    "docs/FEATURE_TRUTH_MATRIX.md",
    "docs/RULES.md",
    "docs/SECURITY_ARCHITECTURE.md",
    "docs/THREAT_MODEL.md",
    "README.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "projectos.yaml",
]

# Directories to inventory
INVENTORY_DIRS = ["docs", "tools", "schemas", "packs", "prompts"]


def check_docs(repo_root):
    """Check for presence of each expected doc. Return (found, missing) lists."""
    found = []
    missing = []
    for doc in EXPECTED_DOCS:
        full_path = repo_root / doc
        if full_path.exists():
            found.append(doc)
        else:
            missing.append(doc)
    return found, missing


def count_files_by_area(repo_root):
    """Count files in each inventory directory. Return dict of area -> count."""
    counts = {}
    for area in INVENTORY_DIRS:
        area_path = repo_root / area
        if area_path.is_dir():
            file_count = sum(1 for f in area_path.rglob("*") if f.is_file())
            counts[area] = file_count
        else:
            counts[area] = None  # Directory does not exist
    return counts


def main():
    repo_root = find_repo_root()
    if repo_root is None:
        print("ERROR: Could not find repo root (no projectos.yaml found).")
        print("Run this script from within the project, or ensure projectos.yaml exists.")
        sys.exit(1)

    print(f"Repo root: {repo_root}\n")

    # --- Doc presence check ---
    found, missing = check_docs(repo_root)
    print("=== Documentation Presence ===")
    for doc in found:
        print(f"  [OK]      {doc}")
    for doc in missing:
        print(f"  [MISSING] {doc}")

    print(f"\n  Found: {len(found)}/{len(EXPECTED_DOCS)}")
    if missing:
        print(f"  Missing: {len(missing)} -- action recommended")
    else:
        print("  All expected docs present.")

    # --- File inventory by area ---
    print("\n=== File Inventory by Area ===")
    counts = count_files_by_area(repo_root)
    for area, count in counts.items():
        if count is None:
            print(f"  {area + '/':12s} DIRECTORY NOT FOUND")
        else:
            print(f"  {area + '/':12s} {count} file(s)")

    # --- Core structure flags ---
    print("\n=== Structure Flags ===")
    flags = []
    if not (repo_root / "projectos.yaml").exists():
        flags.append("projectos.yaml is missing -- this is the project manifest")
    if counts.get("tools") is None:
        flags.append("tools/ directory is missing")
    if counts.get("docs") is None:
        flags.append("docs/ directory is missing")
    if counts.get("schemas") is None:
        flags.append("schemas/ directory is missing -- consider adding schema definitions")
    if not flags:
        print("  No critical structure issues detected.")
    else:
        for flag in flags:
            print(f"  [FLAG] {flag}")

    # --- Summary ---
    print("\n=== Summary ===")
    health = "GOOD" if not missing and not flags else "NEEDS ATTENTION"
    print(f"  Overall repo health: {health}")
    print(f"  Docs: {len(found)}/{len(EXPECTED_DOCS)} present")
    total_files = sum(c for c in counts.values() if c is not None)
    print(f"  Total tracked files across areas: {total_files}")


if __name__ == "__main__":
    main()
