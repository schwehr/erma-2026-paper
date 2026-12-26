#!/usr/bin/env python3
"""Verify bidirectional citations and claim-register anchors across Quarto files."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

CITEKEY_RE = re.compile(r"(?<![A-Za-z0-9_\\])@([A-Za-z0-9][A-Za-z0-9_:-]*)")
BIB_ENTRY_RE = re.compile(r"@\w+\s*\{\s*([^,\s]+)\s*,", re.MULTILINE)
CLAIM_ANCHOR_RE = re.compile(r"<!--\s*claim:(C-\d+)\s*-->")
QUARTO_PREFIXES = ("fig-", "tbl-", "sec-", "eq-", "lst-", "thm-", "lem-", "cor-")


def extract_bib_keys(bib_path: Path) -> set[str]:
    if not bib_path.exists():
        return set()
    return set(BIB_ENTRY_RE.findall(bib_path.read_text(encoding="utf-8")))


def extract_citations(qmd_paths: list[Path]) -> set[str]:
    keys: set[str] = set()
    for p in qmd_paths:
        text = p.read_text(encoding="utf-8")
        # Strip HTML comments and fenced code blocks before scanning
        text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
        text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
        # Strip YAML header if present
        if text.startswith("---"):
            parts = text.split("---", 2)
            if len(parts) == 3:
                text = parts[2]
        for m in CITEKEY_RE.finditer(text):
            key = m.group(1)
            if key.startswith(QUARTO_PREFIXES):
                continue
            # Ignore email-like suffixes or common non-citation tokens
            if key in {"coordinator", "all"}:
                continue
            keys.add(key)
    return keys


def extract_claim_anchors(qmd_paths: list[Path]) -> list[tuple[Path, str]]:
    anchors: list[tuple[Path, str]] = []
    for p in qmd_paths:
        text = p.read_text(encoding="utf-8")
        for m in CLAIM_ANCHOR_RE.finditer(text):
            anchors.append((p, m.group(1)))
    return anchors


def load_claims(register_path: Path) -> dict[str, dict]:
    claims: dict[str, dict] = {}
    if not register_path.exists():
        return claims
    for idx, line in enumerate(register_path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        obj = json.loads(line)
        cid = obj["claim_id"]
        if cid in claims:
            raise ValueError(f"Duplicate claim_id {cid} at line {idx}")
        claims[cid] = obj
    return claims


def main() -> int:
    root = Path(".")
    bib_path = root / "references.bib"
    register_path = root / "research" / "claim_register.jsonl"
    qmd_paths = [root / "erma-2026.qmd"] + sorted((root / "sections").glob("_*.qmd"))
    qmd_paths = [p for p in qmd_paths if p.exists()]

    bib_keys = extract_bib_keys(bib_path)
    cited_keys = extract_citations(qmd_paths)

    errors: list[str] = []
    missing_from_bib = sorted(cited_keys - bib_keys)
    unused_in_bib = sorted(bib_keys - cited_keys)

    if missing_from_bib:
        errors.append(f"Cited keys missing from references.bib: {missing_from_bib}")
    if unused_in_bib:
        errors.append(f"Unused keys in references.bib: {unused_in_bib}")

    claims = load_claims(register_path)
    anchors = extract_claim_anchors(qmd_paths)
    if register_path.exists():
        for path, cid in anchors:
            if cid not in claims:
                errors.append(f"Missing claim_id {cid} referenced in {path}")
            else:
                rec = claims[cid]
                tier = rec.get("evidence_tier", "")
                if "Unverified" in tier and not rec.get("is_gap_statement", False):
                    errors.append(
                        f"Claim {cid} in {path} has tier {tier!r} without is_gap_statement=true"
                    )
        if not anchors and len(claims) > 0:
            errors.append("claim_register.jsonl exists but no <!-- claim:C-NNN --> anchors found in sections.")
    elif anchors:
        errors.append("Claim anchors exist in manuscript but research/claim_register.jsonl is missing.")

    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    print(
        f"OK: {len(cited_keys)} cited bibkeys match {len(bib_keys)} entries in references.bib; "
        f"{len(anchors)} claim anchors verified against {len(claims)} registered claims."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
