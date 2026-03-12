#!/usr/bin/env python3
"""
Entry point for running ProjectOS CLI as a module.

Usage:
    python -m cli <command> [options]

This enables running the CLI from the project root directory:
    cd khaeldur-project-os
    python -m cli audit
    python -m cli status
    python -m cli doctor
"""

import sys

from cli.projectos_cli import main

sys.exit(main())
