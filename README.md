# INCB-Linked CNS Safety Evidence Project

## Research scope

This project integrates biological database records and curated literature to assess evidence relevant to learning and memory impairment (primary adverse outcome AO 341) and neurodegeneration (supplemental AO 352) in the approved INCB-controlled-substance research scope. AOP 12 provides a general mechanistic context; it is not asserted as a complete chemical-specific causal pathway. The focal sequential neonatal-PCP / paper-defined Δ9-THC mouse study (PMID 28648819), comparator studies, psychiatric associations, and methadone/CYP2B6 pharmacogenomics remain separate evidence contexts.

## Project findings

The audited project includes 373 INCB master records (not unique chemicals), an 81-record manual-review queue (not exclusions), 4,488 ChEMBL activity records across 254 targets, 18,543 database-linkage rows, 38,863 integrated evidence rows, and 29 AOP-specific KER audit rows (not necessarily unique KERs). ChEMBL target-organism counts are Human 755, Mouse 229, Rat 2,931, and Other/Unknown 573. These are database coverage measures, not independent studies, participants, effect sizes, toxicity magnitude, or risk. See `report/approved_evidence_brief.md` and linked validation records for definitions and limits.

## Repository structure

```text
data/                  source and processed research inputs (some local-only)
experiment/scripts/    preparation, analysis, audit, and figure-generation code
experiment/tables/     verified outputs, validation records, and input manifest
experiment/figures/    final Figures 1–4 and historical material
experiment/logs/       AI validation and research attempt logs
skill/evidence-report/ STEP 10 report-authoring Skill used for the final report
report/                final report, evidence brief, and DOCX formatter
.archive/              preserved prior versions and execution evidence; not for publication
.venv/                 local environment; not for publication
```

## Final report provenance

The canonical pair is `report/report_content.md` and `report/report.docx`. Solar Pro 4 (`upstage/solar-pro4`) authored the Markdown in STEP 10. It was generated using the STEP 10 authoring Skill, now preserved as canonical `skill/evidence-report/SKILL.md` (SHA-256 `219F57656F72635AA3BDE8FABE239E42BF095EB96FF3D7CFA95AD422E4DFE56A`). The currently shipped formatter is the later validated `report/build_report.py` (SHA-256 recorded in `experiment/logs/ai_validation_log.md`); its DOCX re-render preserves the Solar-authored Markdown. The report has 13 Microsoft Word-rendered pages, 11 pt body text, four embedded Figures, matched numbered citations/references, and an intact Table 1. It exceeds preferred length guidance and retains minor editorial repetition; these are not hard-limit failures.

## Reproduction

Create an isolated environment from the repository root:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe experiment\scripts\analyze_step05.py
.venv\Scripts\python.exe report\build_report.py
```

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python experiment/scripts/analyze_step05.py
.venv/bin/python report/build_report.py
```

The analysis entry point uses saved data; collection scripts may access external services and are not needed for report rendering. The current formatter was run on Windows and verified the canonical Markdown-to-DOCX conversion, required structure, four embedded images, citations, Times New Roman, and 11 pt body. Microsoft Word rendered the final report to 13 pages. Linux/WSL execution is not verified. The current Git-filtered candidate contains 66 files (~11.84 MB), but only 35 of 48 Required Manifest paths are in that set. Thirteen required source/validation inputs remain excluded under unresolved or source-specific redistribution conditions; therefore GitHub-only report/analysis reproduction is not complete. Consult the Manifest and validation log.

## Figure sources and reuse

The four final PNGs are original project visualizations and are included as public-submission candidates with source-specific conditions:

- Figure 1: project-created identifier-linkage schematic; underlying database records remain subject to their source terms.
- Figure 2: derived from ChEMBL data. ChEMBL data are CC BY-SA 3.0; credit ChEMBL and preserve applicable share-alike terms ([ChEMBL licensing](https://chembl.github.io/chembl-licensing/)).
- Figure 3: project-created visualization of AOP-Wiki AOP 12. Attribute the AOP authors/source and preserve the page's BY-SA terms ([AOP-Wiki AOP 12](https://aopwiki.org/aops/12)).
- Figure 4: project appraisal using CTD, AOP-Wiki and other project evidence. CTD use is limited to research and educational purposes; do not use or reproduce it commercially without the required permission ([CTD source terms](https://pubchem.ncbi.nlm.nih.gov/source/Comparative%20Toxicogenomics%20Database)).

These are source-specific reuse notes, not a blanket license for every repository file. Raw external exports and other restricted source material are excluded from the GitHub candidate file set. User confirmation that instructor-provided course materials may be used for this assignment applies only to those course materials.

## Public release status

The repository is prepared for review, not uploaded. `.archive/`, `.venv/`, caches, credentials, and source files marked local-only are excluded. Figure PNGs are explicitly included in the candidate set; optional historical Figure PDFs are withheld. The working tree has no tracked files or commit. Review the exact untracked, non-ignored candidate list and source-specific conditions before committing or publishing. No API keys, credentials, personal profile paths, or private OpenCode event databases belong in the public repository.



