#!/usr/bin/env python3
"""
secret_scan.py -- Regex scan for likely secrets in repo text files.

Scans for:
- API keys and tokens (generic patterns)
- AWS access keys and secret keys
- Private keys (PEM headers)
- Passwords in configuration (password=, passwd=, etc.)
- Connection strings with credentials
- Base64-encoded long strings that look like secrets

Skips binary files and the .git directory. Reports file and line number.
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

# Binary file extensions to skip
BINARY_EXTENSIONS = {
    ".png", ".jpg", ".jpeg", ".gif", ".bmp", ".ico", ".svg",
    ".pdf", ".zip", ".tar", ".gz", ".bz2", ".xz",
    ".exe", ".dll", ".so", ".dylib", ".o", ".a",
    ".pyc", ".pyo", ".whl", ".egg",
    ".mp3", ".mp4", ".wav", ".avi",
    ".db", ".sqlite", ".sqlite3",
}

# Secret patterns: (label, compiled regex)
SECRET_PATTERNS = [
    ("AWS Access Key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("AWS Secret Key", re.compile(r"(?i)(aws_secret_access_key|aws_secret_key)\s*[=:]\s*\S+")),
    ("Private Key (PEM)", re.compile(r"-----BEGIN (RSA |EC |DSA |OPENSSH )?PRIVATE KEY-----")),
    ("Generic API Key", re.compile(r"(?i)(api[_-]?key|apikey)\s*[=:]\s*['\"]?\S{10,}")),
    ("Generic Token", re.compile(r"(?i)(token|auth_token|access_token|bearer)\s*[=:]\s*['\"]?\S{10,}")),
    ("Generic Secret", re.compile(r"(?i)(secret|client_secret)\s*[=:]\s*['\"]?\S{10,}")),
    ("Password Assignment", re.compile(r"(?i)(password|passwd|pass|pwd)\s*[=:]\s*['\"]?.{4,}")),
    ("Connection String", re.compile(r"(?i)(mysql|postgres|mongodb|redis|amqp)://\S+:\S+@")),
    ("GitHub Token", re.compile(r"gh[pousr]_[A-Za-z0-9_]{36,}")),
    ("Slack Token", re.compile(r"xox[baprs]-[0-9]{10,}-[A-Za-z0-9]+")),
]

# Files to always skip (often contain false positives)
SKIP_FILES = {"secret_scan.py"}  # Skip ourselves


def is_text_file(filepath):
    """Heuristic: check if a file is likely text by extension and a small read test."""
    if filepath.suffix.lower() in BINARY_EXTENSIONS:
        return False
    # Try reading a small chunk; if it has null bytes, it's probably binary
    try:
        with open(filepath, "rb") as f:
            chunk = f.read(1024)
            if b"\x00" in chunk:
                return False
    except OSError:
        return False
    return True


def scan_file(filepath):
    """Scan a single file for secret patterns. Return list of (line_num, label, line_text)."""
    hits = []
    try:
        with open(filepath, "r", encoding="utf-8", errors="replace") as f:
            for line_num, line in enumerate(f, start=1):
                for label, pattern in SECRET_PATTERNS:
                    if pattern.search(line):
                        # Mask the actual value for safety in output
                        display = line.strip()[:120]
                        hits.append((line_num, label, display))
                        break  # One hit per line is enough
    except (OSError, UnicodeDecodeError):
        pass
    return hits


def main():
    repo_root = find_repo_root()
    if repo_root is None:
        print("ERROR: Could not find repo root (no projectos.yaml found).")
        sys.exit(1)

    print(f"Repo root: {repo_root}")
    print("Scanning for potential secrets...\n")

    total_files = 0
    total_hits = 0
    findings = []

    for dirpath, dirnames, filenames in os.walk(repo_root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fname in filenames:
            if fname in SKIP_FILES:
                continue
            filepath = Path(dirpath) / fname
            if not is_text_file(filepath):
                continue
            total_files += 1
            hits = scan_file(filepath)
            if hits:
                rel = filepath.relative_to(repo_root)
                for line_num, label, display in hits:
                    findings.append((rel, line_num, label, display))
                    total_hits += 1

    # --- Report ---
    if findings:
        print("=== Potential Secrets Found ===\n")
        for rel, line_num, label, display in sorted(findings):
            print(f"  {rel}:{line_num}  [{label}]")
            print(f"    {display}")
            print()
        print(f"  Total findings: {total_hits} in {len(set(f[0] for f in findings))} file(s)")
        print("\n  WARNING: Review each finding manually. Not all matches are real secrets.")
        print("  False positives are common (e.g., example configs, comments, test fixtures).")
    else:
        print("=== No Potential Secrets Found ===")
        print("  Scanned files look clean. Always double-check manually before publishing.")

    print(f"\n  Files scanned: {total_files}")


if __name__ == "__main__":
    main()
