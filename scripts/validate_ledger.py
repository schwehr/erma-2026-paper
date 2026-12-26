#!/usr/bin/env python3
"""Validate strict JSONL format and schema for LEDGER.md."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REQUIRED_KEYS = {
    "seq",
    "ts",
    "stage",
    "type",
    "actor",
    "summary",
    "parent_commit",
    "issue_ids",
    "details",
}
ALLOWED_TYPES = {
    "prompt",
    "decision",
    "research",
    "review",
    "revision",
    "verification",
    "commit",
}
UTC_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")


def validate_ledger(path: Path) -> int:
    """Validate every line of a strict JSONL ledger file."""
    if not path.exists():
        print(f"ERROR: {path} does not exist", file=sys.stderr)
        return 1

    raw = path.read_text(encoding="utf-8")
    if not raw.strip():
        print(f"ERROR: {path} is empty", file=sys.stderr)
        return 1

    lines = raw.splitlines()
    prev_seq = 0
    for idx, line in enumerate(lines, start=1):
        if not line.strip():
            print(f"ERROR: Blank line at line {idx}", file=sys.stderr)
            return 1
        try:
            obj = json.loads(line)
        except json.JSONDecodeError as exc:
            print(f"ERROR: Invalid JSON at line {idx}: {exc}", file=sys.stderr)
            return 1

        if not isinstance(obj, dict):
            print(f"ERROR: Line {idx} is not a JSON object", file=sys.stderr)
            return 1

        missing = REQUIRED_KEYS - set(obj.keys())
        if missing:
            print(
                f"ERROR: Line {idx} missing keys: {sorted(missing)}",
                file=sys.stderr,
            )
            return 1

        seq = obj["seq"]
        if not isinstance(seq, int) or seq != prev_seq + 1:
            print(
                f"ERROR: Line {idx} seq={seq!r}, expected {prev_seq + 1}",
                file=sys.stderr,
            )
            return 1
        prev_seq = seq

        ts = obj["ts"]
        if not isinstance(ts, str) or not UTC_RE.match(ts):
            print(
                f"ERROR: Line {idx} invalid UTC timestamp: {ts!r}",
                file=sys.stderr,
            )
            return 1

        entry_type = obj["type"]
        if entry_type not in ALLOWED_TYPES:
            print(
                f"ERROR: Line {idx} invalid type: {entry_type!r}",
                file=sys.stderr,
            )
            return 1

        if not isinstance(obj["issue_ids"], list):
            print(
                f"ERROR: Line {idx} issue_ids must be a list",
                file=sys.stderr,
            )
            return 1

        if not isinstance(obj["details"], dict):
            print(
                f"ERROR: Line {idx} details must be an object",
                file=sys.stderr,
            )
            return 1

    print(f"OK: {path} validated ({len(lines)} JSONL records).")
    return 0


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("LEDGER.md")
    sys.exit(validate_ledger(target))
