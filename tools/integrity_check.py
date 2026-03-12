#!/usr/bin/env python3
"""
integrity_check.py -- Hash selected files using SHA-256 and print a manifest.

Hashes all .py, .yaml, .yml, .json, and .md files in the repo.
Prints a manifest-like output: hash, filepath, size.
Useful for verifying file integrity or detecting unexpected changes.
"""

import hashlib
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


SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv", ".tox", ".eggs"}

# File extensions to include in the manifest
TRACKED_EXTENSIONS = {".py", ".yaml", ".yml", ".json", ".md"}


def sha256_file(filepath):
    """Compute SHA-256 hash of a file. Return hex digest string."""
    h = hashlib.sha256()
    try:
        with open(filepath, "rb") as f:
            while True:
                chunk = f.read(8192)
                if not chunk:
                    break
                h.update(chunk)
        return h.hexdigest()
    except OSError:
        return None


def collect_files(repo_root):
    """Collect all trackable files under repo root."""
    files = []
    for dirpath, dirnames, filenames in os.walk(repo_root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fname in filenames:
            if Path(fname).suffix.lower() in TRACKED_EXTENSIONS:
                files.append(Path(dirpath) / fname)
    return sorted(files)


def format_size(size_bytes):
    """Format file size in a human-readable way."""
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.1f} KB"
    else:
        return f"{size_bytes / (1024 * 1024):.1f} MB"


def main():
    repo_root = find_repo_root()
    if repo_root is None:
        print("ERROR: Could not find repo root (no projectos.yaml found).")
        sys.exit(1)

    print(f"Repo root: {repo_root}")
    print(f"Tracked extensions: {', '.join(sorted(TRACKED_EXTENSIONS))}")
    print()

    files = collect_files(repo_root)
    print(f"=== Integrity Manifest ({len(files)} files) ===\n")

    # Header
    print(f"{'SHA-256':64s}  {'Size':>10s}  Path")
    print("-" * 64 + "  " + "-" * 10 + "  " + "-" * 40)

    total_size = 0
    error_count = 0

    for filepath in files:
        rel = filepath.relative_to(repo_root)
        digest = sha256_file(filepath)
        if digest is None:
            print(f"{'ERROR':64s}  {'?':>10s}  {rel}")
            error_count += 1
            continue

        try:
            size = filepath.stat().st_size
        except OSError:
            size = 0
        total_size += size

        print(f"{digest}  {format_size(size):>10s}  {rel}")

    # --- Summary ---
    print()
    print(f"=== Summary ===")
    print(f"  Files hashed: {len(files)}")
    print(f"  Total size: {format_size(total_size)}")
    if error_count:
        print(f"  Errors: {error_count} file(s) could not be read")
    print(f"\n  To verify: re-run this tool and compare output.")
    print(f"  Tip: Redirect output to a file for future comparison:")
    print(f"    python tools/integrity_check.py > manifest.txt")


if __name__ == "__main__":
    main()
