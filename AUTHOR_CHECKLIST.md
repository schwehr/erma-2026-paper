# Author Verification Checklist (`AUTHOR_CHECKLIST.md`)

Every item below marks an author-specific detail, memory check, affiliation/conflict update, or licensing provenance question intentionally held inside `[AUTHOR VERIFICATION REQUIRED]` callouts rather than inferred or fabricated.

## 1. Open Author Verification Items

| ID | Manuscript Location | Claim / Ref | Verification Needed from Kurt Schwehr |
| :--- | :--- | :--- | :--- |
| `AV-01` | YAML frontmatter (`erma-2026.qmd`) & Section 13 | Author Block / `C-040` | Dual affiliation updated per author review to `University of New Hampshire, Center for Coastal and Ocean Mapping / Joint Hydrographic Center (UNH CCOM/JHC) and Google`; confirm preferred correspondence address before publication. |
| `AV-02` | Section 3.1 (`sections/_03-phri-to-erma.qmd`) | `C-005` | **Resolved by author review:** callout removed from Section 3.1; *Cosco Busan* telemetry system corrected from MISLE to NAIS with CSB (`2007-03-I-MA`), NTSB (`MAR-09/01`), and USCG NAIS (`71 FR 64977`) primary references cited. |
| `AV-03` | Section 3.4 (`sections/_03-phri-to-erma.qmd`) | `C-008` | **Resolved by author review:** callout removed from Section 3.4 with `Schwehr_2011_AMSS` and `Schwehr_2011_COTF` cited directly alongside `Schwehr_2011_USHydro`. |
| `AV-04` | Section 4.1 (`sections/_04-dwh-turning-point.qmd`) | `C-009`, `C-010` | Confirm whether additional firsthand context around the June 10, 2010 NOAA WOC `GeoPlatform` clone or Admiral Allen's June 11–14 responder-AIS display mandate should be added or kept strictly at `ushydro.tex` / `CCOM_2010_Report` scope. |
| `AV-05` | Section 7.2 (`sections/_07-software-evolution-oss.qmd`) | `C-027` | Verify the `schwehr/libais` license history (`ushydro.bib` listed `LGPLv3` in April 2011 vs. `Apache 2.0` Copyright 2010 in the live GitHub `LICENSE` file). |
| `AV-06` | Section 10.2 (`sections/_10-parallel-efforts.qmd`) | `C-040`, `@Schwehr_2017_GFW` | Verify phrasing for the January 2012 transition to Google and the September 2016 `DRAFT` slide deck on early Global Fishing Watch partner engineering, plus any 2026 conflict-of-interest disclosure. |
| `AV-07` | Section 13.1 (`sections/_13-conclusions.qmd`) | `C-040`, `@Schwehr_2011_USHydro` | Review historical funding disclosure parity (approximately $65,000 BP 2004–2006 Ph.D. support with no BP/Transocean/NOAA OR&R funding used for `noaadata`/`libais`/DWH response; UNH NOAA grant `NA05NOS4001153`; OCS/Cornell Gateway-Neptune LNG/NASA JPL disclosures from Sept 2010 CCOM slides; USCG cooperation) and supply any 2026 conflict-of-interest or advisory disclosures. |

## 2. Explicit Non-Public Agency Gaps (Verified Intentionally Unclaimed)
- Core ERMA Angular frontend (`erma.noaa.gov`) and `prod-erma-api` backend source code, internal AWS topologies, and restricted feed schemas (`C-019`).
- ERMA-101 trainee enrollment counts, exam pass rates, and post-2023 USALearning completions (`C-022`).
- Post-2018 SONS After Action Reports (2022–2026) and the HTTP 403 `dco.uscg.mil` SERG PDF (`C-025`).
- Per-incident ERMA uptime percentages, `prod-erma-api` p99 latencies, and surge error logs (`C-033`).
- Isolated ERMA annual software/cloud O&M expenditures separated from aggregate NOAA OR&R budgets (`C-038`).

## 3. AI-Assisted Research, Drafting, and Multi-Model Review Disclosure
Primary-source acquisition (`research/source_manifest.json`), bibliographic cross-checking, claim verification (`research/claim_register.jsonl`), reproducible figure scripting (`scripts/make_fig_*.py`), manuscript prose drafting, Quarto typesetting, and blind multi-model adversarial reviews (across Gemini Pro Orchestrator / Gemini 4 Neon, Claude Fable 5.2, and GPT-6.3 Astra) were conducted with AI coding assistants, with the originating prompt, verification decisions, review findings, and commit milestones logged sequentially in `LEDGER.md` (all `LEDGER.md` `ts` fields prior to `seq 69` are coordinator-assigned sequence timestamps with minor offsets relative to git commit history, whereas `seq 69` onward use live UTC pre-commit timestamps; git commit metadata provides authoritative commit wall-clock timestamps) and validated via `scripts/validate_ledger.py`. Any remaining statement requiring personal human memory or post-2016 organizational attestation remains bounded inside open items `AV-01` and `AV-04`–`AV-07` above.
