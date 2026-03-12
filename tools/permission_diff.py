#!/usr/bin/env python3
"""
permission_diff.py -- Compare two YAML or JSON policy files.

Loads both files, flattens nested keys into dot-separated paths, and reports
differences (added, removed, changed values).

Supports JSON natively. For YAML, uses a basic parser since PyYAML is not
always available (falls back to JSON-like subset parsing or prints an error).

Usage:
    python permission_diff.py <policy_a> <policy_b>
"""

import json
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


def basic_yaml_parse(text):
    """Very basic YAML-like parser for simple key: value structures.

    Handles:
    - Simple key: value pairs
    - Nested indentation (2-space)
    - Quoted and unquoted string values
    - Numeric and boolean values

    Does NOT handle: anchors, aliases, multi-line strings, flow sequences, etc.
    For full YAML support, install PyYAML.
    """
    result = {}
    stack = [(result, -1)]  # (current_dict, indent_level)

    for line in text.splitlines():
        stripped = line.rstrip()
        if not stripped or stripped.lstrip().startswith("#"):
            continue

        # Calculate indent level
        indent = len(line) - len(line.lstrip())

        # Pop stack to find parent at correct indent
        while len(stack) > 1 and stack[-1][1] >= indent:
            stack.pop()

        current_dict = stack[-1][0]

        # Match key: value
        match = re.match(r"^(\s*)([\w.-]+)\s*:\s*(.*)", stripped)
        if not match:
            continue

        key = match.group(2)
        value = match.group(3).strip()

        if not value:
            # Nested dict starts on next lines
            new_dict = {}
            current_dict[key] = new_dict
            stack.append((new_dict, indent))
        else:
            # Strip quotes if present
            if (value.startswith('"') and value.endswith('"')) or \
               (value.startswith("'") and value.endswith("'")):
                value = value[1:-1]
            elif value.lower() == "true":
                value = True
            elif value.lower() == "false":
                value = False
            elif value.lower() == "null" or value == "~":
                value = None
            else:
                try:
                    value = int(value)
                except ValueError:
                    try:
                        value = float(value)
                    except ValueError:
                        pass  # Keep as string

            current_dict[key] = value

    return result


def load_policy_file(filepath):
    """Load a JSON or YAML policy file. Return parsed dict."""
    content = filepath.read_text(encoding="utf-8", errors="replace")
    suffix = filepath.suffix.lower()

    if suffix == ".json":
        return json.loads(content)
    elif suffix in (".yaml", ".yml"):
        # Try to use PyYAML if available, otherwise use basic parser
        try:
            import yaml
            return yaml.safe_load(content)
        except ImportError:
            return basic_yaml_parse(content)
    else:
        # Try JSON first, then YAML-like
        try:
            return json.loads(content)
        except json.JSONDecodeError:
            return basic_yaml_parse(content)


def flatten_dict(d, prefix=""):
    """Flatten a nested dict into dot-separated key paths."""
    items = {}
    for k, v in d.items():
        full_key = f"{prefix}.{k}" if prefix else str(k)
        if isinstance(v, dict):
            items.update(flatten_dict(v, full_key))
        else:
            items[full_key] = v
    return items


def compare_policies(data_a, data_b, path_a, path_b):
    """Compare two policy structures and print differences."""
    flat_a = flatten_dict(data_a) if isinstance(data_a, dict) else {"<root>": data_a}
    flat_b = flatten_dict(data_b) if isinstance(data_b, dict) else {"<root>": data_b}

    keys_a = set(flat_a.keys())
    keys_b = set(flat_b.keys())

    added = sorted(keys_b - keys_a)
    removed = sorted(keys_a - keys_b)
    common = sorted(keys_a & keys_b)
    changed = [(k, flat_a[k], flat_b[k]) for k in common if flat_a[k] != flat_b[k]]

    print(f"=== Permission/Policy Diff ===")
    print(f"  A: {path_a}  ({len(flat_a)} keys)")
    print(f"  B: {path_b}  ({len(flat_b)} keys)\n")

    if added:
        print(f"  Added in B ({len(added)}):")
        for key in added:
            print(f"    + {key}: {flat_b[key]!r}")
    if removed:
        print(f"\n  Removed from A ({len(removed)}):")
        for key in removed:
            print(f"    - {key}: {flat_a[key]!r}")
    if changed:
        print(f"\n  Changed ({len(changed)}):")
        for key, val_a, val_b in changed:
            print(f"    ~ {key}:")
            print(f"        A: {val_a!r}")
            print(f"        B: {val_b!r}")

    if not added and not removed and not changed:
        print("  Policies are identical.")
    else:
        total = len(added) + len(removed) + len(changed)
        print(f"\n  Total differences: {total}")


def main():
    if len(sys.argv) != 3:
        print("Usage: python permission_diff.py <policy_a> <policy_b>")
        print()
        print("Compare two YAML or JSON policy/permission files.")
        print("Flattens nested keys and reports added/removed/changed values.")
        print()
        print("Examples:")
        print("  python permission_diff.py roles_v1.yaml roles_v2.yaml")
        print("  python permission_diff.py policy_old.json policy_new.json")
        sys.exit(1)

    path_a = Path(sys.argv[1])
    path_b = Path(sys.argv[2])

    # Resolve relative to repo root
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

    try:
        data_a = load_policy_file(path_a)
        data_b = load_policy_file(path_b)
    except (json.JSONDecodeError, ValueError) as e:
        print(f"ERROR: Failed to parse file: {e}")
        sys.exit(1)

    if not isinstance(data_a, dict) or not isinstance(data_b, dict):
        print("WARNING: One or both files did not parse as a dict structure.")
        print("Comparison may be limited.\n")

    compare_policies(data_a, data_b, path_a, path_b)


if __name__ == "__main__":
    main()
