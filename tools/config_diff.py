#!/usr/bin/env python3
"""
config_diff.py -- Compare two configuration files.

Accepts two file paths as arguments.
- If both are JSON files, loads and compares them, printing added/removed/changed keys.
- If not JSON, prints a basic line-by-line diff.

Usage:
    python config_diff.py <file_a> <file_b>
"""

import json
import sys
from pathlib import Path
from difflib import unified_diff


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


def flatten_dict(d, prefix=""):
    """Flatten a nested dict into dot-separated key paths.

    Example: {"a": {"b": 1}} -> {"a.b": 1}
    """
    items = {}
    for k, v in d.items():
        full_key = f"{prefix}.{k}" if prefix else k
        if isinstance(v, dict):
            items.update(flatten_dict(v, full_key))
        else:
            items[full_key] = v
    return items


def compare_json(data_a, data_b, path_a, path_b):
    """Compare two JSON structures and print differences."""
    flat_a = flatten_dict(data_a) if isinstance(data_a, dict) else {"<root>": data_a}
    flat_b = flatten_dict(data_b) if isinstance(data_b, dict) else {"<root>": data_b}

    keys_a = set(flat_a.keys())
    keys_b = set(flat_b.keys())

    added = sorted(keys_b - keys_a)
    removed = sorted(keys_a - keys_b)
    common = sorted(keys_a & keys_b)

    changed = []
    for key in common:
        if flat_a[key] != flat_b[key]:
            changed.append((key, flat_a[key], flat_b[key]))

    print(f"=== JSON Comparison ===")
    print(f"  A: {path_a}")
    print(f"  B: {path_b}")
    print(f"  Keys in A: {len(flat_a)}")
    print(f"  Keys in B: {len(flat_b)}\n")

    if added:
        print(f"  Added in B ({len(added)}):")
        for key in added:
            print(f"    + {key}: {flat_b[key]!r}")
    else:
        print("  No keys added in B.")

    if removed:
        print(f"\n  Removed from A ({len(removed)}):")
        for key in removed:
            print(f"    - {key}: {flat_a[key]!r}")
    else:
        print("  No keys removed from A.")

    if changed:
        print(f"\n  Changed ({len(changed)}):")
        for key, val_a, val_b in changed:
            print(f"    ~ {key}:")
            print(f"        A: {val_a!r}")
            print(f"        B: {val_b!r}")
    else:
        print("  No keys changed.")

    if not added and not removed and not changed:
        print("\n  Files are identical.")


def compare_text(path_a, path_b):
    """Print a basic unified diff between two text files."""
    try:
        lines_a = Path(path_a).read_text(encoding="utf-8", errors="replace").splitlines(keepends=True)
        lines_b = Path(path_b).read_text(encoding="utf-8", errors="replace").splitlines(keepends=True)
    except OSError as e:
        print(f"ERROR reading files: {e}")
        sys.exit(1)

    diff = list(unified_diff(lines_a, lines_b, fromfile=str(path_a), tofile=str(path_b)))

    print(f"=== Text Diff ===")
    if diff:
        for line in diff:
            print(line, end="")
        print(f"\n\n  {len(diff)} diff line(s) found.")
    else:
        print("  Files are identical.")


def main():
    if len(sys.argv) != 3:
        print("Usage: python config_diff.py <file_a> <file_b>")
        print("\nCompares two files. JSON files get a structured key diff;")
        print("other files get a basic line diff.")
        sys.exit(1)

    path_a = Path(sys.argv[1])
    path_b = Path(sys.argv[2])

    # Resolve relative to repo root if paths aren't absolute
    repo_root = find_repo_root()
    if repo_root and not path_a.is_absolute():
        path_a = repo_root / path_a
    if repo_root and not path_b.is_absolute():
        path_b = repo_root / path_b

    if not path_a.exists():
        print(f"ERROR: File not found: {path_a}")
        sys.exit(1)
    if not path_b.exists():
        print(f"ERROR: File not found: {path_b}")
        sys.exit(1)

    # Determine if both are JSON
    both_json = path_a.suffix == ".json" and path_b.suffix == ".json"

    if both_json:
        try:
            data_a = json.loads(path_a.read_text(encoding="utf-8"))
            data_b = json.loads(path_b.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            print(f"ERROR: Failed to parse JSON: {e}")
            print("Falling back to text diff.\n")
            compare_text(path_a, path_b)
            return
        compare_json(data_a, data_b, path_a, path_b)
    else:
        compare_text(path_a, path_b)


if __name__ == "__main__":
    main()
