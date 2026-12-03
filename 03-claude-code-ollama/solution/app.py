#!/usr/bin/env python3
"""Count recognized log levels from stdin and print JSON."""

import json
import sys


LEVELS = ("DEBUG", "INFO", "WARN", "ERROR")


def summarize(lines):
    """Count log levels, handling WARNING as WARN alias and case-insensitively."""
    counts = {level: 0 for level in LEVELS}
    for line in lines:
        fields = line.split()
        if not fields:
            continue
        level = fields[0]
        # Handle WARNING as WARN alias, case-insensitive
        if level.upper() == "WARNING":
            level = "WARN"
        else:
            level = level.upper()
        if level in counts:
            counts[level] += 1
    return counts


def main():
    print(json.dumps(summarize(sys.stdin), separators=(",", ":")))


if __name__ == "__main__":
    main()
