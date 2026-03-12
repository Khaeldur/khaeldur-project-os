#!/usr/bin/env python3
"""
artifact_trace.py -- Detect common artifact producer/consumer patterns.

Scans Python files for:
- Producer patterns: write, save, export, dump (files that produce output)
- Consumer patterns: read, load, import, parse (files that consume input)

Reports which files are producers, which are consumers, and flags potential
orphans (producers with no consumers, or vice versa).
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


SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv", ".tox"}

# Patterns indicating a file produces output artifacts
PRODUCER_PATTERNS = [
    re.compile(r"\b(write|write_text|write_bytes)\s*\(", re.IGNORECASE),
    re.compile(r"\b(save|savefig|to_csv|to_json|to_yaml)\s*\(", re.IGNORECASE),
    re.compile(r"\b(export|dump|dumps)\s*\(", re.IGNORECASE),
    re.compile(r"open\s*\(.*['\"]w['\"]", re.IGNORECASE),
]

# Patterns indicating a file consumes input artifacts
CONSUMER_PATTERNS = [
    re.compile(r"\b(read|read_text|read_bytes|readline|readlines)\s*\(", re.IGNORECASE),
    re.compile(r"\b(load|loads|read_csv|read_json|read_yaml)\s*\(", re.IGNORECASE),
    re.compile(r"\b(parse|from_file|from_json)\s*\(", re.IGNORECASE),
    re.compile(r"open\s*\(.*['\"]r['\"]", re.IGNORECASE),
]


def scan_file(filepath):
    """Scan a file for producer and consumer patterns.

    Returns (producer_hits, consumer_hits) -- each a list of (line_num, matched_text).
    """
    producers = []
    consumers = []
    try:
        with open(filepath, "r", encoding="utf-8", errors="replace") as f:
            for line_num, line in enumerate(f, start=1):
                for pat in PRODUCER_PATTERNS:
                    if pat.search(line):
                        producers.append((line_num, line.strip()[:100]))
                        break  # one match per line is enough
                for pat in CONSUMER_PATTERNS:
                    if pat.search(line):
                        consumers.append((line_num, line.strip()[:100]))
                        break
    except (OSError, UnicodeDecodeError):
        pass
    return producers, consumers


def collect_python_files(repo_root):
    """Collect all .py files under repo root."""
    files = []
    for dirpath, dirnames, filenames in os.walk(repo_root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fname in filenames:
            if fname.endswith(".py"):
                files.append(Path(dirpath) / fname)
    return files


def main():
    repo_root = find_repo_root()
    if repo_root is None:
        print("ERROR: Could not find repo root (no projectos.yaml found).")
        sys.exit(1)

    print(f"Repo root: {repo_root}\n")

    py_files = collect_python_files(repo_root)
    print(f"Python files scanned: {len(py_files)}\n")

    producers = {}  # filepath -> list of hits
    consumers = {}  # filepath -> list of hits

    for filepath in sorted(py_files):
        prod_hits, cons_hits = scan_file(filepath)
        rel = filepath.relative_to(repo_root)
        if prod_hits:
            producers[rel] = prod_hits
        if cons_hits:
            consumers[rel] = cons_hits

    # --- Producers ---
    print("=== Artifact Producers (write/save/export/dump) ===")
    if producers:
        for rel, hits in sorted(producers.items()):
            print(f"  {rel}  ({len(hits)} pattern(s))")
            for line_num, text in hits[:3]:  # Show up to 3 examples
                print(f"    L{line_num}: {text}")
    else:
        print("  No producer patterns found.")

    # --- Consumers ---
    print("\n=== Artifact Consumers (read/load/parse) ===")
    if consumers:
        for rel, hits in sorted(consumers.items()):
            print(f"  {rel}  ({len(hits)} pattern(s))")
            for line_num, text in hits[:3]:
                print(f"    L{line_num}: {text}")
    else:
        print("  No consumer patterns found.")

    # --- Orphan analysis ---
    print("\n=== Orphan Analysis ===")
    producer_only = set(producers.keys()) - set(consumers.keys())
    consumer_only = set(consumers.keys()) - set(producers.keys())
    both = set(producers.keys()) & set(consumers.keys())

    print(f"  Files that only produce: {len(producer_only)}")
    for f in sorted(producer_only):
        print(f"    [PRODUCER ONLY] {f}")

    print(f"  Files that only consume: {len(consumer_only)}")
    for f in sorted(consumer_only):
        print(f"    [CONSUMER ONLY] {f}")

    print(f"  Files that both produce and consume: {len(both)}")

    print(f"\n  Summary: {len(producers)} producer(s), {len(consumers)} consumer(s), "
          f"{len(both)} bidirectional")


if __name__ == "__main__":
    main()
