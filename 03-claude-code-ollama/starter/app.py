#!/usr/bin/env python3
"""Count recognized log levels from stdin and print JSON."""

import json
import sys


LEVELS = ("DEBUG", "INFO", "WARN", "ERROR")


def summarize(lines):
    """Count exact uppercase levels."""
    counts = {level: 0 for level in LEVELS}
    for line in lines:
        fields = line.split()
        if not fields:
            continue
        level = fields[0]
        if level in counts:
            counts[level] += 1
    return counts


def main():
    print(json.dumps(summarize(sys.stdin), separators=(",", ":")))


if __name__ == "__main__":
    main()
