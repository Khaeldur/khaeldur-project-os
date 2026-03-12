#!/usr/bin/env python3
"""
singularity_check.py -- Verify presence and coherence of core singularity docs.

Checks for:
- Core singularity docs: SINGULARITY.md, ARCHITECTURE.md, RULES.md,
  FEATURE_TRUTH_MATRIX.md
- Fragmentation markers: multiple truth vocabularies, pack-local control files,
  disconnected manifests

The "singularity" principle means there should be ONE source of truth for
project structure and rules. This tool warns when it detects signs of
fragmentation or duplication that could undermine that principle.
"""

import os
import re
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


SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv", ".tox", ".eggs"}

# Core singularity docs -- these should exist in docs/ or repo root
CORE_DOCS = {
    "SINGULARITY.md": ["docs/SINGULARITY.md"],
    "ARCHITECTURE.md": ["docs/ARCHITECTURE.md"],
    "RULES.md": ["docs/RULES.md"],
    "FEATURE_TRUTH_MATRIX.md": ["docs/FEATURE_TRUTH_MATRIX.md"],
}

# Patterns that suggest truth vocabulary definitions (should only appear once)
TRUTH_VOCAB_PATTERNS = [
    re.compile(r"\|\s*(done|active|planned|stub|blocked|cut|deprecated)\s*\|.*\|", re.IGNORECASE),
    re.compile(r"(truth\s+vocabulary|status\s+definitions|feature\s+status)", re.IGNORECASE),
]

# Patterns that suggest pack-local control files (potential fragmentation)
PACK_LOCAL_CONTROL_PATTERNS = [
    "manifest.yaml",
    "manifest.yml",
    "manifest.json",
    "rules.yaml",
    "rules.yml",
    "config.yaml",
    "config.yml",
]

# Patterns in file content that suggest disconnected or duplicate manifests
DISCONNECTED_MANIFEST_PATTERNS = [
    re.compile(r"(?i)^#\s*manifest\b"),
    re.compile(r"(?i)^#\s*feature\s+(truth\s+)?matrix\b"),
    re.compile(r"(?i)source.of.truth", re.IGNORECASE),
]


def check_core_docs(repo_root):
    """Check that core singularity docs exist. Return (found, missing) dicts."""
    found = {}
    missing = {}
    for doc_name, search_paths in CORE_DOCS.items():
        located = None
        for sp in search_paths:
            full = repo_root / sp
            if full.exists():
                located = sp
                break
        if located:
            found[doc_name] = located
        else:
            missing[doc_name] = search_paths
    return found, missing


def scan_for_truth_vocab_fragments(repo_root):
    """Find files containing truth vocabulary definitions (should ideally be only one)."""
    hits = []
    for dirpath, dirnames, filenames in os.walk(repo_root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fname in filenames:
            if not fname.endswith(".md"):
                continue
            filepath = Path(dirpath) / fname
            try:
                content = filepath.read_text(encoding="utf-8", errors="replace")
                for pattern in TRUTH_VOCAB_PATTERNS:
                    if pattern.search(content):
                        hits.append(filepath.relative_to(repo_root))
                        break
            except OSError:
                pass
    return hits


def scan_for_pack_local_controls(repo_root):
    """Find pack-local control files that might indicate fragmentation."""
    hits = []
    for dirpath, dirnames, filenames in os.walk(repo_root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        # Only flag these if they're in subdirectories (not repo root)
        rel_dir = Path(dirpath).relative_to(repo_root)
        if rel_dir == Path("."):
            continue  # Root-level control files are expected
        for fname in filenames:
            if fname.lower() in [p.lower() for p in PACK_LOCAL_CONTROL_PATTERNS]:
                hits.append(rel_dir / fname)
    return hits


def scan_for_disconnected_manifests(repo_root):
    """Find markdown files that claim to be manifests or truth sources outside docs/."""
    hits = []
    for dirpath, dirnames, filenames in os.walk(repo_root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        rel_dir = Path(dirpath).relative_to(repo_root)
        # Skip docs/ since that's the expected location
        if str(rel_dir).startswith("docs"):
            continue
        for fname in filenames:
            if not fname.endswith(".md"):
                continue
            filepath = Path(dirpath) / fname
            try:
                # Only check the first 20 lines (headers)
                with open(filepath, "r", encoding="utf-8", errors="replace") as f:
                    head = "".join(f.readline() for _ in range(20))
                for pattern in DISCONNECTED_MANIFEST_PATTERNS:
                    if pattern.search(head):
                        hits.append(filepath.relative_to(repo_root))
                        break
            except OSError:
                pass
    return hits


def main():
    repo_root = find_repo_root()
    if repo_root is None:
        print("ERROR: Could not find repo root (no projectos.yaml found).")
        sys.exit(1)

    print(f"Repo root: {repo_root}\n")
    print("=== Singularity Check ===\n")

    warnings = []

    # --- Core docs ---
    print("  Core Singularity Documents:")
    found, missing = check_core_docs(repo_root)
    for doc_name, path in sorted(found.items()):
        print(f"    [OK]      {doc_name:35s} -> {path}")
    for doc_name, paths in sorted(missing.items()):
        print(f"    [MISSING] {doc_name:35s} (searched: {', '.join(paths)})")
        warnings.append(f"Missing core doc: {doc_name}")

    # --- Truth vocabulary fragmentation ---
    print("\n  Truth Vocabulary Definitions:")
    vocab_hits = scan_for_truth_vocab_fragments(repo_root)
    if len(vocab_hits) == 0:
        print("    No truth vocabulary definitions found.")
        warnings.append("No truth vocabulary defined anywhere -- consider adding to FEATURE_TRUTH_MATRIX.md")
    elif len(vocab_hits) == 1:
        print(f"    [OK] Single definition in: {vocab_hits[0]}")
    else:
        print(f"    [WARN] Multiple definitions found ({len(vocab_hits)} files):")
        for hit in sorted(vocab_hits):
            print(f"      - {hit}")
        warnings.append(f"Truth vocabulary defined in {len(vocab_hits)} files -- risk of divergence")

    # --- Pack-local control files ---
    print("\n  Pack-Local Control Files:")
    pack_hits = scan_for_pack_local_controls(repo_root)
    if pack_hits:
        print(f"    [WARN] Found {len(pack_hits)} pack-local control file(s):")
        for hit in sorted(pack_hits):
            print(f"      - {hit}")
        warnings.append(f"{len(pack_hits)} pack-local control file(s) may fragment project governance")
    else:
        print("    [OK] No pack-local control files found outside repo root.")

    # --- Disconnected manifests ---
    print("\n  Disconnected Manifests:")
    manifest_hits = scan_for_disconnected_manifests(repo_root)
    if manifest_hits:
        print(f"    [WARN] Found {len(manifest_hits)} potential disconnected manifest(s):")
        for hit in sorted(manifest_hits):
            print(f"      - {hit}")
        warnings.append(f"{len(manifest_hits)} file(s) outside docs/ claim to be manifests or truth sources")
    else:
        print("    [OK] No disconnected manifests detected.")

    # --- Summary ---
    print(f"\n=== Summary ===")
    print(f"  Core docs: {len(found)}/{len(CORE_DOCS)} present")
    if warnings:
        print(f"  Warnings: {len(warnings)}")
        for w in warnings:
            print(f"    - {w}")
        print("\n  Singularity principle: ATTENTION NEEDED")
        print("  Review warnings above to maintain a single source of truth.")
    else:
        print("  Singularity principle: INTACT")
        print("  No fragmentation detected.")


if __name__ == "__main__":
    main()
