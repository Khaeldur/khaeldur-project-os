#!/usr/bin/env python3
"""
stub_scan.py -- Scan Python and markdown files for stub/placeholder patterns.

Detects TODO, FIXME, pass (as sole statement), NotImplementedError, placeholder,
stub, and HACK patterns. Reports file, line number, and matched pattern.
Prints summary counts at the end.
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


# Patterns to search for, with compiled regexes and labels
PATTERNS = [
    ("TODO", re.compile(r"\bTODO\b", re.IGNORECASE)),
    ("FIXME", re.compile(r"\bFIXME\b", re.IGNORECASE)),
    ("HACK", re.compile(r"\bHACK\b", re.IGNORECASE)),
    ("pass (bare)", re.compile(r"^\s*pass\s*(#.*)?$")),
    ("NotImplementedError", re.compile(r"NotImplementedError")),
    ("placeholder", re.compile(r"\bplaceholder\b", re.IGNORECASE)),
    ("stub", re.compile(r"\bstub\b", re.IGNORECASE)),
]

# File extensions to scan
SCAN_EXTENSIONS = {".py", ".md"}

# Directories to skip
SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv", ".tox"}


def scan_file(filepath):
    """Scan a single file for stub patterns. Return list of (line_num, pattern_name, line_text)."""
    hits = []
    try:
        with open(filepath, "r", encoding="utf-8", errors="replace") as f:
            for line_num, line in enumerate(f, start=1):
                for pattern_name, regex in PATTERNS:
                    if regex.search(line):
                        hits.append((line_num, pattern_name, line.rstrip()))
    except (OSError, UnicodeDecodeError):
        pass  # Skip files we can't read
    return hits


def collect_files(repo_root):
    """Collect all scannable files under repo root."""
    files = []
    for dirpath, dirnames, filenames in os.walk(repo_root):
        # Prune skipped directories in-place
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fname in filenames:
            if Path(fname).suffix in SCAN_EXTENSIONS:
                files.append(Path(dirpath) / fname)
    return files


def main():
    repo_root = find_repo_root()
    if repo_root is None:
        print("ERROR: Could not find repo root (no projectos.yaml found).")
        sys.exit(1)

    print(f"Repo root: {repo_root}")
    print(f"Scanning for stub/placeholder patterns in {', '.join(SCAN_EXTENSIONS)} files...\n")

    files = collect_files(repo_root)
    total_hits = 0
    pattern_counts = {name: 0 for name, _ in PATTERNS}
    files_with_hits = 0

    for filepath in sorted(files):
        hits = scan_file(filepath)
        if hits:
            files_with_hits += 1
            rel_path = filepath.relative_to(repo_root)
            for line_num, pattern_name, line_text in hits:
                # Truncate long lines for readability
                display_line = line_text[:120] + "..." if len(line_text) > 120 else line_text
                print(f"  {rel_path}:{line_num}  [{pattern_name}]  {display_line}")
                pattern_counts[pattern_name] += 1
                total_hits += 1

    # --- Summary ---
    print(f"\n=== Summary ===")
    print(f"  Files scanned: {len(files)}")
    print(f"  Files with hits: {files_with_hits}")
    print(f"  Total hits: {total_hits}")
    print(f"\n  By pattern:")
    for name, count in sorted(pattern_counts.items(), key=lambda x: -x[1]):
        if count > 0:
            print(f"    {name:25s} {count}")
    if total_hits == 0:
        print("  No stub/placeholder patterns found. Clean!")


if __name__ == "__main__":
    main()
