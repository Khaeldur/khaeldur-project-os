#!/usr/bin/env python3
"""
wiring_audit.py -- Starter heuristic for detecting potential wiring disconnects.

Scans for:
- Python files that import modules which don't appear to exist in the repo.
- Test files without corresponding source files.

This is a heuristic tool -- it won't catch everything and may produce
false positives for stdlib or third-party imports. It's meant as a
starting point for spotting obvious wiring issues.
"""

import ast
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

# Common stdlib modules (a reasonable subset) -- imports of these are not flagged
STDLIB_MODULES = {
    "abc", "argparse", "ast", "asyncio", "base64", "bisect", "calendar",
    "collections", "configparser", "contextlib", "copy", "csv", "dataclasses",
    "datetime", "decimal", "difflib", "email", "enum", "functools", "getpass",
    "glob", "gzip", "hashlib", "hmac", "html", "http", "importlib", "inspect",
    "io", "itertools", "json", "logging", "math", "mimetypes", "multiprocessing",
    "operator", "os", "pathlib", "pickle", "platform", "pprint", "queue",
    "random", "re", "secrets", "shlex", "shutil", "signal", "socket",
    "sqlite3", "string", "struct", "subprocess", "sys", "tempfile", "textwrap",
    "threading", "time", "timeit", "traceback", "typing", "unittest", "urllib",
    "uuid", "warnings", "weakref", "xml", "zipfile",
}


def collect_python_files(repo_root):
    """Collect all .py files under repo root."""
    files = []
    for dirpath, dirnames, filenames in os.walk(repo_root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fname in filenames:
            if fname.endswith(".py"):
                files.append(Path(dirpath) / fname)
    return files


def extract_imports(filepath):
    """Parse a Python file and extract top-level module names from imports."""
    try:
        source = filepath.read_text(encoding="utf-8", errors="replace")
        tree = ast.parse(source, filename=str(filepath))
    except (SyntaxError, ValueError):
        return []

    modules = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                # Take only the top-level module name
                top = alias.name.split(".")[0]
                modules.append(top)
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                top = node.module.split(".")[0]
                modules.append(top)
    return modules


def build_repo_module_set(py_files, repo_root):
    """Build a set of module names that exist in the repo (by file/directory name)."""
    modules = set()
    for f in py_files:
        rel = f.relative_to(repo_root)
        # A file like tools/foo.py -> module "tools" and potentially "foo"
        parts = rel.parts
        for part in parts:
            name = part.replace(".py", "")
            if name != "__init__":
                modules.add(name)
    # Also add top-level directories that contain __init__.py as packages
    for dirpath, dirnames, filenames in os.walk(repo_root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        if "__init__.py" in filenames:
            rel = Path(dirpath).relative_to(repo_root)
            modules.add(rel.parts[0] if rel.parts else "")
    return modules


def check_missing_imports(py_files, repo_root):
    """Find imports that don't match stdlib or repo modules."""
    repo_modules = build_repo_module_set(py_files, repo_root)
    findings = []
    for filepath in py_files:
        imports = extract_imports(filepath)
        for mod in imports:
            if mod not in STDLIB_MODULES and mod not in repo_modules:
                findings.append((filepath.relative_to(repo_root), mod))
    return findings


def check_orphan_tests(py_files, repo_root):
    """Find test files without a clear corresponding source file."""
    test_files = []
    source_stems = set()

    for f in py_files:
        rel = f.relative_to(repo_root)
        name = f.stem
        if name.startswith("test_") or name.endswith("_test"):
            test_files.append(rel)
        else:
            source_stems.add(name)

    orphans = []
    for tf in test_files:
        # Derive expected source name: test_foo.py -> foo, foo_test.py -> foo
        stem = tf.stem
        if stem.startswith("test_"):
            expected = stem[5:]
        elif stem.endswith("_test"):
            expected = stem[:-5]
        else:
            continue
        if expected not in source_stems:
            orphans.append((tf, expected))
    return orphans


def main():
    repo_root = find_repo_root()
    if repo_root is None:
        print("ERROR: Could not find repo root (no projectos.yaml found).")
        sys.exit(1)

    print(f"Repo root: {repo_root}\n")

    py_files = collect_python_files(repo_root)
    print(f"Python files found: {len(py_files)}\n")

    # --- Missing imports ---
    print("=== Potentially Missing Imports ===")
    print("(Imports that are not stdlib and not found in the repo)\n")
    missing = check_missing_imports(py_files, repo_root)
    if missing:
        for filepath, mod in sorted(missing):
            print(f"  {filepath}  imports '{mod}'")
        print(f"\n  Total: {len(missing)} potentially missing import(s)")
        print("  Note: Third-party packages (pip-installed) will show here. That's expected.")
    else:
        print("  No obviously missing imports detected.")

    # --- Orphan tests ---
    print("\n=== Test Files Without Matching Source ===\n")
    orphans = check_orphan_tests(py_files, repo_root)
    if orphans:
        for test_file, expected_source in sorted(orphans):
            print(f"  {test_file}  (expected source: {expected_source}.py)")
        print(f"\n  Total: {len(orphans)} orphan test(s)")
    else:
        print("  All test files have matching source files (or no tests found).")


if __name__ == "__main__":
    main()
