# INCB-Linked CNS Safety Evidence Project

## Research scope

This project integrates biological database records and curated literature to assess evidence relevant to learning and memory impairment (primary adverse outcome AO 341) and neurodegeneration (supplemental AO 352) in the approved INCB-controlled-substance research scope. AOP 12 provides general mechanistic context; the project does not assert a complete chemical-specific causal pathway. The focal sequential neonatal PCP / paper-defined delta-9-THC mouse study, comparator studies, psychiatric associations, and methadone/CYP2B6 pharmacogenomics are distinct evidence contexts.

## Principal verified findings

The audited project includes 373 INCB source rows (not unique compounds), an 81-record manual-review queue (not exclusions), 4,488 ChEMBL activity records across 254 target IDs, 18,543 database-linkage rows, 38,863 integrated evidence rows, and 29 AOP-specific KER audit checks (not unique KERs). ChEMBL target-organism records are Human 755, Mouse 229, Rat 2,931, and Other/Unknown 573. These are coverage and record counts, not studies, participants, effect sizes, toxicity magnitude, or risk. Definitions and limits are in `report/approved_evidence_brief.md` and the linked validation records.

## Repository layout

- `data/`: instructor-provided and processed research inputs, subject to source-specific conditions below.
- `experiment/`: analysis scripts, verified tables, final figures and their generation code, manifests, and AI/research logs.
- `skill/evidence-report/SKILL.md`: canonical report-authoring Skill.
- `report/`: approved `report.docx`, Solar-authored `report_content.md`, `build_report.py`, reference registry, evidence brief, and instructions.
- `.archive/` and `.venv/`: local preservation and environment directories; excluded from the public repository.

## Final report and provenance

The approved report is `report/report.docx` with its Markdown source at `report/report_content.md`. It is 10 Word pages with 11 pt body type, A4 pages, 20 mm margins, four Figures, and three Tables. The DOCX is byte-identical to the user-approved review artifact. The Markdown retains the Solar-authored text; only four image references were changed to repository-relative public Figure paths. Solar used Upstage Solar Pro 4 (`upstage/solar-pro4`) through OpenCode; the last recorded run requested reasoning variant `max`, while effective context was not verified. This was an editorial update to a prior draft, not an independent Skill-only reproduction. See `experiment/logs/ai_validation_log.md` for artifact hashes and execution history.

The current `skill/evidence-report/SKILL.md` is the delivery Skill. It preserves report guidance and points to the public canonical Figure paths; its exact hash and the formatter hash are recorded in the finalization log. Do not describe it as byte-identical to a historical Skill snapshot unless the log explicitly confirms that relationship. `report/reference_registry.csv` is the Solar-facing verified bibliography and claim-source map; it contains citation metadata and source links, not abstracts or full text.

## Reproduction

From the repository root, install the Python dependencies listed in `requirements.txt`. The approved Figure 1 to 3 composites can be regenerated from checked-in validation data with:

```powershell
.venv\Scripts\python.exe experiment\scripts\build_human_centered_figures.py
.venv\Scripts\python.exe report\build_report.py --output report\reproduced.docx
```

```bash
.venv/bin/python experiment/scripts/build_human_centered_figures.py
.venv/bin/python report/build_report.py --output report/reproduced.docx
```

The Figure script also verifies the frozen counts and writes `experiment/tables/final_figure_manifest.csv`; it does not query external databases. Figure 4 is the preserved AOP-Wiki source-derived image. The formatter converts Markdown and checks structure, figures, tables, references, and styles; it does not edit report science. A newly rendered DOCX can paginate differently by software. The approved DOCX pagination was checked in Microsoft Word, but full-page raster inspection was not completed. The manifest and scripts identify the saved analysis inputs; reproducing external database acquisition is outside the verified scope.

For a new report, use Solar Pro 4 and the canonical Skill with the repository evidence and reference registry; do not use the approved report as authoring input for an independent reproduction. Recommended settings are the maximum effort and context exposed by the active provider/runtime. Historical effective context is unknown. OMX compatibility has not been tested here.

## Figure and data sources, licenses, and reuse

The four final PNGs are original project visualizations included in this GitHub repository with source-specific reuse conditions:

- Figure 1: project-created database integration framework and validated summary measures; underlying database records remain subject to their source terms.
- Figure 2: project-created Matplotlib panels from INCB/PubChem identifier validation and ChEMBL target-organism coverage. ChEMBL-derived data are CC BY-SA 3.0; credit ChEMBL and preserve applicable share-alike terms ([ChEMBL licensing](https://chembl.github.io/chembl-licensing/)).
- Figure 3: project-created visualization of verified ChEMBL-UniProt-NCBI identifier correspondence. It shows database cross-references, not biological causality.
- Figure 4: AOP-Wiki AOP 12 source-derived mechanism image. Attribute the AOP authors/source and preserve the page BY-SA terms ([AOP-Wiki AOP 12](https://aopwiki.org/aops/12)).

These are source-specific reuse notes, not a blanket license for every repository file. Terms for included reproducibility inputs are:

- ChEMBL-derived tables (activities, targets, assays, molecules, target components, and adapted analyses) and Figure 2 use ChEMBL data under CC BY-SA 3.0. Attribute ChEMBL/EMBL-EBI and retain the applicable share-alike terms for adapted data ([ChEMBL license](https://chembl.github.io/chembl-licensing/)).
- AOP-Wiki source tables and derived audit/analysis data concern AOPs 12, 13, and 48. Each of these pages currently displays BY-SA; Event and KER pages are BY-SA. Attribute the source authors, link the pages, and retain share-alike terms. AOP 12 authors: Florianne Tschudi-Monnet and Rex FitzGerald (with Anna Price and Magdalini Sachana acknowledged for contributions); AOPs 13 and 48 authors: Magdalini Sachana, Sharon Munn, and Anna Bal-Price ([AOP 12](https://aopwiki.org/aops/12), [AOP 13](https://aopwiki.org/aops/13), [AOP 48](https://aopwiki.org/aops/48), [AOP-Wiki licensing guidance](https://aopwiki.org/handbooks/5)).
- The two included CTD exports and CTD-derived project tables are for research and educational use. Commercial reproduction/use requires prior written permission; this material is not offered under an open license ([CTD terms](https://pubchem.ncbi.nlm.nih.gov/source/Comparative%20Toxicogenomics%20Database)).
- Open Targets Platform data are CC0 1.0; cite the platform and retain source provenance ([Open Targets license](https://platform-docs.opentargets.org/licence)).
- `pubmed_records.csv` contains bibliographic citation metadata only; it contains no abstracts or full text. Abstract rights may remain with publishers/authors, so the project links to publications rather than reproducing their text ([NCBI policies](https://www.ncbi.nlm.nih.gov/home/about/policies/)).
- Instructor-provided course materials are included based on the user's confirmation for this course submission only.

The repository has mixed, source-specific terms. No blanket license is asserted for the entire repository.

## Public release

The public repository contains the research inputs and project-authored analyses needed to inspect the approved work, along with its report, Skill, formatter, Figures, manifests, reference registry, and AI validation history. `.archive/`, `.venv/`, caches, credentials, and local-only inputs are excluded. All included data retain the source-specific use conditions below; no blanket open license is asserted for the repository.
