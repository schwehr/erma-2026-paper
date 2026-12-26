# Repository Authoring & Style Guide (`erma-2026`)

These rules apply to all manuscript text in `erma-2026.qmd`, `sections/_*.qmd`, `research/claim_register.jsonl`, `references.bib`, and `AUTHOR_CHECKLIST.md`.

## 1. Voice, Perspective, and Register
- **Formal third-person scholarly prose only.** Do not use first-person pronouns or determiners (`I`, `my`, `me`, `mine`, `our`, `ours`, `we`, `us`, `myself`, `ourselves`) anywhere in manuscript prose, abstract, section titles, tables, or callout boxes.
  - Permitted exceptions are limited solely to exact proper UI feature names or published titles quoted verbatim (e.g., `"My Location"`, `"My Timeline of Global Fishing Watch"`).
  - Refer to Kurt Schwehr's 2006–2012 work in third person (e.g., `"Schwehr (2010b)"`, `"Schwehr (2011a)"`, `"CCOM engineering work"`, `"the UNH CCOM team"`).
- **No autobiographical framing.** Do not open sections with personal memoirs, career autobiographies, or self-referential epistemic disclaimers. Ground technical and historical claims in dated documents, commits, archived slides, legislation, or peer-reviewed literature.
- **No conversational signposts or awkward idioms.** Avoid meta-transitions such as `"Notice what already existed..."` (prefer direct declarative statements like `"All of these existed by..."`), parenthetical table introductions (`"... (@tbl-foo defines...)"` — state the table directly in prose), `"First, ... Second, ..."` scaffolding when unnecessary, or vague jargon such as `"breakeven discipline"`.
- **Direct empirical negative reporting.** State exact search bounds cleanly without hedging around failed URLs or uninspected directories. State explicitly which repositories were inspected and which artifacts were not present (for example: `"The ERMA web frontend and backend source repositories are not in the public GitHub organizations NOAA-ORR-ERD, NOAAGov, or the first 100 repositories of CCOMJHC"`). Do not insert repetitive inline `"consulted at bibliographic index scope"` disclaimers in prose; record bibliographic-index provenance systematically in Table 1 and Appendix A.

## 2. Citations and Primary Sources
- **Cite primary sources first.** Historical doctrines, statutes, technical models, and oil-spill case studies must cite primary statutes (`govinfo.gov`), original technical reports, official interagency plans, and peer-reviewed journal papers whenever available — never rely solely on later retrospective agency summaries when a primary report or journal article exists.
- **Visual citation emphasis.** All in-text citations render *italic and blue* in both LaTeX/PDF (`styles/agu-ushydro.tex`) and HTML (`styles/custom.css`).
- **Exact provenance & 100% bijection.** Every citekey in `references.bib` must be cited in the manuscript, every manuscript citekey must exist in `references.bib` and `research/source_manifest.json`, and every file recorded in `research/source_manifest.json` must have a verified SHA-256 and exact byte count matching archived bytes on disk.

## 3. Mandatory Pre-Commit Verification Gates
1. `python3 scripts/audit_prose.py erma-2026.qmd sections/_*.qmd` — zero style/voice violations (including first-person check) and zero banned RLHF cliché phrases.
2. `python3 scripts/verify_citations.py` — 100% citekey bijection across manuscript, `references.bib`, and `research/source_manifest.json`, and 100% claim verification.
3. `quarto render erma-2026.qmd --to pdf && quarto render erma-2026.qmd --to html` — zero build errors; inspect rendered `pdftotext -bbox` output for zero non-footer line overflows (`0`), zero `U+FFFD` replacement characters, and zero nested `Author (Year)` citation parentheses.
4. `python3 scripts/validate_ledger.py` — valid JSONL sequence numbers, live UTC timestamps strictly prior to `git commit`, and exact git `parent_commit` linkage in `LEDGER.md`.
