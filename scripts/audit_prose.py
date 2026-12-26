#!/usr/bin/env python3
"""Deterministic prose linter for paper-writing-style rules on Markdown files."""

from __future__ import annotations

import re
import sys
from pathlib import Path

RULES: list[tuple[str, str, re.Pattern[str]]] = [
    (
        "NEGATION_FOIL",
        "Negation foil ('not just/only/merely ... but')",
        re.compile(r"\bnot\s+(?:just|only|merely|simply)\b[^.\n]{0,120}\bbut\b", re.IGNORECASE),
    ),
    (
        "NEGATION_SEMICOLON",
        "Negation semicolon ('does not ...; it ...')",
        re.compile(r"\b(?:does|do|did|is|are|was|were)\s+not\b[^;\n]{0,100};", re.IGNORECASE),
    ),
    (
        "TRAILING_PARTICIPLE",
        "Trailing participial editorializing (', highlighting/underscoring/...')",
        re.compile(
            r",\s+(?:highlighting|underscoring|demonstrating|confirming|establishing|paving the way|showcasing|illustrating|reflecting|signaling)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "PUFFERY_VOCAB",
        "RLHF promotional / giveaway vocabulary",
        re.compile(
            r"\b(?:delve|delves|delving|underscore|underscores|underscoring|showcase|showcases|showcasing|"
            r"foster|fosters|fostering|harness|harnesses|harnessing|illuminate|bolster|revolutionize|"
            r"unleash|unravel|tapestry|realm|testament|interplay|beacon|cornerstone|catalyst|plethora|"
            r"myriad|synergy|bedrock|pivotal|intricate|meticulous|commendable|multifaceted|nuanced|"
            r"groundbreaking|transformative|vibrant|paramount|utilize|utilizes|utilized|utilizing|"
            r"leverage|leverages|leveraged|leveraging|facilitate|facilitates|facilitated|facilitating|boast|boasts)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "THROAT_CLEARING",
        "Announced importance / formulaic transition opener",
        re.compile(
            r"(?:^|\.\s+)(?:It is worth noting that\b|The key insight is\b|What is new here is\b|"
            r"It is important to remember\b|(?:Crucially|Notably|Moreover|Furthermore|Consequently|"
            r"Nonetheless|In summary|In conclusion|Taken together)(?:,|\b))",
            re.IGNORECASE | re.MULTILINE,
        ),
    ),
    (
        "DOUBLE_EMDASH",
        "Double em-dash appositive interruption",
        re.compile(r"—[^—\n]{3,80}—"),
    ),
    (
        "FIRST_PERSON",
        "First-person pronoun or determiner (formal third-person prose required)",
        re.compile(
            r"(?<!\bIxtoc )(?<!\bIXTOC )(?<!\bEra )(?<!\bPhase )(?<!\bPart )(?<!\bTitle )"
            r"(?<!\bTier )(?<!\bWorld War )(?<!\bTable )"
            r"\b(?:I|we|We|us|Us|our|Our|ours|Ours|ourselves|Ourselves|my|My|me|Me|mine|Mine|myself|Myself)\b"
        ),
    ),
]


def strip_non_prose(text: str) -> str:
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) == 3:
            # Keep YAML abstract text so prose rules also check the abstract, while dropping raw YAML keys
            front = parts[1]
            abs_match = re.search(r"(?ms)^abstract:\s*\|\s*\n((?:\s+.*\n?)*)", front)
            abstract_text = abs_match.group(1) if abs_match else ""
            text = abstract_text + "\n" + parts[2]
    # Remove URLs, inline code spans, author middle initials (e.g. E. I.), and exact UI labels in quotes
    text = re.sub(r"https?://\S+", "", text)
    text = re.sub(r"\[[^\]\n]*@[A-Za-z0-9_:-]+[^\]\n]*\]", "", text)
    text = re.sub(r"`[^`\n]+`", "", text)
    text = re.sub(r"\b[A-Z]\.\s*", "", text)
    text = (
        text.replace("My Location", "")
        .replace("My Timeline of Global Fishing Watch", "")
        .replace("Find Me Spot", "")
    )
    return text


def audit_file(path: Path) -> list[tuple[int, str, str, str]]:
    raw = path.read_text(encoding="utf-8")
    cleaned = strip_non_prose(raw)
    findings: list[tuple[int, str, str, str]] = []
    for lineno, line in enumerate(cleaned.splitlines(), start=1):
        # Skip markdown headings when checking sentence rules, check colon headings separately
        if line.lstrip().startswith("#"):
            if ":" in line:
                findings.append((lineno, "COLON_HEADING", "Colon-split heading", line.strip()))
            continue
        for code, desc, pattern in RULES:
            for match in pattern.finditer(line):
                findings.append((lineno, code, desc, match.group(0)))
    return findings


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: audit_prose.py <file.md> [...]", file=sys.stderr)
        return 2

    total = 0
    for arg in sys.argv[1:]:
        p = Path(arg)
        findings = audit_file(p)
        for lineno, code, desc, snippet in findings:
            print(f"{p}:{lineno}: [{code}] {desc}: {snippet!r}")
        total += len(findings)

    if total > 0:
        print(f"FAIL: {total} prose style issue(s) found.", file=sys.stderr)
        return 1
    print(f"OK: 0 prose style issues across {len(sys.argv) - 1} file(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
