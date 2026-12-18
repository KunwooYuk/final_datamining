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

The canonical pair is `report/report_content.md` and `report/report.docx`. Solar Pro 4 (`upstage/solar-pro4`) authored the Markdown in STEP 10 using the then-current Skill snapshot (SHA-256 `219F57656F72635AA3BDE8FABE239E42BF095EB96FF3D7CFA95AD422E4DFE56A`). The current canonical `skill/evidence-report/SKILL.md` retains that research/report guidance with subsequent reproduction-readiness clarifications (current SHA-256 `003920A88C14694F7AAA8EDD4B184E91709EF72CE84F400068FE815E38C05416`); it is not represented as the exact Skill version used during STEP 10. The currently shipped formatter is the later validated `report/build_report.py` (SHA-256 recorded in `experiment/logs/ai_validation_log.md`); its DOCX re-render preserves the Solar-authored Markdown. The report has 13 Microsoft Word-rendered pages, 11 pt body text, four embedded Figures, matched numbered citations/references, and an intact Table 1. It exceeds preferred length guidance and retains minor editorial repetition; these are not hard-limit failures.

### Model settings and independent reproduction

The preserved STEP 10 run record identifies OpenCode 1.19.5, model/provider ID `upstage/solar-pro4`, and the exact one-sentence prompt. The run record does not record a reasoning-effort label or configured/effective context length; both are **Not recorded**. These historical settings must not be inferred from a report's model attribution.

For the professor's future OMX evaluation, select Solar Pro 4 and the maximum context and reasoning effort actually available in that evaluator runtime. Upstage currently documents the API alias `solar-pro-4`, a 512K model context, and reasoning values through `max`; these are provider/model capabilities, not proof that a particular OMX/Codex integration exposes the same model ID, context limit, or setting. OMX documents root Codex reasoning as `low`, `medium`, `high`, or `xhigh`; `max` is capability-dependent on its per-agent configuration surface. Do not silently substitute `xhigh` for `max`. Record the exact resolved model ID, runtime/version, requested and effective effort, and context setting when observable. OMX is not installed in the local validation environment, so OMX compatibility and the professor's runtime configuration have not been tested. See [Upstage model names and context](https://console.upstage.ai/docs/capabilities/generate/chat), [Upstage reasoning settings](https://console.upstage.ai/docs/capabilities/generate/reasoning), and [OMX reasoning configuration](https://github.com/Yeachan-Heo/oh-my-codex/blob/main/docs/reference/omx-config-schema-routing.md).

The report's reference entries for PMID 14636972, 28648819, 32163506, and 38863207 were checked against the included PubMed metadata and literature validation records. The PMID/DOI pairs match; several entries are concise and omit some verified author/title/journal fields. The report files remain unchanged. Future Solar-authored references must use supplied verified metadata rather than model recall, and each factual claim and externally sourced figure caption must have a nearby relevant numbered citation.

The 2026-12-18 GitHub-only reproduction check generated a separate Solar-authored report with OpenCode because OMX was unavailable. That output was not promoted to the canonical report. It exposed one incorrect lead-author attribution for PMID 38863207, a truncated CTD URL, a missing numbered ChEMBL citation in the Figure 2 caption, and Figure 1–2 placement in Section 1. The current Skill addresses these regressions; see `experiment/logs/ai_validation_log.md`. The independent run requested `max` and used a model configuration reporting 524,288 context tokens; provider-effective settings were not independently observable. The run does not verify OMX compatibility.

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

The documented workflow uses saved data and makes no network calls: first run `experiment/scripts/analyze_step05.py`, then `experiment/scripts/build_step05_visual_final.py` to recreate Figures 1–4 from saved inputs, then `report/build_report.py` to render the unchanged Solar-authored Markdown. Collection scripts may access external services and are not needed. The final report was previously rendered in Microsoft Word to 13 pages with 11 pt body text. Windows execution is verified; Linux/WSL execution is not verified. This repository includes the saved inputs required by the documented analysis and figure-generation commands; the reproducibility test is described in the AI validation log.

## Figure and data sources, licenses, and reuse

The four final PNGs are original project visualizations included in this GitHub repository with source-specific reuse conditions:

- Figure 1: project-created identifier-linkage schematic; underlying database records remain subject to their source terms.
- Figure 2: derived from ChEMBL data. ChEMBL data are CC BY-SA 3.0; credit ChEMBL and preserve applicable share-alike terms ([ChEMBL licensing](https://chembl.github.io/chembl-licensing/)).
- Figure 3: project-created visualization of AOP-Wiki AOP 12. Attribute the AOP authors/source and preserve the page's BY-SA terms ([AOP-Wiki AOP 12](https://aopwiki.org/aops/12)).
- Figure 4: project appraisal using CTD, AOP-Wiki and other project evidence. CTD use is limited to research and educational purposes; do not use or reproduce it commercially without the required permission ([CTD source terms](https://pubchem.ncbi.nlm.nih.gov/source/Comparative%20Toxicogenomics%20Database)).

These are source-specific reuse notes, not a blanket license for every repository file. Terms for included reproducibility inputs are:

- ChEMBL-derived tables (activities, targets, assays, molecules, target components, and adapted analyses) and Figure 2 use ChEMBL data under CC BY-SA 3.0. Attribute ChEMBL/EMBL-EBI and retain the applicable share-alike terms for adapted data ([ChEMBL license](https://chembl.github.io/chembl-licensing/)).
- AOP-Wiki source tables and derived audit/analysis data concern AOPs 12, 13, and 48. Each of these pages currently displays BY-SA; Event and KER pages are BY-SA. Attribute the source authors, link the pages, and retain share-alike terms. AOP 12 authors: Florianne Tschudi-Monnet and Rex FitzGerald (with Anna Price and Magdalini Sachana acknowledged for contributions); AOPs 13 and 48 authors: Magdalini Sachana, Sharon Munn, and Anna Bal-Price ([AOP 12](https://aopwiki.org/aops/12), [AOP 13](https://aopwiki.org/aops/13), [AOP 48](https://aopwiki.org/aops/48), [AOP-Wiki licensing guidance](https://aopwiki.org/handbooks/5)).
- The two included CTD exports and CTD-derived project tables/Figure 4 are for research and educational use. Commercial reproduction/use requires prior written permission; this material is not offered under an open license ([CTD terms](https://pubchem.ncbi.nlm.nih.gov/source/Comparative%20Toxicogenomics%20Database)).
- Open Targets Platform data are CC0 1.0; cite the platform and retain source provenance ([Open Targets license](https://platform-docs.opentargets.org/licence)).
- `pubmed_records.csv` contains bibliographic citation metadata only; it contains no abstracts or full text. Abstract rights may remain with publishers/authors, so the project links to publications rather than reproducing their text ([NCBI policies](https://www.ncbi.nlm.nih.gov/home/about/policies/)).
- Instructor-provided course materials are included based on the user?s confirmation for this course submission only.

The repository has mixed, source-specific terms. No blanket license is asserted for the entire repository.

## Public release status

This GitHub repository contains the public course-submission project. The current candidate has 94 files (approximately 35.2 MB), including all 56 Manifest entries marked Required or with a Required qualifier. `.archive/`, `.venv/`, caches, credentials, and source files marked local-only are excluded. Final Figure PNGs and the saved inputs for the documented offline analysis and visualization workflow are included. Source-specific reuse terms above apply; historical figures and PubMed abstract/full-text payloads are not included. No API keys, credentials, personal profile paths, or private OpenCode event databases belong in the public repository.



