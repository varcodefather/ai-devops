#!/usr/bin/env python3
"""Run focused project tests after matching Claude Code tool calls."""

import json
import subprocess
import sys
from pathlib import Path


PROJECT = Path(__file__).resolve().parent
DEFAULT_TEST_COMMAND = [sys.executable, "-m", "unittest", "-v"]


def matching_project_edit(payload: dict) -> bool:
    if payload.get("tool_name") not in {"Edit", "Write"}:
        return False
    file_path = payload.get("tool_input", {}).get("file_path")
    if not isinstance(file_path, str) or not file_path:
        return False
    try:
        Path(file_path).resolve().relative_to(PROJECT)
    except (ValueError, OSError):
        return False
    return True


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except (json.JSONDecodeError, UnicodeDecodeError):
        print("Test hook: could not read Claude Code tool input as JSON.", file=sys.stderr)
        return 1

    if not isinstance(payload, dict) or not matching_project_edit(payload):
        return 0

    result = subprocess.run(
        DEFAULT_TEST_COMMAND,
        cwd=PROJECT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    if result.returncode == 0:
        print("Focused tests passed.")
        return 0

    print("Focused tests failed after this file edit. Review failures and fix the change:", file=sys.stderr)
    print(result.stdout.rstrip(), file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
