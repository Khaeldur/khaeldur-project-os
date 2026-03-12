#!/usr/bin/env python3
"""
projectos_cli.py -- Khaeldur ProjectOS Command-Line Interface.

A single-file CLI for managing ProjectOS-governed projects. Provides commands
for initialization, auditing, status reporting, release readiness checks,
structure verification, and installation health checks.

Usage:
    python cli/projectos_cli.py <command> [options]
    python -m cli <command> [options]

Commands:
    init     Initialize a new project with ProjectOS structure
    audit    Run all audit tools and produce a combined report
    status   Show project truth status from FEATURE_TRUTH_MATRIX.md
    check    Run release readiness check
    verify   Verify project structure matches manifest
    doctor   Health check of the ProjectOS installation

Requirements: Python 3.8+, stdlib only (no external dependencies).
"""

import argparse
import json
import os
import re
import subprocess
import sys
import textwrap
from datetime import datetime
from pathlib import Path

# ---------------------------------------------------------------------------
# Version
# ---------------------------------------------------------------------------

__version__ = "0.1.0"

# ---------------------------------------------------------------------------
# ANSI Color Helpers
# ---------------------------------------------------------------------------

_COLOR_SUPPORT = hasattr(sys.stdout, "isatty") and sys.stdout.isatty()


def _supports_color():
    """Detect whether the terminal supports ANSI color codes."""
    if os.environ.get("NO_COLOR"):
        return False
    if os.environ.get("FORCE_COLOR"):
        return True
    return _COLOR_SUPPORT


class _Colors:
    """ANSI color codes. All resolve to empty strings when color is disabled."""

    def __init__(self):
        self.enabled = _supports_color()

    def _code(self, code):
        return code if self.enabled else ""

    @property
    def RESET(self):
        return self._code("\033[0m")

    @property
    def BOLD(self):
        return self._code("\033[1m")

    @property
    def DIM(self):
        return self._code("\033[2m")

    @property
    def RED(self):
        return self._code("\033[31m")

    @property
    def GREEN(self):
        return self._code("\033[32m")

    @property
    def YELLOW(self):
        return self._code("\033[33m")

    @property
    def BLUE(self):
        return self._code("\033[34m")

    @property
    def MAGENTA(self):
        return self._code("\033[35m")

    @property
    def CYAN(self):
        return self._code("\033[36m")

    @property
    def WHITE(self):
        return self._code("\033[37m")

    @property
    def BOLD_GREEN(self):
        return self._code("\033[1;32m")

    @property
    def BOLD_RED(self):
        return self._code("\033[1;31m")

    @property
    def BOLD_YELLOW(self):
        return self._code("\033[1;33m")

    @property
    def BOLD_CYAN(self):
        return self._code("\033[1;36m")

    @property
    def BOLD_MAGENTA(self):
        return self._code("\033[1;35m")


C = _Colors()

# ---------------------------------------------------------------------------
# Banner
# ---------------------------------------------------------------------------

BANNER = r"""
  ____            _           _    ___  ____
 |  _ \ _ __ ___ (_) ___  ___| |_ / _ \/ ___|
 | |_) | '__/ _ \| |/ _ \/ __| __| | | \___ \
 |  __/| | | (_) | |  __/ (__| |_| |_| |___) |
 |_|   |_|  \___// |\___|\___|\__|\___/|____/
               |__/
"""


def print_banner():
    """Print the ProjectOS banner with color."""
    print(f"{C.BOLD_CYAN}{BANNER}{C.RESET}")
    print(f"  {C.DIM}Khaeldur ProjectOS CLI v{__version__}{C.RESET}")
    print(f"  {C.DIM}One system. One truth. One direction.{C.RESET}")
    print()


# ---------------------------------------------------------------------------
# Utility Functions
# ---------------------------------------------------------------------------

def find_repo_root(start=None):
    """Walk upward from start (or cwd) looking for projectos.yaml."""
    if start is None:
        start = Path.cwd()
    current = Path(start).resolve()
    while current != current.parent:
        if (current / "projectos.yaml").exists():
            return current
        current = current.parent
    return None


def load_yaml_basic(filepath):
    """Basic YAML parser for simple key-value structures (stdlib only).

    Handles:
    - key: value pairs
    - Nested indentation
    - Quoted strings, booleans, numbers, null
    - Simple lists with '- item' syntax

    Does NOT handle: anchors, aliases, multi-line strings, flow collections.
    """
    result = {}
    stack = [(result, -1)]
    current_list = None
    current_list_key = None

    try:
        text = filepath.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return {}

    for line in text.splitlines():
        stripped = line.rstrip()
        if not stripped or stripped.lstrip().startswith("#"):
            continue

        indent = len(line) - len(line.lstrip())

        # Check for list item
        list_match = re.match(r"^(\s*)- (.+)$", stripped)
        if list_match:
            item_value = list_match.group(2).strip()
            item_value = _yaml_cast(item_value)
            if current_list is not None:
                current_list.append(item_value)
            continue
        else:
            current_list = None
            current_list_key = None

        # Pop stack to find parent at correct indent
        while len(stack) > 1 and stack[-1][1] >= indent:
            stack.pop()

        current_dict = stack[-1][0]
        if not isinstance(current_dict, dict):
            continue

        match = re.match(r"^(\s*)([\w._-]+)\s*:\s*(.*)", stripped)
        if not match:
            continue

        key = match.group(2)
        value = match.group(3).strip()

        if not value:
            new_dict = {}
            current_dict[key] = new_dict
            stack.append((new_dict, indent))
        elif value == "[]":
            current_dict[key] = []
        elif value.startswith("[") and value.endswith("]"):
            # Inline list
            inner = value[1:-1]
            items = [_yaml_cast(i.strip()) for i in inner.split(",") if i.strip()]
            current_dict[key] = items
        else:
            current_dict[key] = _yaml_cast(value)

    return result


def _yaml_cast(value):
    """Cast a YAML string value to its Python type."""
    if not value:
        return ""
    # Strip quotes
    if (value.startswith('"') and value.endswith('"')) or \
       (value.startswith("'") and value.endswith("'")):
        return value[1:-1]
    low = value.lower()
    if low == "true":
        return True
    if low == "false":
        return False
    if low in ("null", "~"):
        return None
    try:
        return int(value)
    except ValueError:
        pass
    try:
        return float(value)
    except ValueError:
        pass
    return value


def format_size(size_bytes):
    """Format file size in a human-readable way."""
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.1f} KB"
    else:
        return f"{size_bytes / (1024 * 1024):.1f} MB"


def ok(msg):
    """Print a green OK message."""
    print(f"  {C.BOLD_GREEN}[PASS]{C.RESET} {msg}")


def warn(msg):
    """Print a yellow warning message."""
    print(f"  {C.BOLD_YELLOW}[WARN]{C.RESET} {msg}")


def fail(msg):
    """Print a red failure message."""
    print(f"  {C.BOLD_RED}[FAIL]{C.RESET} {msg}")


def info(msg):
    """Print a blue info message."""
    print(f"  {C.BLUE}[INFO]{C.RESET} {msg}")


def section(title):
    """Print a section header."""
    print(f"\n{C.BOLD}{C.CYAN}=== {title} ==={C.RESET}\n")


def subsection(title):
    """Print a subsection header."""
    print(f"\n  {C.BOLD}{title}{C.RESET}")


# ---------------------------------------------------------------------------
# Exit code constants
# ---------------------------------------------------------------------------

EXIT_SUCCESS = 0
EXIT_WARNING = 1
EXIT_FAILURE = 2


# ---------------------------------------------------------------------------
# COMMAND: init
# ---------------------------------------------------------------------------

PROJECTOS_YAML_TEMPLATE = textwrap.dedent("""\
    # ============================================================
    # ProjectOS -- Project Manifest
    # ============================================================
    # Generated by: projectos init
    # Date: {date}
    # Schema: schemas/projectos.schema.json
    # ============================================================

    project:
      name: "{name}"
      slug: "{slug}"
      version: "0.1.0"
      description: "A ProjectOS-governed project."
      license: "MIT"
      visibility: "private"
      repository: ""

    domain: "general"
    maturity: "foundation"

    stack:
      languages: []
      runtimes: []
      frameworks: []
      infrastructure: []
      ci: []

    layers:
      truth:
        enabled: true
        strictness: "advisory"
      architecture:
        enabled: true
      operations:
        enabled: false
      intelligence:
        enabled: false
      control:
        enabled: true
      business:
        enabled: false
      documentation:
        enabled: true
      security:
        enabled: true
        posture: "minimal"

    packs:
      enabled: []
      available: []

    paths:
      docs: "docs/"
      tools: "tools/"
      schemas: "schemas/"
      prompts: "prompts/"
      templates: "templates/"
      packs: "packs/"
      examples: "examples/"
      ci: ".github/workflows/"

    rules:
      singularity:
        enforce: true
        description: "All structures must align with the singular universal core."
      truth_tracking:
        enforce: true
        vocabulary:
          - WORKING
          - PARTIAL
          - STUB
          - DEAD
          - MISLEADING
          - MISSING
          - NOT VERIFIED
      feature_evidence:
        require: true
        description: "Truth claims require evidence."
      agent_permissions:
        require: false
      memory_policy:
        require: false

    intent:
      local_first: true
      service_mode: false

    singularity:
      enforce: true
      warn_on_deviation: true
      allowed_extensions: "packs"
""")

FEATURE_TRUTH_TEMPLATE = textwrap.dedent("""\
    # Feature Truth Matrix

    ## Purpose

    This document is the living truth source for what is actually implemented,
    verified, and real in the project.

    ## Status Vocabulary

    | Status | Meaning | Evidence Required |
    |---|---|---|
    | `WORKING` | Implemented, wired, tested, evidenced | Test results, demo, or verifiable output |
    | `PARTIAL` | Real but incomplete | List of what works and what does not |
    | `STUB` | Placeholder only | Acknowledgment of placeholder status |
    | `DEAD` | Disconnected, abandoned, or broken | Explanation of why it is dead |
    | `MISLEADING` | Surface suggests a capability that is not real | Gap description |
    | `MISSING` | Expected but does not exist | Acknowledgment of absence |
    | `NOT VERIFIED` | Exists but has not been verified | Marked for verification |

    ## Feature Matrix

    | Area | Feature | Status | Evidence | Owner | Last Verified |
    |---|---|---|---|---|---|
    | **Core** | projectos.yaml | WORKING | Generated by init | core | {date} |

    ---

    *Edit this file to track the real status of your project features.*
""")

RULES_TEMPLATE = textwrap.dedent("""\
    # Project Rules

    ## Universal Rules

    1. **Singularity.** One source of truth. No parallel governance structures.
    2. **Truth over optimism.** Status must reflect reality, not aspiration.
    3. **Evidence required.** WORKING status requires proof.
    4. **Explicit permissions.** Agent actions require defined boundaries.
    5. **Memory governance.** What persists, decays, and consolidates must be defined.

    ## Project-Specific Rules

    Add your project-specific rules here.
""")

ARCHITECTURE_TEMPLATE = textwrap.dedent("""\
    # Architecture

    ## Overview

    Describe the high-level architecture of this project.

    ## Components

    List the major components and their responsibilities.

    ## Data Flow

    Describe how data moves through the system.

    ## Decisions

    Record key architectural decisions and their rationale.
""")

SINGULARITY_TEMPLATE = textwrap.dedent("""\
    # Singularity

    ## Principle

    This project follows the ProjectOS singularity principle:
    one universal core, one truth model, one control philosophy.

    ## What This Means

    - All governance structures align with the singular core
    - No parallel truth vocabularies or disconnected manifests
    - Domain extensions use packs, not forks
    - One manifest (`projectos.yaml`) governs the project

    ## Enforcement

    The singularity check tool verifies adherence to this principle.
    Run: `python tools/singularity_check.py`
""")

CI_WORKFLOW_TEMPLATE = textwrap.dedent("""\
    name: ProjectOS CI

    on:
      push:
        branches: [main]
      pull_request:
        branches: [main]

    jobs:
      audit:
        name: Repository Audit
        runs-on: ubuntu-latest

        steps:
          - name: Checkout repository
            uses: actions/checkout@v4

          - name: Set up Python
            uses: actions/setup-python@v5
            with:
              python-version: "3.11"

          - name: Run ProjectOS audit
            run: python -m cli audit
""")

GITIGNORE_TEMPLATE = textwrap.dedent("""\
    # Python
    __pycache__/
    *.py[cod]
    *$py.class
    *.egg-info/
    dist/
    build/
    .eggs/

    # Virtual environments
    .venv/
    venv/
    env/

    # IDE
    .idea/
    .vscode/
    *.swp
    *.swo

    # OS
    .DS_Store
    Thumbs.db

    # ProjectOS
    *.log
""")


def cmd_init(args):
    """Initialize a new project with ProjectOS structure."""
    target_dir = Path(args.path).resolve()

    if args.verbose:
        info(f"Target directory: {target_dir}")

    # Check if already initialized
    if (target_dir / "projectos.yaml").exists() and not args.force:
        if args.json:
            print(json.dumps({
                "command": "init",
                "status": "error",
                "message": "Project already initialized. Use --force to reinitialize."
            }, indent=2))
        else:
            fail("Project already initialized (projectos.yaml exists).")
            info("Use --force to reinitialize.")
        return EXIT_FAILURE

    project_name = args.name or target_dir.name
    slug = re.sub(r"[^a-z0-9-]", "-", project_name.lower()).strip("-")
    date_str = datetime.now().strftime("%Y-%m-%d")

    # Track what we create
    created = []
    skipped = []

    def create_file(rel_path, content):
        """Create a file if it does not exist (or if --force)."""
        full_path = target_dir / rel_path
        if full_path.exists() and not args.force:
            skipped.append(rel_path)
            return
        full_path.parent.mkdir(parents=True, exist_ok=True)
        full_path.write_text(content, encoding="utf-8")
        created.append(rel_path)

    def create_dir(rel_path):
        """Create a directory if it does not exist."""
        full_path = target_dir / rel_path
        if not full_path.exists():
            full_path.mkdir(parents=True, exist_ok=True)
            created.append(rel_path + "/")

    # --- Create structure ---

    # Manifest
    create_file("projectos.yaml", PROJECTOS_YAML_TEMPLATE.format(
        date=date_str, name=project_name, slug=slug
    ))

    # Core docs
    create_file("docs/FEATURE_TRUTH_MATRIX.md",
                FEATURE_TRUTH_TEMPLATE.format(date=date_str))
    create_file("docs/RULES.md", RULES_TEMPLATE)
    create_file("docs/ARCHITECTURE.md", ARCHITECTURE_TEMPLATE)
    create_file("docs/SINGULARITY.md", SINGULARITY_TEMPLATE)

    # Directories
    for d in ["tools", "schemas", "prompts", "templates", "packs", "examples"]:
        create_dir(d)

    # CI workflow
    create_file(".github/workflows/ci.yml", CI_WORKFLOW_TEMPLATE)

    # .gitignore
    create_file(".gitignore", GITIGNORE_TEMPLATE)

    # README
    readme_content = textwrap.dedent(f"""\
        # {project_name}

        A ProjectOS-governed project.

        ## Quick Start

        ```bash
        python -m cli status    # View truth matrix status
        python -m cli audit     # Run all audit tools
        python -m cli check     # Release readiness check
        python -m cli doctor    # Health check
        ```

        ## Structure

        - `projectos.yaml` -- Project manifest
        - `docs/` -- Governance documentation
        - `tools/` -- Audit and governance tools
        - `schemas/` -- JSON schemas
        - `packs/` -- Domain extension packs

        ---

        *Governed by [Khaeldur ProjectOS](https://github.com/YOUR_ORG/khaeldur-project-os).*
    """)
    create_file("README.md", readme_content)

    # --- Report ---
    if args.json:
        print(json.dumps({
            "command": "init",
            "status": "success",
            "project_name": project_name,
            "slug": slug,
            "target_dir": str(target_dir),
            "created": created,
            "skipped": skipped,
        }, indent=2))
    else:
        section("Project Initialized")
        info(f"Project name: {C.BOLD}{project_name}{C.RESET}")
        info(f"Slug: {slug}")
        info(f"Location: {target_dir}")

        if created:
            subsection("Created:")
            for item in sorted(created):
                print(f"    {C.GREEN}+{C.RESET} {item}")

        if skipped:
            subsection("Skipped (already exist):")
            for item in sorted(skipped):
                print(f"    {C.DIM}-{C.RESET} {item}")

        print()
        info(f"Total: {len(created)} created, {len(skipped)} skipped")
        print()
        info("Next steps:")
        print(f"    1. Edit {C.BOLD}projectos.yaml{C.RESET} to configure your project")
        print(f"    2. Edit {C.BOLD}docs/FEATURE_TRUTH_MATRIX.md{C.RESET} to track features")
        print(f"    3. Run {C.BOLD}python -m cli doctor{C.RESET} to verify setup")
        print()

    return EXIT_SUCCESS


# ---------------------------------------------------------------------------
# COMMAND: audit
# ---------------------------------------------------------------------------

# Default audit tools to run. These are the core tools that every ProjectOS
# repo should have. The audit command will also discover additional .py tools.
CORE_AUDIT_TOOLS = [
    "repo_audit.py",
    "stub_scan.py",
    "secret_scan.py",
    "singularity_check.py",
]


def _run_tool(tool_path, verbose=False):
    """Run a single Python tool as a subprocess. Return (ok, stdout, stderr, returncode)."""
    try:
        result = subprocess.run(
            [sys.executable, str(tool_path)],
            capture_output=True,
            text=True,
            timeout=120,
            cwd=str(tool_path.parent.parent),  # Run from repo root
        )
        return True, result.stdout, result.stderr, result.returncode
    except subprocess.TimeoutExpired:
        return False, "", "Tool timed out after 120 seconds.", -1
    except OSError as e:
        return False, "", str(e), -1


def cmd_audit(args):
    """Run all audit tools and produce a combined report."""
    repo_root = find_repo_root()
    if repo_root is None:
        if args.json:
            print(json.dumps({
                "command": "audit",
                "status": "error",
                "message": "Not in a ProjectOS project (no projectos.yaml found)."
            }, indent=2))
        else:
            fail("Not in a ProjectOS project (no projectos.yaml found).")
        return EXIT_FAILURE

    tools_dir = repo_root / "tools"
    if not tools_dir.is_dir():
        if args.json:
            print(json.dumps({
                "command": "audit",
                "status": "error",
                "message": "tools/ directory not found."
            }, indent=2))
        else:
            fail("tools/ directory not found.")
        return EXIT_FAILURE

    # Discover tools
    available_tools = sorted(tools_dir.glob("*.py"))
    tool_names = [t.name for t in available_tools]

    # Determine which tools to run
    if args.tool:
        # Run specific tool(s)
        selected = []
        for t in args.tool:
            # Allow both "repo_audit" and "repo_audit.py"
            name = t if t.endswith(".py") else t + ".py"
            tool_path = tools_dir / name
            if tool_path.exists():
                selected.append(tool_path)
            else:
                warn(f"Tool not found: {name}")
        if not selected:
            fail("No valid tools specified.")
            return EXIT_FAILURE
    else:
        # Run core tools first, then any additional tools
        selected = []
        seen = set()
        for name in CORE_AUDIT_TOOLS:
            tool_path = tools_dir / name
            if tool_path.exists():
                selected.append(tool_path)
                seen.add(name)
        # Add remaining tools not in core list
        for tool_path in available_tools:
            if tool_path.name not in seen:
                selected.append(tool_path)
                seen.add(tool_path.name)

    if args.verbose:
        info(f"Repo root: {repo_root}")
        info(f"Tools directory: {tools_dir}")
        info(f"Available tools: {len(available_tools)}")
        info(f"Selected tools: {len(selected)}")

    # Run tools and collect results
    results = []
    total_pass = 0
    total_warn = 0
    total_fail = 0

    if not args.json:
        section("ProjectOS Audit")
        info(f"Repo: {repo_root}")
        info(f"Running {len(selected)} tool(s)...")

    for tool_path in selected:
        tool_name = tool_path.stem
        if not args.json:
            print(f"\n  {C.BOLD_CYAN}--- {tool_name} ---{C.RESET}")

        ran_ok, stdout, stderr, returncode = _run_tool(tool_path, verbose=args.verbose)

        if ran_ok and returncode == 0:
            status = "pass"
            total_pass += 1
        elif ran_ok and returncode == 1:
            status = "warning"
            total_warn += 1
        else:
            status = "fail"
            total_fail += 1

        result_entry = {
            "tool": tool_name,
            "file": str(tool_path.relative_to(repo_root)),
            "status": status,
            "returncode": returncode,
            "stdout": stdout,
            "stderr": stderr,
        }
        results.append(result_entry)

        if not args.json:
            if stdout.strip():
                # Indent tool output
                for line in stdout.strip().splitlines():
                    print(f"    {line}")
            if stderr.strip() and (args.verbose or status == "fail"):
                for line in stderr.strip().splitlines():
                    print(f"    {C.RED}{line}{C.RESET}")

            if status == "pass":
                ok(f"{tool_name} completed successfully")
            elif status == "warning":
                warn(f"{tool_name} completed with warnings")
            else:
                fail(f"{tool_name} failed (exit code {returncode})")

    # Summary
    if args.json:
        summary = {
            "command": "audit",
            "status": "pass" if total_fail == 0 and total_warn == 0
                      else ("warning" if total_fail == 0 else "fail"),
            "repo_root": str(repo_root),
            "tools_run": len(selected),
            "passed": total_pass,
            "warnings": total_warn,
            "failures": total_fail,
            "results": results,
        }
        print(json.dumps(summary, indent=2))
    else:
        section("Audit Summary")
        info(f"Tools run: {len(selected)}")
        print(f"  {C.GREEN}Passed:   {total_pass}{C.RESET}")
        if total_warn:
            print(f"  {C.YELLOW}Warnings: {total_warn}{C.RESET}")
        if total_fail:
            print(f"  {C.RED}Failures: {total_fail}{C.RESET}")

        if total_fail > 0:
            print(f"\n  {C.BOLD_RED}Overall: AUDIT FAILED{C.RESET}")
            print(f"  {total_fail} tool(s) reported failures. Review output above.")
        elif total_warn > 0:
            print(f"\n  {C.BOLD_YELLOW}Overall: AUDIT PASSED WITH WARNINGS{C.RESET}")
        else:
            print(f"\n  {C.BOLD_GREEN}Overall: AUDIT PASSED{C.RESET}")
            print(f"  All {len(selected)} tools completed successfully.")
        print()

    if total_fail > 0:
        return EXIT_FAILURE
    elif total_warn > 0:
        return EXIT_WARNING
    return EXIT_SUCCESS


# ---------------------------------------------------------------------------
# COMMAND: status
# ---------------------------------------------------------------------------

def _parse_truth_matrix(filepath):
    """Parse FEATURE_TRUTH_MATRIX.md and extract feature rows.

    Returns a list of dicts with keys: area, feature, status, evidence, owner, last_verified.
    """
    features = []
    try:
        content = filepath.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return features

    lines = content.splitlines()
    in_matrix = False
    header_found = False

    for line in lines:
        stripped = line.strip()

        # Look for the feature matrix table header
        if re.match(r"\|\s*Area\s*\|", stripped, re.IGNORECASE):
            in_matrix = True
            header_found = True
            continue

        if in_matrix:
            # Skip separator rows
            if re.match(r"\|[-\s|]+\|$", stripped):
                continue

            # Parse data rows
            if stripped.startswith("|") and stripped.endswith("|"):
                cells = [c.strip() for c in stripped.split("|")]
                # Remove empty strings from leading/trailing pipes
                cells = [c for c in cells if c]
                # We expect: area, feature, status, evidence, owner, last_verified
                if len(cells) >= 3:
                    area = cells[0].strip("* ") if len(cells) > 0 else ""
                    feature = cells[1] if len(cells) > 1 else ""
                    status = cells[2] if len(cells) > 2 else ""
                    evidence = cells[3] if len(cells) > 3 else ""
                    owner = cells[4] if len(cells) > 4 else ""
                    last_verified = cells[5] if len(cells) > 5 else ""

                    # Clean up bold markers
                    area = re.sub(r"\*\*(.+?)\*\*", r"\1", area)

                    features.append({
                        "area": area,
                        "feature": feature,
                        "status": status,
                        "evidence": evidence,
                        "owner": owner,
                        "last_verified": last_verified,
                    })
            else:
                # End of table
                if header_found and features:
                    in_matrix = False

    return features


def cmd_status(args):
    """Show project truth status from FEATURE_TRUTH_MATRIX.md."""
    repo_root = find_repo_root()
    if repo_root is None:
        if args.json:
            print(json.dumps({
                "command": "status",
                "status": "error",
                "message": "Not in a ProjectOS project."
            }, indent=2))
        else:
            fail("Not in a ProjectOS project (no projectos.yaml found).")
        return EXIT_FAILURE

    matrix_path = repo_root / "docs" / "FEATURE_TRUTH_MATRIX.md"
    if not matrix_path.exists():
        if args.json:
            print(json.dumps({
                "command": "status",
                "status": "error",
                "message": "docs/FEATURE_TRUTH_MATRIX.md not found."
            }, indent=2))
        else:
            fail("docs/FEATURE_TRUTH_MATRIX.md not found.")
            info("Run 'projectos init' to create one, or create it manually.")
        return EXIT_FAILURE

    features = _parse_truth_matrix(matrix_path)

    if not features:
        if args.json:
            print(json.dumps({
                "command": "status",
                "status": "warning",
                "message": "No features found in truth matrix.",
                "features": [],
            }, indent=2))
        else:
            warn("No features found in truth matrix.")
            info("Add feature rows to docs/FEATURE_TRUTH_MATRIX.md.")
        return EXIT_WARNING

    # Compute statistics
    status_counts = {}
    area_counts = {}
    for f in features:
        s = f["status"].upper()
        status_counts[s] = status_counts.get(s, 0) + 1
        a = f["area"] or "(unknown)"
        area_counts[a] = area_counts.get(a, 0) + 1

    # Color map for statuses
    STATUS_COLORS = {
        "WORKING": C.GREEN,
        "PARTIAL": C.YELLOW,
        "STUB": C.MAGENTA,
        "DEAD": C.RED,
        "MISLEADING": C.BOLD_RED,
        "MISSING": C.RED,
        "NOT VERIFIED": C.YELLOW,
    }

    if args.json:
        output = {
            "command": "status",
            "status": "success",
            "repo_root": str(repo_root),
            "total_features": len(features),
            "status_counts": status_counts,
            "area_counts": area_counts,
            "features": features,
        }
        print(json.dumps(output, indent=2))
    else:
        section("Project Truth Status")
        info(f"Source: {matrix_path.relative_to(repo_root)}")
        info(f"Total features: {len(features)}")

        # Status breakdown
        subsection("Status Breakdown:")
        for status_name in ["WORKING", "PARTIAL", "STUB", "DEAD", "MISLEADING",
                            "MISSING", "NOT VERIFIED"]:
            count = status_counts.get(status_name, 0)
            if count > 0 or args.verbose:
                color = STATUS_COLORS.get(status_name, C.WHITE)
                bar_len = min(count * 2, 40)
                bar = "#" * bar_len
                print(f"    {color}{status_name:15s}{C.RESET} {count:3d}  {color}{bar}{C.RESET}")

        # Show any non-standard statuses
        standard = {"WORKING", "PARTIAL", "STUB", "DEAD", "MISLEADING",
                    "MISSING", "NOT VERIFIED"}
        nonstandard = {k: v for k, v in status_counts.items() if k not in standard}
        if nonstandard:
            subsection("Non-Standard Statuses:")
            for s, count in sorted(nonstandard.items()):
                warn(f"{s}: {count}")

        # Area breakdown
        subsection("By Area:")
        for area, count in sorted(area_counts.items()):
            print(f"    {area:20s} {count}")

        # Feature table
        if args.verbose:
            subsection("All Features:")
            print(f"    {'Area':12s} {'Feature':30s} {'Status':15s} {'Last Verified':15s}")
            print(f"    {'─' * 12} {'─' * 30} {'─' * 15} {'─' * 15}")
            for f in features:
                s = f["status"].upper()
                color = STATUS_COLORS.get(s, C.WHITE)
                print(f"    {f['area']:12s} {f['feature']:30s} {color}{s:15s}{C.RESET} {f['last_verified']:15s}")

        # Health assessment
        total = len(features)
        working = status_counts.get("WORKING", 0)
        missing = status_counts.get("MISSING", 0)
        dead = status_counts.get("DEAD", 0)
        misleading = status_counts.get("MISLEADING", 0)

        subsection("Health:")
        if total > 0:
            pct = (working / total) * 100
            print(f"    Working: {working}/{total} ({pct:.0f}%)")
        if missing:
            warn(f"  {missing} feature(s) MISSING")
        if dead:
            warn(f"  {dead} feature(s) DEAD")
        if misleading:
            fail(f"  {misleading} feature(s) MISLEADING")

        print()

    if status_counts.get("MISLEADING", 0) > 0 or status_counts.get("DEAD", 0) > 0:
        return EXIT_WARNING
    return EXIT_SUCCESS


# ---------------------------------------------------------------------------
# COMMAND: check
# ---------------------------------------------------------------------------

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

MIN_TOOL_COUNT = 3
MIN_SCHEMA_COUNT = 1


def cmd_check(args):
    """Run release readiness check."""
    repo_root = find_repo_root()
    if repo_root is None:
        if args.json:
            print(json.dumps({
                "command": "check",
                "status": "error",
                "message": "Not in a ProjectOS project."
            }, indent=2))
        else:
            fail("Not in a ProjectOS project (no projectos.yaml found).")
        return EXIT_FAILURE

    checks = []
    total = 0
    passed = 0

    if not args.json:
        section("Release Readiness Check")
        info(f"Repo: {repo_root}")

    # --- Document checks ---
    if not args.json:
        subsection("Documents:")

    for doc in REQUIRED_DOCS:
        total += 1
        full_path = repo_root / doc
        if full_path.exists():
            if full_path.stat().st_size == 0:
                detail = "empty"
                check_ok = False
            else:
                detail = "ok"
                check_ok = True
        else:
            detail = "missing"
            check_ok = False

        checks.append({"name": doc, "category": "doc", "ok": check_ok, "detail": detail})
        if check_ok:
            passed += 1

        if not args.json:
            if check_ok:
                ok(f"{doc:45s} ({detail})")
            else:
                fail(f"{doc:45s} ({detail})")

    # --- Tools check ---
    if not args.json:
        subsection("Tools:")

    total += 1
    tools_dir = repo_root / "tools"
    if tools_dir.is_dir():
        py_files = list(tools_dir.glob("*.py"))
        if len(py_files) >= MIN_TOOL_COUNT:
            tools_ok = True
            tools_detail = f"{len(py_files)} tool file(s) found"
        else:
            tools_ok = False
            tools_detail = f"only {len(py_files)} .py file(s) (need >= {MIN_TOOL_COUNT})"
    else:
        tools_ok = False
        tools_detail = "tools/ directory missing"

    checks.append({"name": "tools/", "category": "tools", "ok": tools_ok, "detail": tools_detail})
    if tools_ok:
        passed += 1

    if not args.json:
        if tools_ok:
            ok(f"{'tools/ directory':45s} ({tools_detail})")
        else:
            fail(f"{'tools/ directory':45s} ({tools_detail})")

    # --- Schemas check ---
    if not args.json:
        subsection("Schemas:")

    total += 1
    schemas_dir = repo_root / "schemas"
    if schemas_dir.is_dir():
        schema_files = [f for f in schemas_dir.iterdir() if f.is_file()]
        if len(schema_files) >= MIN_SCHEMA_COUNT:
            schemas_ok = True
            schemas_detail = f"{len(schema_files)} schema file(s) found"
        else:
            schemas_ok = False
            schemas_detail = f"only {len(schema_files)} file(s) (need >= {MIN_SCHEMA_COUNT})"
    else:
        schemas_ok = False
        schemas_detail = "schemas/ directory missing"

    checks.append({"name": "schemas/", "category": "schemas", "ok": schemas_ok, "detail": schemas_detail})
    if schemas_ok:
        passed += 1

    if not args.json:
        if schemas_ok:
            ok(f"{'schemas/ directory':45s} ({schemas_detail})")
        else:
            fail(f"{'schemas/ directory':45s} ({schemas_detail})")

    # --- Manifest validation ---
    if not args.json:
        subsection("Manifest:")

    total += 1
    manifest_path = repo_root / "projectos.yaml"
    if manifest_path.exists():
        manifest = load_yaml_basic(manifest_path)
        project = manifest.get("project", {})
        has_name = bool(project.get("name"))
        has_version = bool(project.get("version"))
        if has_name and has_version:
            manifest_ok = True
            manifest_detail = f"valid (name={project.get('name')}, version={project.get('version')})"
        else:
            manifest_ok = False
            manifest_detail = "missing required fields (project.name, project.version)"
    else:
        manifest_ok = False
        manifest_detail = "projectos.yaml not found"

    checks.append({"name": "manifest", "category": "manifest", "ok": manifest_ok, "detail": manifest_detail})
    if manifest_ok:
        passed += 1

    if not args.json:
        if manifest_ok:
            ok(f"{'projectos.yaml validation':45s} ({manifest_detail})")
        else:
            fail(f"{'projectos.yaml validation':45s} ({manifest_detail})")

    # --- JSON schema validation ---
    if not args.json:
        subsection("JSON Schemas:")

    if schemas_dir.is_dir():
        for schema_file in sorted(schemas_dir.glob("*.json")):
            total += 1
            try:
                with open(schema_file, "r", encoding="utf-8") as f:
                    json.load(f)
                schema_ok = True
                schema_detail = "valid JSON"
            except (json.JSONDecodeError, OSError) as e:
                schema_ok = False
                schema_detail = str(e)

            checks.append({
                "name": str(schema_file.relative_to(repo_root)),
                "category": "schema_validation",
                "ok": schema_ok,
                "detail": schema_detail,
            })
            if schema_ok:
                passed += 1

            if not args.json:
                rel = schema_file.relative_to(repo_root)
                if schema_ok:
                    ok(f"{str(rel):45s} ({schema_detail})")
                else:
                    fail(f"{str(rel):45s} ({schema_detail})")

    # --- Verdict ---
    failed_items = [c for c in checks if not c["ok"]]

    if args.json:
        verdict = "READY" if not failed_items else (
            "NEARLY READY" if passed >= total * 0.7 else "NOT READY"
        )
        print(json.dumps({
            "command": "check",
            "status": "success",
            "repo_root": str(repo_root),
            "total_checks": total,
            "passed": passed,
            "failed": len(failed_items),
            "verdict": verdict,
            "checks": checks,
        }, indent=2))
    else:
        section("Verdict")
        info(f"Passed: {passed}/{total}")

        if not failed_items:
            print(f"\n  {C.BOLD_GREEN}Status: READY FOR RELEASE{C.RESET}")
            print(f"  All checks passed. Review manually before publishing.")
        elif passed >= total * 0.7:
            print(f"\n  {C.BOLD_YELLOW}Status: NEARLY READY{C.RESET}")
            print(f"  Address the following before release:")
            for item in failed_items:
                print(f"    {C.RED}-{C.RESET} {item['name']}: {item['detail']}")
        else:
            print(f"\n  {C.BOLD_RED}Status: NOT READY{C.RESET}")
            print(f"  Multiple checks failed:")
            for item in failed_items:
                print(f"    {C.RED}-{C.RESET} {item['name']}: {item['detail']}")
        print()

    if len(failed_items) > 0:
        if passed >= total * 0.7:
            return EXIT_WARNING
        return EXIT_FAILURE
    return EXIT_SUCCESS


# ---------------------------------------------------------------------------
# COMMAND: verify
# ---------------------------------------------------------------------------

def cmd_verify(args):
    """Verify project structure matches manifest."""
    repo_root = find_repo_root()
    if repo_root is None:
        if args.json:
            print(json.dumps({
                "command": "verify",
                "status": "error",
                "message": "Not in a ProjectOS project."
            }, indent=2))
        else:
            fail("Not in a ProjectOS project (no projectos.yaml found).")
        return EXIT_FAILURE

    manifest_path = repo_root / "projectos.yaml"
    manifest = load_yaml_basic(manifest_path)

    issues = []
    verifications = []

    if not args.json:
        section("Structure Verification")
        info(f"Repo: {repo_root}")
        info(f"Manifest: {manifest_path.relative_to(repo_root)}")

    # --- Verify paths from manifest ---
    if not args.json:
        subsection("Manifest Paths:")

    paths = manifest.get("paths", {})
    if isinstance(paths, dict):
        for path_name, path_value in sorted(paths.items()):
            if isinstance(path_value, str):
                full_path = repo_root / path_value
                exists = full_path.exists()
                entry = {
                    "check": f"paths.{path_name}",
                    "expected": path_value,
                    "exists": exists,
                }
                verifications.append(entry)

                if not args.json:
                    if exists:
                        ok(f"{path_name:20s} -> {path_value}")
                    else:
                        fail(f"{path_name:20s} -> {path_value} (NOT FOUND)")
                        issues.append(f"Path '{path_name}' ({path_value}) does not exist")

    # --- Verify layers are coherent ---
    if not args.json:
        subsection("Layers:")

    layers = manifest.get("layers", {})
    if isinstance(layers, dict):
        for layer_name, layer_config in sorted(layers.items()):
            enabled = False
            if isinstance(layer_config, dict):
                enabled = layer_config.get("enabled", False)
            elif isinstance(layer_config, bool):
                enabled = layer_config

            status_str = "enabled" if enabled else "disabled"
            entry = {
                "check": f"layers.{layer_name}",
                "enabled": enabled,
            }
            verifications.append(entry)

            if not args.json:
                if enabled:
                    ok(f"{layer_name:20s} {C.GREEN}{status_str}{C.RESET}")
                else:
                    print(f"  {C.DIM}[----]{C.RESET} {layer_name:20s} {C.DIM}{status_str}{C.RESET}")

    # --- Verify packs ---
    if not args.json:
        subsection("Packs:")

    packs = manifest.get("packs", {})
    if isinstance(packs, dict):
        available = packs.get("available", [])
        if isinstance(available, list):
            for pack_name in sorted(available):
                pack_dir = repo_root / "packs" / pack_name
                exists = pack_dir.is_dir()
                entry = {
                    "check": f"packs.{pack_name}",
                    "exists": exists,
                }
                verifications.append(entry)

                if not args.json:
                    if exists:
                        ok(f"{pack_name}")
                    else:
                        warn(f"{pack_name} (directory not found)")
                        issues.append(f"Pack '{pack_name}' declared in manifest but directory missing")

    # --- Verify rules ---
    if not args.json:
        subsection("Rules:")

    rules = manifest.get("rules", {})
    if isinstance(rules, dict):
        for rule_name, rule_config in sorted(rules.items()):
            enforced = False
            if isinstance(rule_config, dict):
                enforced = rule_config.get("enforce", False) or rule_config.get("require", False)

            entry = {
                "check": f"rules.{rule_name}",
                "enforced": enforced,
            }
            verifications.append(entry)

            if not args.json:
                if enforced:
                    ok(f"{rule_name:30s} {C.GREEN}enforced{C.RESET}")
                else:
                    print(f"  {C.DIM}[----]{C.RESET} {rule_name:30s} {C.DIM}not enforced{C.RESET}")

    # --- Verify singularity ---
    if not args.json:
        subsection("Singularity:")

    singularity = manifest.get("singularity", {})
    if isinstance(singularity, dict):
        enforced = singularity.get("enforce", False)
        if not args.json:
            if enforced:
                ok("Singularity enforcement: ON")
            else:
                warn("Singularity enforcement: OFF")
                issues.append("Singularity enforcement is disabled")

    # --- File integrity quick check ---
    if not args.json:
        subsection("File Integrity (quick):")

    tracked_extensions = {".py", ".yaml", ".yml", ".json", ".md"}
    skip_dirs = {".git", "__pycache__", "node_modules", ".venv", "venv"}
    file_count = 0
    total_size = 0
    for dirpath, dirnames, filenames in os.walk(repo_root):
        dirnames[:] = [d for d in dirnames if d not in skip_dirs]
        for fname in filenames:
            if Path(fname).suffix.lower() in tracked_extensions:
                file_count += 1
                try:
                    total_size += (Path(dirpath) / fname).stat().st_size
                except OSError:
                    pass

    if not args.json:
        info(f"Tracked files: {file_count}")
        info(f"Total size: {format_size(total_size)}")

    # --- Summary ---
    if args.json:
        print(json.dumps({
            "command": "verify",
            "status": "pass" if not issues else "warning",
            "repo_root": str(repo_root),
            "issues": issues,
            "verifications": verifications,
            "file_count": file_count,
            "total_size": total_size,
        }, indent=2))
    else:
        section("Verification Summary")
        if issues:
            print(f"  {C.BOLD_YELLOW}Issues found: {len(issues)}{C.RESET}")
            for issue in issues:
                warn(issue)
        else:
            print(f"  {C.BOLD_GREEN}Structure verified. No issues found.{C.RESET}")
        print()

    return EXIT_WARNING if issues else EXIT_SUCCESS


# ---------------------------------------------------------------------------
# COMMAND: doctor
# ---------------------------------------------------------------------------

def cmd_doctor(args):
    """Health check of the ProjectOS installation."""
    repo_root = find_repo_root()

    checks = []
    warnings_list = []
    errors_list = []

    def add_check(name, ok_val, detail=""):
        checks.append({"name": name, "ok": ok_val, "detail": detail})
        if not ok_val:
            if "missing" in detail.lower() or "not found" in detail.lower():
                errors_list.append(f"{name}: {detail}")
            else:
                warnings_list.append(f"{name}: {detail}")

    if not args.json:
        section("ProjectOS Doctor")

    # --- Python version ---
    py_version = sys.version.split()[0]
    py_major, py_minor = sys.version_info[:2]
    py_ok = py_major >= 3 and py_minor >= 8
    add_check("Python version", py_ok,
              f"{py_version} ({'ok' if py_ok else 'need 3.8+'})")

    if not args.json:
        subsection("Environment:")
        if py_ok:
            ok(f"Python {py_version}")
        else:
            fail(f"Python {py_version} (need 3.8+)")

    # --- Git ---
    try:
        git_result = subprocess.run(
            ["git", "--version"], capture_output=True, text=True, timeout=10
        )
        git_ok = git_result.returncode == 0
        git_version = git_result.stdout.strip() if git_ok else "not found"
    except (OSError, subprocess.TimeoutExpired):
        git_ok = False
        git_version = "not found"

    add_check("Git", git_ok, git_version)
    if not args.json:
        if git_ok:
            ok(f"Git: {git_version}")
        else:
            warn("Git: not found (recommended)")

    # --- Repo root ---
    if not args.json:
        subsection("Project:")

    repo_found = repo_root is not None
    add_check("ProjectOS repo", repo_found,
              str(repo_root) if repo_found else "no projectos.yaml found")

    if not args.json:
        if repo_found:
            ok(f"Repo root: {repo_root}")
        else:
            fail("No ProjectOS project found (no projectos.yaml in path)")

    if not repo_found:
        # Can still do some checks without a repo
        if args.json:
            print(json.dumps({
                "command": "doctor",
                "status": "fail",
                "checks": checks,
                "errors": errors_list,
                "warnings": warnings_list,
            }, indent=2))
        else:
            section("Doctor Summary")
            fail("No ProjectOS project found. Run 'projectos init' to create one.")
            print()
        return EXIT_FAILURE

    # --- Manifest ---
    manifest_path = repo_root / "projectos.yaml"
    manifest = load_yaml_basic(manifest_path)
    project_info = manifest.get("project", {})
    project_name = project_info.get("name", "(unknown)")
    project_version = project_info.get("version", "(unknown)")
    manifest_valid = bool(project_info.get("name"))
    add_check("Manifest", manifest_valid,
              f"{project_name} v{project_version}" if manifest_valid else "invalid manifest")

    if not args.json:
        if manifest_valid:
            ok(f"Manifest: {project_name} v{project_version}")
        else:
            fail("Manifest: invalid or missing project.name")

    # --- Core directories ---
    if not args.json:
        subsection("Directories:")

    core_dirs = ["docs", "tools", "schemas"]
    optional_dirs = ["packs", "prompts", "templates", "examples"]

    for d in core_dirs:
        exists = (repo_root / d).is_dir()
        add_check(f"Directory: {d}/", exists,
                  "present" if exists else "MISSING (required)")
        if not args.json:
            if exists:
                file_count = sum(1 for f in (repo_root / d).rglob("*") if f.is_file())
                ok(f"{d + '/':20s} ({file_count} files)")
            else:
                fail(f"{d + '/':20s} MISSING (required)")

    for d in optional_dirs:
        exists = (repo_root / d).is_dir()
        add_check(f"Directory: {d}/", exists,
                  "present" if exists else "not found (optional)")
        if not args.json:
            if exists:
                file_count = sum(1 for f in (repo_root / d).rglob("*") if f.is_file())
                ok(f"{d + '/':20s} ({file_count} files)")
            else:
                print(f"  {C.DIM}[----]{C.RESET} {d + '/':20s} {C.DIM}not found (optional){C.RESET}")

    # --- Core docs ---
    if not args.json:
        subsection("Core Documents:")

    core_docs = [
        "docs/ARCHITECTURE.md",
        "docs/SINGULARITY.md",
        "docs/FEATURE_TRUTH_MATRIX.md",
        "docs/RULES.md",
        "docs/SECURITY_ARCHITECTURE.md",
    ]
    for doc in core_docs:
        exists = (repo_root / doc).exists()
        add_check(f"Doc: {doc}", exists,
                  "present" if exists else "MISSING")
        if not args.json:
            if exists:
                ok(doc)
            else:
                fail(f"{doc} MISSING")

    # --- Tools ---
    if not args.json:
        subsection("Tools:")

    tools_dir = repo_root / "tools"
    if tools_dir.is_dir():
        tool_files = sorted(tools_dir.glob("*.py"))
        tool_syntax_ok = 0
        tool_syntax_fail = 0

        for tool_file in tool_files:
            try:
                # Check syntax by compiling
                source = tool_file.read_text(encoding="utf-8")
                compile(source, str(tool_file), "exec")
                tool_syntax_ok += 1
                if args.verbose and not args.json:
                    ok(f"{tool_file.name:30s} syntax ok")
            except SyntaxError as e:
                tool_syntax_fail += 1
                add_check(f"Tool syntax: {tool_file.name}", False, str(e))
                if not args.json:
                    fail(f"{tool_file.name:30s} syntax error: {e}")

        add_check("Tool files", len(tool_files) >= MIN_TOOL_COUNT,
                  f"{len(tool_files)} tools, {tool_syntax_ok} valid syntax")

        if not args.json and not args.verbose:
            ok(f"{len(tool_files)} tools found, {tool_syntax_ok} pass syntax check")
            if tool_syntax_fail:
                fail(f"{tool_syntax_fail} tool(s) have syntax errors")
    else:
        add_check("Tool files", False, "tools/ directory not found")

    # --- CI ---
    if not args.json:
        subsection("CI/CD:")

    ci_path = repo_root / ".github" / "workflows"
    if ci_path.is_dir():
        ci_files = list(ci_path.glob("*.yml")) + list(ci_path.glob("*.yaml"))
        ci_ok = len(ci_files) > 0
        add_check("CI workflows", ci_ok,
                  f"{len(ci_files)} workflow file(s)" if ci_ok else "no workflows found")
        if not args.json:
            if ci_ok:
                for cf in ci_files:
                    ok(f"{cf.relative_to(repo_root)}")
            else:
                warn("No CI workflow files found")
    else:
        add_check("CI workflows", False, ".github/workflows/ not found")
        if not args.json:
            warn(".github/workflows/ not found")

    # --- Summary ---
    total_checks = len(checks)
    passed_checks = sum(1 for c in checks if c["ok"])
    failed_checks = total_checks - passed_checks

    if args.json:
        overall = "healthy" if failed_checks == 0 else (
            "degraded" if failed_checks <= 3 else "unhealthy"
        )
        print(json.dumps({
            "command": "doctor",
            "status": overall,
            "repo_root": str(repo_root),
            "project_name": project_name,
            "project_version": project_version,
            "total_checks": total_checks,
            "passed": passed_checks,
            "failed": failed_checks,
            "errors": errors_list,
            "warnings": warnings_list,
            "checks": checks,
        }, indent=2))
    else:
        section("Doctor Summary")
        info(f"Checks: {passed_checks}/{total_checks} passed")

        if failed_checks == 0:
            print(f"\n  {C.BOLD_GREEN}ProjectOS installation: HEALTHY{C.RESET}")
            print(f"  All systems operational.")
        elif failed_checks <= 3:
            print(f"\n  {C.BOLD_YELLOW}ProjectOS installation: DEGRADED{C.RESET}")
            print(f"  {failed_checks} issue(s) found:")
            for issue in errors_list + warnings_list:
                warn(issue)
        else:
            print(f"\n  {C.BOLD_RED}ProjectOS installation: UNHEALTHY{C.RESET}")
            print(f"  {failed_checks} issue(s) found:")
            for issue in errors_list:
                fail(issue)
            for issue in warnings_list:
                warn(issue)
        print()

    if errors_list:
        return EXIT_FAILURE
    elif warnings_list:
        return EXIT_WARNING
    return EXIT_SUCCESS


# ---------------------------------------------------------------------------
# Argument Parser
# ---------------------------------------------------------------------------

def build_parser():
    """Build the argparse parser with all subcommands."""
    parser = argparse.ArgumentParser(
        prog="projectos",
        description="Khaeldur ProjectOS CLI -- governance, truth, and control for your project.",
        epilog="Run 'projectos <command> --help' for command-specific help.",
    )
    parser.add_argument(
        "--version", action="version",
        version=f"%(prog)s {__version__}",
    )
    parser.add_argument(
        "--no-banner", action="store_true",
        help="Suppress the banner header.",
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # --- init ---
    init_parser = subparsers.add_parser(
        "init",
        help="Initialize a new project with ProjectOS structure.",
        description="Creates a minimal ProjectOS structure with manifest, docs, and CI workflow.",
    )
    init_parser.add_argument(
        "path", nargs="?", default=".",
        help="Target directory (default: current directory).",
    )
    init_parser.add_argument(
        "--name", "-n", type=str, default=None,
        help="Project name (default: directory name).",
    )
    init_parser.add_argument(
        "--force", "-f", action="store_true",
        help="Overwrite existing files.",
    )
    init_parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output.")
    init_parser.add_argument("--json", action="store_true", help="Output as JSON.")

    # --- audit ---
    audit_parser = subparsers.add_parser(
        "audit",
        help="Run all audit tools and produce a combined report.",
        description="Discovers and runs tools from the tools/ directory, aggregating results.",
    )
    audit_parser.add_argument(
        "--tool", "-t", action="append",
        help="Run specific tool(s) only. Can be specified multiple times.",
    )
    audit_parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output.")
    audit_parser.add_argument("--json", action="store_true", help="Output as JSON.")

    # --- status ---
    status_parser = subparsers.add_parser(
        "status",
        help="Show project truth status from FEATURE_TRUTH_MATRIX.md.",
        description="Parses the truth matrix and shows a summary of feature statuses.",
    )
    status_parser.add_argument("--verbose", "-v", action="store_true", help="Show all features.")
    status_parser.add_argument("--json", action="store_true", help="Output as JSON.")

    # --- check ---
    check_parser = subparsers.add_parser(
        "check",
        help="Run release readiness check.",
        description="Verifies that all required docs, tools, schemas, and manifest are in order.",
    )
    check_parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output.")
    check_parser.add_argument("--json", action="store_true", help="Output as JSON.")

    # --- verify ---
    verify_parser = subparsers.add_parser(
        "verify",
        help="Verify project structure matches manifest.",
        description="Checks that all paths, layers, packs, and rules in projectos.yaml are consistent.",
    )
    verify_parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output.")
    verify_parser.add_argument("--json", action="store_true", help="Output as JSON.")

    # --- doctor ---
    doctor_parser = subparsers.add_parser(
        "doctor",
        help="Health check of the ProjectOS installation.",
        description="Checks Python version, git, project structure, tool syntax, and CI setup.",
    )
    doctor_parser.add_argument("--verbose", "-v", action="store_true", help="Show per-tool details.")
    doctor_parser.add_argument("--json", action="store_true", help="Output as JSON.")

    return parser


# ---------------------------------------------------------------------------
# Main Entry Point
# ---------------------------------------------------------------------------

COMMAND_MAP = {
    "init": cmd_init,
    "audit": cmd_audit,
    "status": cmd_status,
    "check": cmd_check,
    "verify": cmd_verify,
    "doctor": cmd_doctor,
}


def main(argv=None):
    """Main entry point for the CLI."""
    parser = build_parser()
    args = parser.parse_args(argv)

    if not args.command:
        print_banner()
        parser.print_help()
        return EXIT_SUCCESS

    # Print banner unless suppressed or JSON output
    show_banner = not getattr(args, "no_banner", False) and not getattr(args, "json", False)
    if show_banner:
        print_banner()

    handler = COMMAND_MAP.get(args.command)
    if handler is None:
        parser.print_help()
        return EXIT_FAILURE

    try:
        return handler(args)
    except KeyboardInterrupt:
        print(f"\n{C.YELLOW}Interrupted.{C.RESET}")
        return EXIT_FAILURE
    except Exception as e:
        if getattr(args, "json", False):
            print(json.dumps({
                "command": args.command,
                "status": "error",
                "message": str(e),
            }, indent=2))
        else:
            fail(f"Unexpected error: {e}")
            if getattr(args, "verbose", False):
                import traceback
                traceback.print_exc()
        return EXIT_FAILURE


if __name__ == "__main__":
    sys.exit(main())
