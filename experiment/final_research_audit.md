# STEP 05-FINAL — Independent Research Audit

Audit date: 2026-12-13. Scope: independent inspection of original rubric, source workbook, processed records, scripts, audit tables and rendered figures for STEP01–05. Existing analytical/source outputs were not edited. STEP06, report creation and GitHub publication were not started.

## Executive decision

**CONDITIONAL PASS.** The source counts and core STEP05 outputs audited here are internally reproducible. A temporary offline run succeeded with no API calls, and the analysis-summary JSON plus eight key derived CSVs exactly matched the existing files. No critical source-data integrity problem was found. STEP05-FIX adds seaborn and NumPy to the pinned manifest; a new Python 3.14.7 virtual environment installed all requirements, and an isolated copy reproduced the analysis and figures offline. Linux remains untested. The report must strictly limit the core interaction claim to the abstract-level sequential PCP→delta-9-THC mouse study and distinguish target organism from assay organism.

This is not authorization to start STEP06. The audit ends pending the user's review.

## Rubric review

| Criterion | Status | Independent finding |
|---|---|---|
| Database diversity (20) | Partial | Multiple databases provide actual extracts, but coverage depth varies and CTD dominates row counts. ClinPGx normalized results are zero. No score inferred from database count. |
| Information linkage (20) | Partial | Official identifiers support 80-node/123-edge graph; edges include assay records, identifier cross-references, pathway membership and curated associations, not a causal chain. |
| Matplotlib/readability (20) | Partial | Seven STEP05 figures reproduce; case/AOP context views are usable. Network and endpoint plot are too dense for standard A4 body placement. Many figures show coverage rather than biological outcome. |
| Skill/report reproducibility (20) | Later stage | No Skill or report. STEP05 offline analysis reproduces locally, but requirements omits seaborn. |
| Psychiatric/person variability bonus (up to 20) | Partial | CTD/Open Targets associations and CPIC methadone/CYP2B6 summary exist; no patient-level data/probability, and ClinPGx normalized candidate rows are zero. |
| Concise English report <=20 pages | Later stage | No report exists; length, English prose and concision not yet assessable. |

See `tables/final_rubric_audit.csv`; no numeric score is assigned.

## Scope and chemistry audit

The active plan remains AO341 primary, AO352 supplemental, AOP12/13/48 as context only when conditions fit, human primary and mouse/rat supporting evidence. The course workbook contains 373 records (197 Yellow, 176 Green); the chemical master retains 373. Mapping statuses: 304 CID/CAS registry-number matches, 35 CID/InChIKey matches, 1 CID/CAS cross-reference discrepancy, 33 with no CID. The 81-row queue is not an exclusion list: 36 reused CIDs, 33 no CID candidate, 6 isomer/stereochemistry scope, 4 plant/material scope, 1 salt form, 1 CAS cross-reference issue.

The central PCP→THC study used sequential exposure (single neonatal PCP followed by subacute early-adult delta-9-THC) in mice. Project appraisal is abstract-level; selected behavioral potentiation is not a formal synergy/additivity test, and does not establish simultaneous/chronic exposure effects or human clinical outcomes. Paper-defined delta-9-THC is not proven to be chemically identical to the broad INCB Green List THC entry flagged for isomer/scope review. Cocaine+ethanol is a separate acute human PK comparator; methadone/CYP2B6 is a PGx guideline example, not a co-exposure trial.

## Data and connection checks

- ChEMBL: 4,488 activity rows, 254 target IDs, 1,758 assay IDs, 254 metadata rows; 175 targets are SINGLE PROTEIN. Target organism distribution: 159 human, 33 rat, 13 mouse, 42 other species, 7 unreported. Target-organism annotated activity rows: Human 755, Mouse 229, Rat 2,931, Other/unreported 573 (sum 4,488). Only 3 rows join the available detailed assay table with assay organism. Therefore species totals are not confirmed assay species.
- Evidence table: 38,863 rows: CTD 33,802; ChEMBL 4,488; PubMed 483; AOP-Wiki 56; Reactome 16; Open Targets 15; PubMed/CPIC 3. These counts are source records, not independent experiments.
- Linkage table: 18,543 rows, no exact duplicate rows. Final network: 80 nodes and 123 unique directed edges. Edge categories include 27 ChEMBL assay relations, 28 component links, 5 UniProt/gene links, 16 Reactome memberships, 7 CTD chemical-gene associations, 22 CTD chemical-disease associations, 15 Open Targets associations and 3 chemical identity bridges. They do not encode a continuous causal path.
- The saved AOP source/CSV audit has 29 KER checks and all pass. The case has no official Event/KER assignment and no complete chemical-specific AOP assertion.
- CTD AO352 keyword count is 2 in the current STEP05 figure data; an older screen recorded 5 using different rules. Use the named current screen and avoid treating either as incidence/causality.

## Claims supportable in a report

The project can report traceable database coverage and identifier links; target-organism skew with sparse assay-organism metadata; the selected mouse study's reported sequence-specific behavioral findings; a distinct acute human cocaine–ethanol PK example; and CPIC's description of CYP2B6-related methadone pharmacokinetic variation without a standard genotype-based prescribing change.

It cannot claim proven synergy/additivity, chronic or simultaneous PCP–THC harm, a chemical-specific causal AOP to AO341, rodent-to-human clinical impairment, disease causation from CTD/Open Targets association, patient-level adverse-event probability, or toxicity ranking from record counts/network structure.

## Visual review

The case evidence matrix and AOP context-fit figure are strongest body candidates. Species coverage is optional if the caption explicitly says *target organism* and describes database coverage. The full identifier network belongs in a landscape appendix or should be reduced; its 80/123 labels are too small at ordinary A4 scale. Endpoint coverage has crowded rat-panel labels and should not appear in the body without redesign. CTD keyword screen, target-scope chart and quality dashboard are supplementary coverage/audit views. AOP figures show official pathway structure, not chemical-specific evidence. See `tables/final_figure_review.csv`.

## Reproducibility and package readiness

A fresh temporary copy initially failed because two script-required inputs were not copied; after adding `chemical_master.csv` and `aop_scope_notes.csv` alongside STEP04_3 inputs and target-selection audit, the script ran successfully offline. Eight key derived CSV outputs and `analysis_summary.json` exactly matched existing outputs; the project originals were untouched. Runtime: Python 3.14.7, pandas 3.0.5, NumPy 2.5.3, Matplotlib 3.11.2, NetworkX 3.7, seaborn 0.13.2, requests 2.34.2, openpyxl 3.1.5. requirements.txt omits seaborn. No clean install, Linux/macOS run or other-computer run was tested.

Project inventory: 375 files, 91,970,547 bytes (~87.7 MiB), largest file ~5.66 MB. README, .git, Skill, report and source license manifest are absent. Redistribution rights for extracted sources remain unverified. No obvious .env file or literal credential was found in scanned project scripts; no Git history existed to scan. Per the user-provided professor notice, Solar Pro4 or Solar Mini 4.5 may generate the final report; record the actual model used.

## Required handoff issues

Before report generation: (1) constrain PCP→THC claims to exact sequence and endpoints; (2) separate delta-9-THC case from uncertain broad INCB entry; (3) label ChEMBL counts target-organism and disclose only 3 assay-organism joins; (4) add seaborn and verify a clean environment; (5) treat network links as mixed evidence classes, not causality; (6) place dense figures in supplement or simplify; (7) name the method-specific CTD AO352 screen. These items are recorded in `tables/final_issue_register.csv`.

**Final status: CONDITIONAL PASS — proceed to STEP06 only after the listed interpretation and dependency constraints are carried into that pipeline.** Public GitHub release remains a later task pending README, source reuse review and packaging.


## STEP 05-FIX update (2026-12-13)

The saved-data count check matches the requested final-audit values: 373 master records, 81 review-queue rows, 4,488 activity records/254 targets, 38,863 evidence records, 18,543 linkage rows, 80 nodes/123 edges, and 29 AOP KER audit rows. A separate adult-rat PCP/THC study (PMID 32163506; full open-access text reviewed) is now recorded as context only; it is not a direct replication or contradiction of the sequential neonatal-mouse study. Core claims about sequential exposure, no formal synergy/additivity classification, the separate cocaine–ethanol PK comparator, and the methadone/CYP2B6 guideline are unchanged.

Two report-oriented figures were added and visually inspected. The evidence map now separates the adult-rat context study from the focal mouse sequence; its dashed links mean conceptual interpretation only. The simplified DB network displays a selected traceable subset (12 nodes/11 links) and retains the full 80/123 graph separately.

A fresh Python 3.14.7 virtual environment installed all declared requirements. Running analysis and figure scripts from an isolated copy succeeded with zero API calls; the summary and ten selected outputs matched byte-for-byte. Linux/WSL remains NOT TESTED. Public redistribution terms for bulk CTD extracts and PubMed abstract payloads remain unresolved and are a pre-publication gate. STEP06 remains unstarted.


## Course-material and final figure check (2026-12-14)

The instructor course guide, 19-page review PDF, and example Skill were checked. The guide and rubric are in the repository; the review PDF and example ZIP were found in Downloads and documented as local-only references. The generic example's common-node heuristic is preserved only as a descriptive network-overlap criterion; it is not substituted for direct mixture evidence or a formal synergy/additivity model.

The final biological evidence map visually separates the neonatal mouse sequence, independent adult-rat context, human cocaine–ethanol PK comparison, and methadone/CYP2B6 guideline. It does not connect the adult-rat context to the focal sequence. AO352 and psychiatric screen findings are marked as supplemental associations.


## Shared-node finding for the preapproved case

The PCP/Δ9-THC pair shares the ChEMBL target ID CHEMBL218 in saved activity records and converges on NCBI Gene ID 1268 (CNR1) via ChEMBL/UniProt and CTD routes. The PCP activity is two human target-organism AC50 records reported above 30,000 nM; THC has 34 heterogeneous endpoint records. The detailed assay organism is unavailable for the exact PCP rows. The CTD CNR1 record cites the focal mouse paper, so it is not independent support. These identifier overlaps satisfy a bounded network-overlap analysis but do not establish an in-vivo mixture mechanism, matched effect direction, synergy/additivity, or chemical-specific AOP.


## Final clean-copy verification after shared-node and provenance fixes

The latest scripts were run from a fresh isolated copy using the clean Python environment. Both completed successfully with `api_calls=0`; 10 key JSON/CSV outputs matched byte-for-byte, including the four-row literature source table (PMID 32163506 retained), 36 shared-target activity records, two identifier-level common-node records, and the final 12-node/12-edge selected network source table.


## STEP 05-SIMPLIFY addendum (2026-12-14)

The professor's example repository was reviewed from its local ZIP (README, example Skill, AOP data, network builder and attempt log). Its question-focused diagram, source traceability, explicit evidence boundaries and attempts table informed a simplification; its single-database scope and specific common-node result were not copied.

The old 80-node/123-edge network remains unchanged as a complete analytic/source graph. Two report-body candidates now separate (1) database/identifier mapping and evidence-source classes, and (2) three disconnected published evidence cases. The first has 11 boxes and 9 displayed connectors; one CTD chemical-disease relation is intentionally omitted from the display and retained in source data. The second has 10 boxes, 7 connectors and two unconnected contextual callouts. Solid/dashed/dotted conventions and their limits are stated in the figures and trace tables.

The current five bounded findings and the three report-ready tables are in `experiment/tables/step05_simplified/`. The focal PCP/Δ9-THC conclusion remains sequential, mouse, abstract-level, and formally unclassified for synergy/additivity. The cocaine–ethanol and methadone/CYP2B6 cases remain separate PK and pharmacogenomic contexts. Stored AOP-Wiki metadata records IDs 12/13/48 as OECD/WPHA Endorsed as of 2026-12-11; this is not evidence of a chemical-specific full AOP.

A clean isolated Python 3.14.7 run of the new generator completed without API calls. Both PNGs and all six generated CSV products matched byte-for-byte. The two vector PDF byte streams differed; no pixel-level comparison of the isolated-copy PDFs was done. No files were removed during STEP 05-SIMPLIFY. The current project has 353 files / 82,929,942 bytes. GitHub redistribution rights remain conditional, and Linux remains untested.


## STEP 10 AOP 12 Event/KER reconciliation (2026-12-16)

The STEP 09 report's KER 353 mapping was checked against the current report-figure source tables and the saved AOP-specific validation table. The validated relation is **Event 381 (Reduced levels of BDNF) -> Event 55 (Increase, Cell injury/death), KER 353, Low evidence**. The conflicting STEP 07 wording, Event 52 -> Event 55, is superseded; Event 52 is the source of KER 347 (Event 52 -> Event 381, Low).

All eight AOP 12 relations in `experiment/tables/final/figure3_aop12_ker_edges.csv` match `experiment/tables/aop_step02_final_audit.csv` in source Event, target Event, evidence level, AOP membership, and adjacency; all eight audit rows report `all_checks_pass=True`. The eight Event roles and labels in `figure3_aop12_event_nodes.csv` match the relation endpoints. The Figure 3 source image and its underlying tables identify the same AOP 12 structure. The stored processed AOP source snapshot is present at `data/processed/aop_kers.csv` and `data/processed/aop_events.csv`; the eight AOP 12 KER rows in the Figure source table match the processed snapshot exactly. The reconciliation also cross-checks the Figure edge/node tables, stable AOP-Wiki relationship/Event URLs, and the saved audit record. No new source query was performed.

This confirms the official AOP structure only; it does not establish that the complete AOP is chemically specific or experimentally demonstrated in the focal case.
