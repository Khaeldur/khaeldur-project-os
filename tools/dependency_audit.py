#!/usr/bin/env python3
"""
dependency_audit.py -- Inspect common dependency manifest files.

Checks for the presence of:
- requirements.txt
- setup.py / setup.cfg
- pyproject.toml
- package.json
- Pipfile

For each found file, prints the name, count of dependencies, and lists them.
Flags if no dependency files are found at all.
"""

import json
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


def parse_requirements_txt(filepath):
    """Parse a requirements.txt file. Return list of dependency names."""
    deps = []
    try:
        for line in filepath.read_text(encoding="utf-8", errors="replace").splitlines():
            line = line.strip()
            # Skip comments, blank lines, options
            if not line or line.startswith("#") or line.startswith("-"):
                continue
            # Extract package name (before any version specifier)
            match = re.match(r"([A-Za-z0-9_.-]+)", line)
            if match:
                deps.append(match.group(1))
    except OSError:
        pass
    return deps


def parse_package_json(filepath):
    """Parse a package.json file. Return list of dependency names."""
    deps = []
    try:
        data = json.loads(filepath.read_text(encoding="utf-8"))
        for section in ["dependencies", "devDependencies", "peerDependencies"]:
            if section in data and isinstance(data[section], dict):
                deps.extend(data[section].keys())
    except (OSError, json.JSONDecodeError):
        pass
    return deps


def parse_pipfile(filepath):
    """Basic Pipfile parser -- extract package names from [packages] and [dev-packages]."""
    deps = []
    in_packages = False
    try:
        for line in filepath.read_text(encoding="utf-8", errors="replace").splitlines():
            stripped = line.strip()
            if stripped.startswith("[") and "packages" in stripped.lower():
                in_packages = True
                continue
            elif stripped.startswith("["):
                in_packages = False
                continue
            if in_packages and "=" in stripped:
                name = stripped.split("=")[0].strip().strip('"').strip("'")
                if name:
                    deps.append(name)
    except OSError:
        pass
    return deps


def parse_pyproject_toml(filepath):
    """Basic pyproject.toml parser -- extract dependency names without a TOML library.

    This is a best-effort regex parser since we avoid external dependencies.
    """
    deps = []
    try:
        content = filepath.read_text(encoding="utf-8", errors="replace")
        # Look for dependencies = [...] sections
        # Match strings inside a dependencies array
        dep_match = re.search(r"dependencies\s*=\s*\[(.*?)\]", content, re.DOTALL)
        if dep_match:
            block = dep_match.group(1)
            for item in re.findall(r'["\']([^"\']+)["\']', block):
                # Extract just the package name
                name = re.match(r"([A-Za-z0-9_.-]+)", item)
                if name:
                    deps.append(name.group(1))
    except OSError:
        pass
    return deps


def parse_setup_py(filepath):
    """Very basic setup.py parser -- look for install_requires strings."""
    deps = []
    try:
        content = filepath.read_text(encoding="utf-8", errors="replace")
        req_match = re.search(r"install_requires\s*=\s*\[(.*?)\]", content, re.DOTALL)
        if req_match:
            block = req_match.group(1)
            for item in re.findall(r'["\']([^"\']+)["\']', block):
                name = re.match(r"([A-Za-z0-9_.-]+)", item)
                if name:
                    deps.append(name.group(1))
    except OSError:
        pass
    return deps


# Map of filename -> parser function
DEPENDENCY_FILES = {
    "requirements.txt": parse_requirements_txt,
    "setup.py": parse_setup_py,
    "pyproject.toml": parse_pyproject_toml,
    "package.json": parse_package_json,
    "Pipfile": parse_pipfile,
}


def main():
    repo_root = find_repo_root()
    if repo_root is None:
        print("ERROR: Could not find repo root (no projectos.yaml found).")
        sys.exit(1)

    print(f"Repo root: {repo_root}\n")
    print("=== Dependency Audit ===\n")

    found_any = False

    for filename, parser in DEPENDENCY_FILES.items():
        filepath = repo_root / filename
        if filepath.exists():
            found_any = True
            deps = parser(filepath)
            print(f"  {filename}")
            print(f"    Dependencies: {len(deps)}")
            if deps:
                for dep in sorted(deps):
                    print(f"      - {dep}")
            else:
                print("      (none detected or empty)")
            print()

    # Also check for requirements-*.txt variants
    for req_file in sorted(repo_root.glob("requirements*.txt")):
        if req_file.name == "requirements.txt":
            continue  # Already handled above
        found_any = True
        deps = parse_requirements_txt(req_file)
        print(f"  {req_file.name}")
        print(f"    Dependencies: {len(deps)}")
        if deps:
            for dep in sorted(deps):
                print(f"      - {dep}")
        print()

    if not found_any:
        print("  [WARNING] No dependency manifest files found.")
        print("  Checked for: " + ", ".join(DEPENDENCY_FILES.keys()))
        print("  If this project has dependencies, consider adding a manifest file.")


if __name__ == "__main__":
    main()
