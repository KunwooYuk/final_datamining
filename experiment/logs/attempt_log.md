# Attempt log ??STEP 02

Date: 2026-12-11

| Attempt | Reason | Issue | Fix / result |
|---|---|---|---|
| Parse AOP-Wiki HTML tables with the initial generic table-header assumption | Extract event and KER records | Header rows and data bodies were split across table structures; records were omitted | Adjusted parser to actual page structure and checked normalized per-AOP counts against official pages |
| Draw integrated AOP network with spring layout | Show shared event/KER structure | Labels and edges overlapped heavily | Replaced with manually staged display coordinates; relationships remain restricted to official KER records |
| Merge events by name | Considered as a possible linking approach | Similar labels can represent distinct contexts and user explicitly required official IDs | Not used; event and KER joins are exact ID matches only |

Unresolved: blank structured applicability fields remain blank; they are not interpreted as negative evidence. Candidate-specific coverage and chemical relevance remain unqueried because no research substance has been selected.

## Audit ??2026-12-11

| Check | Method | Result / correction |
|---|---|---|
| Current status authority and stale hold language | Searched `research_plan.md`; edited outdated hold and ?쐗ait for scope??text | Marked those passages as historical and identified `PROJECT_STATUS.md` as the current single source of truth |
| Event row count versus unique IDs | Re-read `aop_events.csv` with Python CSV parser | 27 Event/AOP membership rows; 17 unique Event IDs. Per-AOP role counts: AOP 12 = 1 MIE/5 KE/2 AO; AOP 13 = 1/8/1; AOP 48 = 1/7/1 |
| KER evidence counts and percentages | Re-read `aop_kers.csv`, grouped by evidence level | 29 rows: High 6 (20.7%), Moderate 10 (34.5%), Low 13 (44.8%). AOP12 2/3/3; AOP13 2/1/8; AOP48 2/6/2. Corrected earlier plan summary for AOP48 (it had 5 Moderate/3 Low; CSV has 6/2). These are evidence-label proportions, not toxicity probabilities. |
| AOP 12 reciprocal Event 188/352 edges | Filtered AOP 12 rows for the endpoint pair in either direction | Both retained: 188??52 KER 208 (Low), and 352??88 KER 207 (Moderate). Integration code keys directed edges by ordered endpoint pair. |
| Role/evidence merge preservation | Reviewed normalized CSVs and `draw_integrated()` data aggregation | Event/AOP rows retain roles separately; 352 is AO in AOP12 and KE in AOP48. KER records retain AOP, ID, endpoints, evidence, quantitative-understanding fields; integrated edge aggregation retains source rows and KER IDs. |
| Python/library versions | Queried installed runtime and imported package `__version__` values | Python 3.14.7; requests 2.34.2; beautifulsoup4 4.15.0; pandas 3.0.5; matplotlib 3.11.2; networkx 3.7. Updated pinned requirements. |
| Absolute-path independence | Searched scripts for embedded machine paths; inspected `ROOT = Path(__file__).resolve().parents[2]`; ran builder from the user home directory | No hardcoded absolute data paths found; builder completed and wrote to project-relative output folders. |
| Rubric source | Searched project, Downloads, Desktop, Documents, OneDrive for exact name and rubric-like filenames | Original `?곗씠?곕쭏?대떇-梨꾩젏湲곗???txt` not found; no direct comparison possible. Existing project-review PDF remains the available rubric source. |


Reproducibility follow-up: running the collector directly against this working copy failed at the overwrite of `data/processed/aop_events.csv` with Windows `PermissionError: [Errno 13]`; other writes earlier in that run succeeded. The existing CSV remained readable and passed all audit assertions. The same collector was then run from a temporary copy rooted under the system temp directory and completed (`AOPs=3 events=27 KER rows=29 applicability rows=20`). Temporary files were removed by Python's `TemporaryDirectory`. The builder also completed from a different current working directory (the user home directory) using the project script, and completed again from the project root. This isolates the direct failure to the current output file access condition; the collector code itself works in a clean writable project copy.

Final path-independence check: copied raw/processed inputs and both scripts into a temporary project root, launched `collect_aopwiki.py` and `build_aop_network.py` as separate Python subprocesses while current directory was the user home directory, and asserted 27 Event/AOP rows, 17 unique Event IDs, 29 KER rows, and four generated network figures. Both scripts exited 0; the temporary workspace was automatically removed. This verifies execution without a hardcoded project absolute path.

## Visualization redesign ??2026-12-11

| Attempt | Reason | Issue | Fix / result |
|---|---|---|---|
| Reuse the prior spring-layout figures | Improve report readability without altering source relationships | Dense labels and crossing links obscured pathway direction | Archived all four prior PNGs under `experiment/figures/archive_pre_redesign/`; replaced display coordinates with a layered top-down MIE ??KE ??AO arrangement while retaining exact source IDs and directed KERs |
| Render shared events and shared KERs in the integrated graph | Compare AOP membership without merging biological context | Shared edges could appear to be a newly inferred causal pathway | Kept each AOP-specific KER as a separately keyed edge; color-coded AOP 12 blue, AOP 13 orange, and AOP 48 green; labels preserve AOP ID, KER ID, and evidence level. Caption warns that the integrated view is comparative, not a new AOP |
| Separate reciprocal AOP 12 edges (Event 188 and 352) | Make arrow direction explicit | Reciprocal edges overlap if drawn on the same straight line | Drew the two official directed relationships as curved arrows in opposite directions; preserved KER 208 (188??52, Low) and KER 207 (352??88, Moderate) |
| Preserve Event 352 role differences | Prevent role loss during visual integration | Event 352 has different roles across AOPs | Integrated node label shows AO in AOP 12 and KE in AOP 48; AOP-specific views retain their original role |
| Add event-sharing heatmap and evidence-count bars | Summarize cross-AOP overlap and evidence composition | Raw tables are slower to compare visually | Added an exact-ID event membership/role heatmap and a stacked bar chart of AOP-specific KER evidence-label counts. Bar-chart note states counts are not toxicity probabilities |
| Validate rendered graph against normalized source CSVs | Ensure visual redesign did not add or remove relationships | Layout changes could accidentally affect edges | Builder assertions and `visualization_validation.csv` confirm AOP 12: 8 nodes/8 KERs; AOP 13: 10/11; AOP 48: 9/10; integrated: 17 unique Event IDs/29 AOP-specific KER records. All passed |
| Check output suitability for reports | Ensure legibility and vector availability | Raster exports may blur when enlarged | All six figure stems have English PNG at 360 DPI and vector SVG/PDF exports. PNG metadata was checked; observed resolution is ~359.99 DPI |

The redesign changes only visualization code and generated visualization outputs. Official raw and normalized AOP records were not edited. The original four PNGs remain available in the archive folder for comparison.

## STEP 02 final closure and STEP 03 audit ??2026-12-11

| Attempt/check | Finding | Resolution/result |
|---|---|---|
| Final review of AOP 12 lower curves | Reciprocal relation curves looked as if they crossed Event 341 | Adjusted only curvature/label placement; rebuilt figures. AOP 12 relation tuples remain unchanged. |
| AOP 48 KER 647 and integrated edge labels | KER 647 and some central integrated labels were not clearly attached to the correct colored arrow | Positioned KER 647 beside 352??18 and aligned labels to AOP-specific arrows; retained existing design. Central integrated area remains comparatively dense and is recorded as a limitation. |
| Full KER provenance validation | Need verify upstream/downstream, evidence, and AOP membership against raw AOP-Wiki | Compared 29 rows against relationship JSON plus each official AOP HTML relationship table. 29/29 passed: AOP 12 8/8, AOP 13 11/11, AOP 48 10/10. Saved `experiment/tables/aop_step02_final_audit.csv`. |
| Workbook preservation and count check | List rows can repeat by schedule and should not be deduplicated | Workbook read-only; retained all 373 rows: Yellow 197, Green 176. Schedule totals agree with `INCB_?섏뾽?덈궡.md`. There are 354 list/code combinations and 19 repeated Yellow IDS code rows across schedules; no full-row duplicates. |
| PUG REST property/xref retrieval | Validate submitted CID and structure identifiers without treating CID presence as proof of identity | Retrieved all 320 distinct supplied CID records successfully; 0 failed batches. Archived property and RN xref JSON plus manifest. Source InChIKey matched the returned CID structure in 340/340 CID-bearing rows. Exact CAS/RN xref matched 304 rows; one populated CAS was absent from the xref despite matching InChIKey and remains under review. |
| Missing-CID candidate lookup | Determine whether the source's 33 blank CID rows have easy single candidates | Queried CAS or full chemical name for 33 rows; no PubChem CID candidates returned. No CID was filled automatically. This result does not prove that PubChem has no related compound. |
| PUG REST property-name mismatch | First script version assumed `CanonicalSMILES`/`IsomericSMILES`, while the actual response used `ConnectivitySMILES`/`SMILES` | Updated request and output fields to preserve the names and meanings actually returned. Re-ran with corrected request and archived the final response set. |
| PUG CAS validation for missing CID | Initial validation marked CAS xref as false when no CID existed to query | Changed this to null/not tested. Missing-CID rows are not treated as CAS conflicts. |
| First dashboard generation | Internal alias `iupac` did not match the source column key; subsequent chart labels had Korean font warnings/crowding | Corrected the key, used English mapping categories, and adjusted tick label angles. Dashboard regenerated as 360-DPI PNG plus SVG/PDF. |
| Record scope/CID reuse | Same CID 16078 appears under a plant material, broad isomer scope, and named THC entry | Added manual scope-review flags. Kept all records and did not treat shared CID as a one-to-one identity assertion. |
| Selection criteria | Need support candidate evaluation without ranking hazard or selecting a compound prematurely | Saved inclusion/hold/exclusion criteria for identity, evidence availability, literature, database joins, AOP applicability, and reproducibility. No toxicity rank, mixture synergy, final substance selection, or STEP 04 work was performed. |

Final observed counts: source mapping labels High (CAS) 304, Medium (name) 24, Medium (synonym) 12, No match 33; source CAS present on 307 rows (289 distinct values), source CID on 340 rows (320 distinct values); 81 rows in the manual review queue (Yellow 76, Green 5; categories overlap). All 373 source rows remain in `chemical_master.csv`. PubChem candidate searches returned no CIDs for the 33 source rows without CIDs. Exact file roles and interpretation are documented in `data/data_dictionary.md`.

Reproduction check: `prepare_chemical_master.py --reuse-latest-api` completed when launched with the user home directory as the current directory, confirming project-root discovery from the script location. `py_compile` succeeded. The dashboard PNG was inspected and has 6081횞3007 pixels at approximately 360 DPI; SVG and PDF exports are present.

Review-file naming clarification: renamed `data/processed/excluded_records.csv` to `manual_review_queue.csv`, added an exclusive `primary_review_category` and explicit `record_disposition=manual_review_pending_not_excluded`, then regenerated the file from the audit script. The primary categories sum to 81; secondary review flags can overlap.

## Final visualization and data audit ??2026-12-11

| Check / attempt | Method | Result |
|---|---|---|
| KER label-to-edge placement | Recomputed label anchors from each directed edge's curve geometry; reviewed AOP 12/13/48 and integrated exports | Labels now sit beside their associated arrows. AOP 13 KER 353 = 381??5, 354 = 381??83, 356 = 382??85, and 357 = 383??85; all directions/evidence are Low in the source CSV. Visual positions match those source relations. |
| Arrow endpoints and reciprocal KERs | Reviewed node-edge intersections and rendered arrowheads; checked exact directed endpoint pairs | Arrowheads remain visible at destination nodes. In AOP 12 and AOP 48, KER 208 (188??52) and KER 207 (352??88) use separate curved arcs and do not pass through another event node. |
| Integrated central label crowding | Increased the display gap between Event 188 and 352 and assigned stable label positions to the central shared/reciprocal KERs | Central labels are separated and preserve AOP ownership and evidence. This is a display-only coordinate change. |
| AOP 48 evidence-level discrepancy | Recounted all 10 AOP 48 rows in `data/processed/aop_kers.csv` | Source rows give High 2 (KER 919, 362), Moderate 6 (361, 364, 208, 207, 363, 634), Low 2 (365, 647). The earlier High 2/Moderate 5/Low 3 figure was a summary aggregation/transcription error. The earlier summary did not identify a specific misclassified row; the row-level source now resolves the count. No source KER record was changed. |
| Heatmap counts | Counted unique Event IDs per AOP from `aop_events.csv` and compared with heatmap membership | AOP 12 = 8, AOP 13 = 10, AOP 48 = 9; audit values are in `summary_figure_validation.csv`. Heatmap roles are also read from the same event/AOP rows. |
| Stacked-bar counts | Grouped `aop_kers.csv` by AOP and evidence level | AOP 12 H/M/L = 2/3/3; AOP 13 = 2/1/8; AOP 48 = 2/6/2. All displayed counts match the audit table. |
| Event-ID Jaccard comparison | Used exact event ID sets from `aop_events.csv` | AOP 12??3: 6/12 = 0.5000; AOP 12??8: 4/13 = 0.3077; AOP 13??8: 2/17 = 0.1176. These quantify Event ID set overlap only, not toxicity, mechanistic similarity, or causality. |
| Single-source figure generation | Re-ran `build_aop_network.py`; confirmed all figures and comparison tables are generated from `data/processed/` CSVs | Networks and the heatmap read `aop_events.csv`; KER edges and evidence bars read `aop_kers.csv`; Jaccard uses exact Event IDs from the event CSV. Applicability/comparison metadata use their corresponding normalized CSVs. No manually keyed Event or KER data was introduced. |
| Pre/post relationship identity | Compared every rendered graph edge against normalized KER tuples (AOP ID, KER ID, upstream ID, downstream ID, evidence) and checked event counts | PASS: AOP 12 8 nodes/8 KERs; AOP 13 10/11; AOP 48 9/10; integrated 17 unique Event IDs/29 AOP-specific KERs. Direction, IDs, ownership, evidence, and dual role for Event 352 are preserved. |
| Figure history | Saved the immediately preceding six-figure set before final label refinement; retained the earlier original pre-redesign set | Prior revision: `experiment/figures/archive_before_final_refinement/` (PNG/SVG/PDF); original pre-redesign PNGs: `experiment/figures/archive_pre_redesign/`. |

The final six figures were regenerated at 360 DPI PNG plus SVG/PDF. These refinements changed only display geometry/label placement and comparison outputs; they did not change the normalized Event or KER source data.

STEP 03 readiness check: copied the four user-provided INCB source files from `the local project/backup location` into `data/raw/incb/` without modifying their contents: Green List PDF, Yellow List PDF, PubChem crosswalk XLSX, and class guidance Markdown. These are staged source inputs only; chemical candidates have not been selected or analyzed.

Repository cleanup ??2026-12-11: removed only generated Python bytecode files in `experiment/scripts/__pycache__/`. Retained the raw AOP/INCB source records, normalized CSVs, scripts, required PNG/SVG/PDF figure outputs, tables, and both figure archives because they support provenance, reproducibility, submission, or the previously requested history.

## STEP 04-1 attempt log ??2026-12-11

| Attempt / issue | Action | Outcome and remaining limit |
|---|---|---|
| Compare database scope before choosing a candidate | Reviewed official API, schema, downloads, source papers and usage-policy pages for ChEMBL, CTD, UniProt, Reactome, ClinPGx, PubMed and AOP-Wiki | Prepared feasibility, identifier-linkage, source-registry and staged collection-plan tables. Findings are documented capabilities, not candidate-specific coverage. |
| CTD official page access | Tried to open CTD batch-query/download pages from the research browser | Browser robots policy blocked the pages. Used current CTD publications for documented scope and access conditions; did not claim a live query or successful download. Recheck live endpoints before STEP 04-3. |
| ClinPGx host documentation conflict | Compared the older host referenced by a cached skill with current API landing/OpenAPI and retirement notice | Recorded `api.clinpgx.org` as current and the previous `api.pharmgkb.org` host as retired. Current API says 2 requests/second and evolving schema; no specific chemical lookup was made. |
| Distinguish evidence from pathway annotation | Designed evidence tiers around chemical-specific event/KER measurement and compatible AOP context | Target binding, gene association, pathway membership, inferred links, orthology and literature-search hits remain contextual unless endpoint-level evidence is reviewed. |
| Preserve STEP 03 data | Checked target filenames and did not run or edit chemical-master preparation | `chemical_master.csv`, `mapping_validation.csv` and `manual_review_queue.csv` were left intact; no source row was removed or changed. |
| Avoid premature biological collection | Kept collection plan phases separate | STEP 04-2 candidate/context decision and STEP 04-3 targeted collection remain not started; no study substance selected and no large data download performed. |

Sources and access dates are recorded in `experiment/tables/source_registry.csv` (reviewed 2026-12-11). `experiment/step04_1_feasibility.md` and the tables describe expected access and known limitations; they do not claim candidate-specific records were found.

## STEP 04-2 attempt log ??2026-12-11

| Attempt / issue | Action | Outcome and interpretation |
|---|---|---|
| CTD official pages were blocked in browser preview during 04-1 | Retried with direct read-only HTTP requests to CTD Downloads and Linking/Batch Query pages | Official downloads page returned HTTP 200; 65 compressed CSV/TSV/XML links catalogued. No full file downloaded. Browser preview limitation is resolved for this environment. |
| Verify CTD use and license | Checked current CTD author publication and official catalog; tested one small Batch Query POST | Non-commercial use is free; commercial downloads require a license per CTD publication. The bounded PCP request returned 162 curated chemical-gene rows/95 unique genes with PMID and organism fields. Bulk redistribution to GitHub was not assessed, so no full CTD archive is staged. |
| Confirm identifier joins in real responses | Used an existing validated INCB PCP row as a technical example; queried ChEMBL, UniProt, Reactome, CTD and ClinPGx by IDs/names as appropriate | Full InChIKey selected CHEMBL275528 for neutral CID 6468. A similarly named hydrochloride record had a different key and was kept distinct. ClinPGx InChI exactly matched the source master; Reactome returned nine protein-to-pathway records. |
| Check literature linkage | Queried PubMed with a bounded search and resolved two PMIDs already returned by CTD | Search returned 206 hits; two citation records were resolved. No full-text review occurred, so the papers remain leads for STEP 04-3. Query hit count is not evidence quality. |
| LINCS live API test | Tried one legacy LINCS Portal entity endpoint with a 12-second timeout; consulted current NIH LINCS workflows for alternate access routes | Endpoint timed out. Recorded `ACCESS_FAILURE`, not `NO_RESULTS`. L1000/API/S3/GEO capabilities are documented; exact PCP signature/model coverage remains unknown. LINCS classified as conditional exploratory context only. |
| Reactome endpoint path | First tried a query/mapping route without the required `/pathways` suffix, which returned 404; consulted API mapping documentation and retried the documented protein-to-pathways route | Corrected route returned HTTP 200 and nine human pathways. The initial 404 was a request-path error, not absent Reactome coverage. |
| Separate identity and evidence availability | Kept the original selection criteria table intact and added a two-axis companion table | Identity pass/hold is independent of source coverage. Timeouts/errors stay unknown; only completed zero-hit queries can be labelled no result. No completed query had zero hits in this probe; no unexplained primary-chain ID conflict was found. |
| Preserve project scope | Did not alter any STEP03 processed master or review queue; used PCP only for linkage demonstration | No substance was selected and no STEP 04-3 collection started. AOP 12/13 developmental and AOP 48 adult contexts remain separate; no toxicity ranking or synergy interpretation was performed. |

The rubric filename was searched again in the project and available student folders, but `?곗씠?곕쭏?대떇-梨꾩젏湲곗???txt` was not located. The professor's project-review PDF remains the available assessment source; a direct comparison to the missing text file is still not possible. Sources and retrieval dates are in `experiment/tables/source_registry.csv`; probe responses are in `data/raw/step04_2_probe/`.

STEP 04-2 project continuation note: the limited linkage demonstration shows that exact identifier joins can work for one already validated example, but it does not establish candidate coverage, AOP causality, or final scope. The standalone rubric text file remains missing; the crosswalk uses only the rubric summary the user already provided. Await user review before STEP 04-3.

## Official rubric audit ??2026-12-12

The user said the rubric was in the project root; filesystem inspection found the original under `experiment/`. Moved it to the requested root location without editing its contents; SHA-256 was unchanged (`143F8477CE8C47BE76B6F6B91038717D7D6573624620A5A2C460DDFF38716A`). Read the complete 4,206-byte UTF-8 text and updated `experiment/tables/rubric_scope_crosswalk.csv` against its actual requirements.

| Rubric area | Current evidence | Status / gap |
|---|---|---|
| Database diversity, 20 | INCB/PubChem master, AOP-Wiki data and bounded multi-DB technical probe | Partial; no approved-substance dataset |
| Cross-DB connections, 20 | Audited AOP Event/KER network and tested exact-ID joins | Partial; no integrated candidate evidence table |
| Matplotlib visualization/readability, 20 | AOP network set and STEP03 chemical data-quality dashboard | Partial; biological candidate-specific visuals pending |
| Solar Pro4 Skill and report reproducibility, 20 | Processing scripts and provenance exist | Not met; Git repo, skill, report builder, Solar Pro4 report and conclusion comparison remain absent |
| Psychiatric disease and individual adverse-effect variability, up to 20 | Access feasibility assessed | Not met; candidate-level psychiatric/PGx appraisal absent |
| Concision bonus and maximum length | No report exists | Not assessable; final report must be <=20 pages, preferably concise and figure-led |
| Required report content: databases, joins, combination/synergy rationale, credible external sources | Data schemas and a technical join example exist | Not met as report content; requires approved scope, source appraisal and final writing |

The combination/synergy criterion is bounded by the course and project safety purpose: review only already reported combinations in credible literature after scope approval; do not recommend new combinations, rank toxicity, or optimize toxic effects. If valid mixture-experiment evidence is absent, label synergy indeterminate. The final report must be English DOCX/PDF; other project documentation may be Korean. Redistribution terms must be checked before uploading database extracts to public GitHub.

No research substance was selected and STEP 04-3 was not started. The rubric source is now at the project root. Detailed requirement-to-evidence mappings are in `experiment/tables/rubric_scope_crosswalk.csv`.

## Rubric-led plan redesign ??2026-12-12

| Work | Result |
|---|---|
| Preserve prior state | Copied the pre-redesign `research_plan.md`, `PROJECT_STATUS.md` and `rubric_scope_crosswalk.csv` to `experiment/archive/plan_before_rubric_redesign_20261212/`. Existing raw/processed data, scripts, API responses, validation tables and figures were not deleted or regenerated. |
| Reconcile scoring guide and class guide | Read the original root rubric and `INCB_?섏뾽?덈궡.md`. The design now maps every scored item and required report section to concrete analysis, inputs, outputs, visualization and a completion test. |
| Shift remaining work to scored analysis | Proposed chemical-centered and outcome/disease-centered evidence axes, linked by official IDs and literature references; defined existing-interaction review, psychiatric/PGx work, Matplotlib outputs, Solar Pro4 report generation and conclusion-level reproducibility. |
| Preserve scope and safety | AO 341 remains the proposed focal outcome; AO 352 and psychiatric outcomes are secondary. AOP 12/13/48 are proposed as context-matched overlays, not universal filters. This scope change is pending user approval. No chemical or interaction case selected. No toxicity ranking, new harmful-combination search or toxic-strength optimization. |
| Audit submission structure | Confirmed `data/` and `experiment/` exist, while `skill/`, `report/` and Git repository metadata are absent. These are future deliverables, not created in this planning-only step. |
| Create planning artifacts | Added `rubric_execution_matrix.csv`, `report_blueprint.csv`, `revised_remaining_steps.csv`; replaced `rubric_scope_crosswalk.csv` with the source-based crosswalk. The new report page budget totals 12 pages, within the 10??2 target and 20-page maximum. |

No database/API queries, candidate selection, or STEP 04-3 collection were performed during this redesign. The next action is the user's decision on outcome scope, interaction-case requirement, candidate/shortlist process, and applicability context.

## Candidate shortlist appraisal ??2026-12-12

| Check | Action | Result / limit |
|---|---|---|
| Identity evidence | Joined `chemical_master.csv` and `mapping_validation.csv` by exact `source_record_id`; checked `manual_review_queue.csv` | Cocaine NC 004, PCP PP 005, and methadone NM 002 each show `CID_and_CAS_RN_match`, CAS/InChIKey agreement, and no manual-review row. This is identity validation only. |
| PCP co-exposure case | Reviewed PubMed PMID 28648819 abstract and citation | Mouse model: one PCP exposure at P7, then sub-acute ?9-THC P55??0; potentiated NOR/MWM and schizophrenia-related behavioral results are reported. Abstract-level appraisal does not establish formal synergy/additivity. Green PT 002 remains flagged for isomer/scope review; it was not substituted for the paper-defined THC exposure. |
| Cocaine/ethanol alternative | Reviewed PubMed PMID 14636972 abstract and citation | Controlled crossover in ten healthy volunteers; the paper reports measured cocaethylene formation. Classed as a directly observed PK interaction case, not as a formal synergy test or AO 341 outcome. |
| Methadone PGx option | Reviewed CPIC guideline PMID 38863207 and current official methadone labeling | CYP2B6 PK variation is discussed, but the guideline does not support genotype-based change to standard prescribing. Benzodiazepine warning is class-level; no specific methadone?밺iazepam study was verified in this shortlist. |
| Scope control | Did not query candidate-specific ChEMBL/CTD/Reactome/ClinPGx/Open Targets or download bulk records | STEP 04-3 remains unstarted; candidate-specific biological coverage is unknown, not absent. |
| Deliverable | Wrote `experiment/tables/candidate_shortlist.csv`; updated research plan and project status | Recommended PCP + study-defined ?9-THC as primary candidate case, cocaine + ethanol as alternative, methadone as optional PGx auxiliary. Await user selection. |

Sources reviewed (accessed 2026-12-12): [PMID 28648819](https://pubmed.ncbi.nlm.nih.gov/28648819/); [PMID 14636972](https://pubmed.ncbi.nlm.nih.gov/14636972/); [CPIC PMID 38863207](https://pubmed.ncbi.nlm.nih.gov/38863207/); [FDA methadone label](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/017116s048lbl.pdf).

## STEP 04-3 targeted collection and integration ??2026-12-13

| Work / issue | Action | Result / limit |
|---|---|---|
| Preserve validated identity | Read existing chemical master, mapping validation and review queue using exact INCB source record IDs | PCP PP 005, cocaine NC 004 and methadone NM 002 each retained exact validated CID/CAS/InChIKey state; no master or STEP 03 source row edited. |
| Resolve published partners | Queried PubChem by name for paper-defined ?9-THC and ethanol, then exact full InChIKey against ChEMBL | Five ChEMBL chemical forms returned. THC was kept as the paper-defined entity; Green PT 002 was not assumed to be exact ?9-THC. |
| ChEMBL activities | Retrieved exact-structure molecule records and paged candidate activity rows; then resolved a bounded subset of target/assay metadata | 4,488 activity rows, 254 target IDs and 1,758 assay IDs represented. Activity records cover varied assay endpoints and species. An initial full detail loop was stopped after it proved too large; raw activity pages were retained and detail collection was bounded. |
| CTD chemical-gene | Used official Batch Query with report cgixns for five query entities | 32,788 rows total: PCP 162, cocaine 2,885, methadone 73, THC/Dronabinol query 5,854, ethanol 23,814. Rows preserve chemical IDs, Gene IDs, organism and PMID. |
| CTD chemical-disease | Verified supported curated report diseases_curated and queried the same five entities | 1,014 rows / 700 disease IDs. PCP 11, cocaine 497, methadone 124, THC/Dronabinol 105, ethanol 277. Disease terms such as schizophrenia are curated associations, not causation. |
| Target, protein and pathway links | Mapped measured ChEMBL targets to components, exact UniProt accession records and Reactome memberships | Five target protein accessions and 16 Reactome mapping rows / 12 pathway IDs. Five exact NCBI Gene ID?밬niProt joins were added where IDs matched. Target details were bounded; broader 254-target resolution remains incomplete. |
| PubMed | Ran five topic searches (up to 100 each), resolved fixed case/guideline PMIDs and saved three abstracts | 483 distinct citation records. Search result presence is not equivalent to appraisal; three fixed sources received structured abstract/guideline appraisal. Full text was not reviewed. |
| ClinPGx and Open Targets | Queried candidate chemical records/annotations and resolved target disease associations | No normalized ClinPGx PGx annotation rows; methadone name query explicitly returned no matching criteria. Open Targets produced no matching CNS disease rows in the bounded target set. These results are not interpreted as absence of PGx or disease association generally. |
| Interaction classification | Compared study exposure order, endpoints and claims | PCP?뭈HC is a sequential mouse exposure with reported potentiation; formal synergy/additivity remains unclassified. Cocaine+ethanol has direct measured PK interaction evidence (mean 17짹6% cocaethylene formation in PMID 14636972), not a formal synergy test. Methadone CYP2B6 guideline preserves the conclusion that genotype does not support a standard prescribing change. |
| AOP applicability | Reused STEP 02 Event/KER and condition tables; checked whether the core sequence warrants mapping | No complete AOP 12/13/48 chain asserted. Single neonatal PCP followed by sub-acute early-adult THC does not establish chronic developmental co-exposure or full event-level compatibility. |
| Analysis outputs | Generated source/evidence tables and Matplotlib charts from normalized data | 38,848 evidence rows; 18,522 linkage rows; figures entity_database_coverage, chembl_endpoint_counts and ctd_species_context. Counts are records, not effect sizes, toxicity estimates or probabilities. |

Reproduction entry points: experiment/scripts/collect_step04_3.py; resolve_step04_3_targets.py; collect_ctd_disease_step04_3.py; analyze_step04_3.py; curate_step04_3_literature.py. Raw responses/errors are stored under data/raw/step04_3/. Structured counts and database statuses are in data/processed/step04_3/analysis_summary.json, unique_identifier_summary.csv, experiment/tables/step04_3_database_coverage_status.csv and step04_3_data_sources.csv.

## STEP 04-3 FINAL AUDIT ??2026-12-13

| Audit item | Action | Result / limit |
|---|---|---|
| Preserve and count existing data | Audited saved CSVs, API raw responses, source scripts and manifests offline | 4,488 ChEMBL activity records; 254 target IDs; 32,788 CTD chemical-gene records; 1,014 CTD disease records; 483 PubMed citation records. No broad source redownload. |
| Explain ChEMBL-to-UniProt gap | Compared activity universe, target type metadata, bounded target-component responses, UniProt accessions and Reactome mapping | 254 is the complete activity-table target-ID count, not a count of protein targets. Saved metadata: 2 ORGANISM, 1 UNCHECKED, 5 SINGLE PROTEIN, 246 unresolved. Five UniProt accessions were representative measured CNS pharmacology targets. Reactome has 16 memberships / 12 pathways. |
| Check CTD skew and duplicates | Counted genes, PMIDs, species, action fields and exact duplicate full records by query entity | Ethanol accounts for 23,814/32,788 (72.6%); 0 exact duplicate rows. The volume reflects corpus/query coverage, not toxicity. CTD batch rows do not provide enough assay context to classify every row as direct versus inferred without paper review. |
| Validate evidence/edge generation | Rebuilt evidence and linkage outputs from normalized data; counted source classes, IDs and duplicate endpoint triples | Evidence 38,863 rows; edges 18,543. No duplicated endpoint triple. Rows are source records/relations, not independent experiments. AOP references were corrected to retain source AOP in IDs and metadata. |
| Resolve Open Targets zero | Inspected UniProt raw records and found parser looked for ENSG in transcript xref ID instead of GeneId property | Corrected parser; one bounded GraphQL request across six ENSG IDs derived from five accessions returned 15 selected CNS target-disease associations. This is not chemical causation. |
| ClinPGx | Inspected saved API JSON and HTTP error text; no extra query | 0 normalized PGx rows; methadone semantic no-match plus HTTP 404 endpoint/parameter attempt. CPIC guideline used instead; no claim of absent literature. |
| Disease-centered coverage | Screened existing CTD disease terms and retained bounded PubMed/AOP records | 12 learning/memory/cognitive rows (3 IDs), 5 neurodegeneration-related rows (2 IDs), 17 psychiatric-term rows (6 IDs). Curated associations do not prove clinical causation. |
| Literature | Reviewed saved abstracts and official CPIC full guideline | PCP?뭈HC sequential animal exposure and cocaine+ethanol human PK are distinct cases; neither supports formal synergy/additivity classification here. |
| Execution effort | Reviewed manifest, summary, status CSVs and attempt log without timing reruns | 48 collection manifest entries, 18 target/protein/pathway status records, and 1 Open Targets batch. Per-call elapsed times and retry counts were not recorded and are not estimated. |

Files created: final audit script/report and six requested audit tables. Existing raw data retained; normalized evidence and link tables were regenerated only to fix AOP attribution and include the bounded Open Targets results.
| CTD PMID/evidence identifier correction | Inspected composite PubMedIDs and evidence_id collisions in existing CTD records | CTD stores multiple PMIDs with pipe delimiters; unique PMID count corrected from the earlier 2,051 token tally to 1,516 actual IDs. CTD evidence row IDs now use stable SHA-256 keys over the returned relation fields; evidence table has 38,863 unique IDs. No source records deleted. |
| AOP source attribution | Added source AOP, role and KER endpoints to AOP evidence rows; scoped evidence IDs by AOP | 56 AOP Event/KER reference rows now have 56 unique evidence IDs. Shared Event IDs remain distinct by AOP. |
| Reproducible audit | Added `audit_step04_3_final.py` and generated the seven requested audit outputs | Offline audit completes from staged tables/manifests. It checks source counts, CTD row quality, linkage uniqueness, bounded failures, disease coverage and literature access level. |
| STEP 04-3 disposition | Compared source traceability, errors, coverage bias and outstanding supplementary database issues against the exit criteria | Audit complete with limitations; STEP 05 may begin. No chemical ranking, risk probability, synergy, or new harmful-combination search was performed. |

## ChEMBL target metadata supplement ??2026-12-13

| Work / issue | Action | Result / limit |
|---|---|---|
| Resolve 254 Target IDs | Sent one ChEMBL REST request using the comma-separated `target_chembl_id__in` filter (`limit=1000`) and retained the raw JSON | HTTP 200; 254/254 requested IDs returned; 0 retries. Raw response and request URL/date are recorded in `data/raw/step04_3/chembl/all_activity_target_metadata_batch.json` and `experiment/tables/chembl_target_metadata_query_log.csv`. |
| Target components and species | Normalized ChEMBL target type, organism, taxonomy ID, component IDs/types/descriptions, and accessions | 195 targets reported component metadata; 59 did not. All 254 basic target records were returned; missing component fields are `NO_COMPONENT_REPORTED`, not API failure. Seven lacked organism/taxonomy values. |
| Compare old UniProt subset | Compared component accession set for the five existing SINGLE PROTEIN target IDs with `uniprot_proteins.csv` | Exact same five accessions: CNR1, CNR2, SERT, DAT, and OPRM1. Their relevance is case-specific and does not establish a complete target set. |
| Reassess scope | Joined target metadata to ChEMBL activity counts and case entity IDs; generated row-level include/hold/exclude-from-network decisions | Flagged six PCP/NMDA target records, mouse CNR1/CNR2, and human CYP2B6 as STEP 05 candidates. Multi-subunit complexes and non-matching species remain explicitly held. No target was ranked by toxicity or mixture risk. |
| Preserve scope | Did not collect deeper UniProt/Reactome/CTD/Open Targets records for the other targets | This work is limited to ChEMBL basic metadata and selection rationale; STEP 05 can proceed. |


## STEP 05 integrated analysis ? 2026-12-13

| Work | Action | Result / limit |
|---|---|---|
| Reuse and scope | Read staged STEP 04-3 data and existing target/AOP/case audits | No new database/API collection. AO341 primary; AO352 supplemental; psychiatric/PGx bounded support. |
| ChEMBL context | Joined activities to target metadata and selection audit by Target ChEMBL ID; assay details by Assay ChEMBL ID | 4,488 rows, 254 targets. Human/mouse/rat target-annotated records: 755/229/2,931. Only 3 assay IDs contain detailed assay-organism metadata; target species was not substituted. |
| Endpoint handling | Summarized within endpoint type, units, relation, assay type and target-species strata | Created activity context and coverage tables; no potency pooling, toxicity ranking or mixture score. |
| Outcome axis | Summarized staged CTD disease terms using explicit keyword categories; source records retained | AO341-related 12, AO352-related 5, psychiatric-term 30 records. Heuristic term screen only, not outcome validation or causal evidence. |
| Case assessment | Reused three approved literature appraisals and CPIC summary | PCP?THC remains sequential mouse potentiation with synergy/additivity unresolved; cocaine+ethanol is direct PK evidence; methadone/CYP2B6 guideline does not support genotype-based standard prescribing changes. |
| Visualization/reproducibility | Added `experiment/scripts/analyze_step05.py`; exported four figures as 320-dpi PNG and PDF | Script reads staged files only and makes zero API requests. |
| Limitations | Recorded assay metadata sparsity, CTD keyword uncertainty, abstract-level PCP appraisal and absence of patient-level PGx data | Missing/query-limited records are not treated as biological absence. |

| CTD AO352 count discrepancy | Compared the earlier audit summary with the STEP 05 name-keyword screen | STEP 05 keyword rules yield 2 rows (Alzheimer/Huntington terms); the earlier 5-row count used a different screen. Kept both scoped results distinct; neither is disease incidence or causality. |

| Target shortlist traceability | Added a per-target activity snapshot for existing anchors and metadata-audit priority candidates | Preserved original inclusion rationale; adds record/entity/endpoint coverage for review, not a potency or risk ranking. |


## STEP 05 supplemental instructions and closure - 2026-12-13

| Work | Action | Result / limit |
|---|---|---|
| Psychiatric and pharmacogenomic supplement | Reused staged CTD, Open Targets, PubMed and CPIC evidence; no new collection | Summary tables retain disease/gene/target associations and CPIC methadone/CYP2B6 interpretation. ClinPGx normalized candidate annotations remain 0; no individual probability estimated. |
| Visualization completion | Reused the existing STEP 05 figures and aggregate tables; organized canonical outputs into requested folders | Six core figures plus one supplemental CTD screen are saved as 320-DPI PNG and vector PDF; figure aggregates and network nodes/edges are CSV. No unsupported edges or toxicity-strength encodings added. |
| Reproducibility and status | Kept offline script as the entry point; updated current status, plan and rubric crosswalk | `analyze_step05.py` reads staged files and makes zero API calls. STEP 05 complete; STEP 06 and Solar Pro4 report generation remain pending user review. |
| Summary document cleanup | Replaced corrupted punctuation in the STEP 05 analysis note and aligned output paths/counts | Semantic content retained; interaction labels remain indeterminate where formal additivity/synergy methods are absent. |

## STEP 05 final refinement and reproducibility audit ??2026-12-13

| Work / issue | Check or change | Result |
|---|---|---|
| Figure reproducibility | Reran `python experiment/scripts/analyze_step05.py` from the project root using staged inputs only | Success; zero API calls. Counts remained 4,488 activity rows, 254 target IDs, 80 graph nodes and 123 graph edges. |
| Target-type/scope reconciliation | Compared figure CSVs and source metadata/selection audit | 254 unique target metadata rows and 254 unique selection rows; target-type species totals and five selection buckets each sum to 254 (5, 9, 18, 57, 165). |
| Network edge accounting | Counted unique directed endpoint pairs in `integrated_network_edges.csv` by evidence source and relationship | 123 unique directed edges: ChEMBL 27; ChEMBL/UniProt component 28; UniProt 5; Reactome 16; CTD chemical-gene 7; CTD chemical-disease 22; Open Targets 15; validated chemical identity bridges 3. No plotting-only edge was introduced. |
| Case matrix readability | Replaced long clipped strings with concise statements copied from the staged case appraisal and CPIC summary; corrected case-ID mapping in the figure builder | All three cases render with PMID, study design, observed result, review level and limits. PCP sequence remains distinct from simultaneous/chronic exposure; formal synergy/additivity remains unclassified. |
| Interaction evidence export audit | Compared exact `case_id` values in the staged literature CSV with the classification mapping | Found two legacy mapping keys did not match the staged cocaine and methadone IDs; corrected them. Export now labels cocaine as direct PK evidence (not an AO341 synergy test) and methadone as PGx variability, with its full-guideline review level. Core result counts did not change. |
| Integrated network labeling | Wrapped full target/protein/pathway names; retained ChEMBL, UniProt and Reactome identifiers; explicit unavailable protein-name label; complex/family marker | Identifiers and evidence classes are distinct. Dense overview is suitable for landscape appendix, not a reduced single-column figure. |
| Output rendering | Visually inspected case matrix, target scope and full network; checked every figure's PNG metadata and PDF signature | Seven PNGs report ~320 DPI; all seven PDFs have `%PDF-1.4` headers. Remaining full-network density is documented. |
| Bounded source check | Checked official PubMed records for the two interaction papers and the official CPIC guideline PDF | PCP and cocaine remain abstract-level in this review; CPIC full guideline was accessible and reviewed. It confirms CYP2B6-related PK variability but no standard genotype-based prescribing or ECG-monitoring change. No full-text/statistical reanalysis was attempted for the two papers. |
| Scope and status | Updated analysis summary, project status, plan and this log | STEP 05 final refinement complete; STEP 06 remains unstarted pending user review. |



## STEP 05-FINAL independent audit ??2026-12-13

| Audit task | Verification | Result / limitation |
|---|---|---|
| Rubric | Read root rubric and compared actual artifacts with criteria | No invented score. Skill/report are pending; database/linkage/visualization and bonus analyses partial. |
| INCB/PubChem | Recounted source workbook, master, validation and review queue | 373 records preserved; 81 review rows retained, not excluded; 33 CID missing. |
| ChEMBL | Recounted activity, target metadata, species and detailed assay joins | 4,488 activities, 254 targets. 755/229/2,931/573 grouped by target organism; only 3 assay-organism detailed joins. |
| Integrated evidence | Recounted evidence, linkage, graph and duplicate rows | 38,863 evidence; 18,543 linkage rows, no exact duplicates; 80 nodes/123 unique directed edges. Edge types are not causal evidence. |
| AOP | Rechecked saved source-vs-CSV audit | 29 KER checks all pass; no case-specific official Event/KER chain asserted. |
| Literature | Read staged appraisal and review-level fields for three cases | PCP?뭈HC abstract-level sequential mouse case, synergy/additivity unclassified; cocaine+ethanol PK; CPIC methadone PGx. |
| Figures | Visually opened all seven STEP05 figures plus AOP networks, dashboard, heatmap and stacked bar; checked related CSV tables | Case/AOP context figures usable; full network too dense at A4; endpoint rat labels crowded; coverage figures are not biological effect measures. |
| Reproducibility | Ran copied STEP05 code in unique temporary project | Initial minimal copy missed chemical_master.csv and aop_scope_notes.csv; after including all declared inputs run exited 0, zero API calls. JSON plus 8 key CSVs exactly matched; originals untouched. |
| Dependencies/package | Inspected runtime, requirements, paths and root tree | Local seaborn 0.13.2 exists but is undeclared. No clean install/other OS test; no README, .git, Skill, report or license manifest. |
| Disposition | Classified concerns | CONDITIONAL PASS; constraints must be carried forward. STEP06 not started, awaiting user. |

Historical CTD AO352 keyword totals differ (current figure-data screen=2; prior screen=5 under different rules); the current screen must be named in reporting.


## STEP 05-FIX ??final refinement and cleanup (2026-12-13)

- Created a full pre-cleanup copy outside the repository at `the local project/backup location` (399 files at snapshot time; 93,285,827 bytes).
- Recomputed the requested record counts from saved files: 373 chemical-master rows, 81 review-queue rows, 4,488 ChEMBL activity rows, 254 activity-linked Target IDs and metadata records, 38,863 evidence rows, 18,543 linkage rows, full graph 80 nodes/123 edges, and 29 AOP KER audit rows. All match the final audit reference values.
- Reviewed PMID 28648819 and 14636972 at abstract level; no lawful full text was accessed. PMID 38863207 CPIC guideline was already full-text reviewed. Added PMID 32163506 (PLOS ONE, PMC7067407) as a full-text adult-rat context comparison. It is a different species/model/timing and is not a direct replication or contradiction.
- Regenerated two 320-DPI PNG/vector PDF figures from saved data. Visual inspection found the independent adult-rat contextual study was visually linked as if it continued the focal mouse sequence. Changed the figure code so the context study is disconnected and the focal observation-to-AO341 relevance is dashed. Long node labels are wrapped. No source network edges were changed.
- Removed 64 obsolete/temporary files in the cleanup pass (historical duplicate archives, SVG duplicates where PNG+PDF exist, temporary inspection outputs, and bytecode). The current repository file count after generated cleanup register is recorded in `repository_cleanup_summary.csv`; exact removed paths are listed there. Source datasets, canonical processed data, scripts, core figures, and audit records were retained.
- First attempt to invoke pip with a Korean path through CMD failed due to console argument encoding; reran through Python subprocess with a Unicode Path, successful. Installed declared requirements in a new Python 3.14.7 venv.
- Ran both analysis and figure scripts from an isolated project copy. Both exited 0; analysis summary reported `api_calls=0`; six key outputs (JSON and CSVs) were byte-identical with the source project.
- No Linux/WSL run was available/performed. Public redistribution permissions for bulk CTD data and abstract payloads remain unconfirmed; do not represent the repository as cleared for public redistribution.
- STEP 06, SKILL.md, Solar calls, final report, and GitHub upload were not started.


## Instructor source recovery and final figure correction (2026-12-14)

- The project root lacked the review PDF and example ZIP, but both were found in the local Downloads folder; `INCB_?섏뾽?덈궡.md` was already preserved under `data/raw/incb/`. Read the course guide, the 19-page project review PDF, and the example ZIP Skill. The rubric's common-node heuristic was recorded as an interaction-candidate heuristic only; it does not override this project's restriction on claims of synergy, additivity, causation, or toxicity increase without appropriate direct evidence.
- The local review PDF and example ZIP were not copied into the public-facing project; their exact roles and redistribution uncertainty are recorded in `report_input_manifest.csv`.
- Final evidence-map edit removes any connector between the focal neonatal-mouse study and the independent adult-rat context study. The only solid focal link is exposure to observed result; interpretation and evidence boundary are explicitly dashed. AO352/psychiatric screens are labelled supplemental association evidence, not endpoints in the focal study.
- Re-ran source and final-copy analysis after the last figure-code edit; all six checked result/source tables match byte-for-byte.
- Checked no missing paths in the final figure register or repository manifest, no drive-rooted absolute paths in Python scripts, and no literal credential patterns. WSL has only the Docker Desktop distro and the Linux engine was unavailable, so Linux execution remains NOT TESTED.


## Approved-case common-node integration (2026-12-14)

- Reused the full saved network and activity table to verify two identifier-level overlaps within the already approved PCP/?9-THC case: target CHEMBL218 and NCBI Gene 1268 (CNR1).
- PCP has two ChEMBL target-organism human functional AC50 records at CHEMBL218, each reported `>30,000 nM`; THC has 34 records at that target across heterogeneous endpoints. The corresponding assay organism and directly comparable assay conditions are not available. These are target overlap records, not a mixture test.
- The CNR1 connection is through CTD (PCP chemical D010622; one record cites PMID 28648819 in mouse context) and ChEMBL target ??UniProt P21554 ??Gene 1268 for THC. This does not count the same paper/database cross-references as independent studies and does not establish matched direction or causality.
- Added a report-use summary and exact assay-row export, updated the shared-target node label and caption in the database integration figure, and added common-node claim limitations to the claim/rubric registers. Full source network remains 80 nodes/123 edges; the selected figure subset is 12 nodes/12 edges.


## Final clean-copy run and source-table verification (2026-12-14)

- After adding the CHEMBL218/CNR1 overlap and correcting the literature-source table dependency, ran both scripts in a new isolated copy. Both exit codes were 0; `api_calls=0`; 10 key JSON/CSV outputs matched byte-for-byte.
- Verified `case_evidence_source_data.csv` contains all four appraised records including PMID 32163506; the evidence-map figure data also retains the contextual paper.
- Final compact network has 12 nodes/12 selected source-supported edges; complete network remains 80/123.


## STEP 05-SIMPLIFY ??report figure and finding compression (2026-12-14)

- Reviewed the professor example ZIP (README, example Skill, network builder, AOP CSVs and attempt log). It uses one question-focused figure, a small evidence trace, clear KER direction/evidence labels, explicit missing/uncitable records, and keeps data/code/Skill/report reproducible. The project did not imitate its one-database scope or common-node result.
- Inspected the two STEP 05-FIX report figures. Their mapping/association semantics and study boundaries were scientifically cautious, but the identifier graph was visually oversized and inline edge labels overlapped node text; the multi-case evidence map was too large and edge labels overlapped.
- Built a compact identifier framework and a three-panel evidence map with Matplotlib. Initial render exposed overlapping edge labels; removed inline labels, separated the citation callout, and moved relation semantics to short legends plus trace CSVs. Re-opened final PNGs and confirmed labels and connectors are legible.
- Kept all three case panels disconnected. The PCP/THC panel distinguishes sequential mouse exposure, reported behavioral result, AO 341 interpretation and formal synergy/AOP limits. Cocaine?밻thanol remains an independent human PK comparator; methadone/CYP2B6 remains an independent PGx panel.
- Added table1 database extraction summary, table2 five bounded claims, table3 selected attempts, and figure node/edge source tables. Full 80-node/123-edge network and all earlier source data remain unchanged.
- Verified stored AOP-Wiki metadata: AOPs 12/13/48 show OECD/WPHA Endorsed in the 2026-12-11 snapshot; their context differs (12/13 chronic developmental NMDAR antagonism; 48 adult agonist overactivation). Endorsement is not a chemical-specific AOP claim.
- No new database calls, bulk collection, or deletion occurred. Public redistribution permissions remain conditional; Linux was not tested.
- Re-ran the simplified generator in the isolated Python 3.14.7 environment using a project copy: exit code 0, zero API calls, both PNGs and all six CSV products byte-identical. Vector PDF byte streams differed; pixel parity of the copy PDFs was not tested. Marked older STEP05-FIX images as retained historical outputs, not current body figures. No files deleted in this step.

### Final figure QA correction ??2026-12-14

- Visual inspection found the Figure 2 clinical-boundary text extending past its node and malformed text characters in several labels. Increased the node height, shortened the sublabel, replaced malformed characters with plain English, and rendered again. Final PNG inspection showed the text inside its boxes and no malformed glyphs.
- Found that the new figure-review rows had values shifted across columns. Rebuilt the rows with explicit placement, purpose, node/edge counts, source data, trace table, omitted content, and causal-interpretation fields; verified the imported CSV values.
- Isolated-copy rerun of the latest script exited successfully without API calls. Both PNGs and six CSV outputs matched exactly; two PDFs differed at binary level and were not pixel-compared.
- Verified current source counts against saved CSVs (373, 81, 4,488, 254, 38,863, 18,543, full graph 80/123, AOP KER 29). No original source data or scientific conclusion changed; no files deleted.
- Also extracted the instructor example DOCX text and reviewed the PDF (2 pages): concise question, extraction summary, identifier method, one focused figure, results, attempts, limitations, and itemized references. It explicitly labels itself a format demonstration, not a scientific finding. No example files were modified or copied into this project.

### Body figure rebuild after instructor-example review (2026-12-14)

- Reworked the report-body candidates to follow the instructor example's event/KER reading pattern: rounded event boxes, upstream-to-downstream arrows, KER IDs, and evidence-level encoding.
- Generated AOP 12 core pathway, separate AOP 13/AOP 48 context comparison, and a focal sequential mouse-study evidence map from saved data. Corrected arrow clipping, reciprocal Event 188/352 arcs, KER label positions, panel decoration overlap, and an annotation that crossed evidence lines.
- Visually reopened all three final PNGs. Event/KER labels and captions render; the three literature/DB/AOP contexts are not represented as one causal chain. Output is 320-DPI PNG plus PDF.
- Re-run completed with source assertions: 27 event rows, 17 unique Event IDs, 29 KER rows, 2 PCP/CNR1 assay rows, 34 dronabinol/CNR1 records. No API calls or source-data edits; previous figure sets were retained.
- Remaining design limitation: AOP comparison is wide and intended for landscape placement; Figure 3 summarizes an abstract-level appraisal rather than a full-text reanalysis. Await user review before STEP 06.


## STEP 05-VISUAL-FINAL - 2026-12-14

- Reviewed the professor example project/skill and current figure generator, data tables, AOP source CSVs, final audits and report-input manifest.
- First render exposed label/box collisions in the integration and evidence figures and crowded AOP legend text. Replaced long prose in Figure 4 with a compact evidence-tier matrix; abbreviated Figure 1 labels; moved AOP12 to a vertical sequence and separated its reciprocal KER arcs.
- Preserved source data and older figures. The latest four body figures are under `experiment/figures/final/`; no destructive cleanup was performed.
- Recomputed species coverage from stored ChEMBL activities: Human 755 (16.8%), Mouse 229 (5.1%), Rat 2,931 (65.3%), Other/Unknown 573 (12.8%); total 4,488. Counts represent target organism, not assay organism or effect magnitude.
- Verified AOP12's 8 Event rows and 8 KER tuples against source CSVs, including KER 208 and 207 between Events 188 and 352. Event 352 retains KE/AO display.
- Verified final figure source tables: Figure 1 has 11 nodes / 7 displayed relations; Figure 3 has 8 events / 8 KERs; Figure 4 has 4 evidence rows and no causal edges.
- Built and inspected a temporary A4 PDF at 16.5 cm figure width. Reduced text collisions; fine details remain small in the method and evidence figures, so captions/source tables should carry details.
- Recreated an isolated Python 3.14.7 environment from `requirements.txt` and reran `build_step05_visual_final.py`; it completed with no API calls and expected counts. The displayed literature THC term was not equated with the broader INCB THC entry. Actual Linux/WSL run and reuse-license review remain open.


## STEP 05 FINAL VISUALIZATION REFINEMENT (2026-12-14)

- Scoped the existing Matplotlib generator with `--figures` so only requested panels are regenerated; executed Figures 3 and 4 only. No database/API requests were made.
- Figure 3: reconciled all source AOP12 Event/KER records; corrected Event 352 to its AOP12 role, AO. Preserved all 8 Events and 8 directed KERs with source evidence levels. KER 208/207 are now visibly separated. Added interpretive biological-scale tags with an explicit note that these are not official AOP fields.
- Figure 4: first render revealed cell text collisions. Added deliberate line wrapping, adjusted type size and row layout; rerender showed no text overlap or clipping. The table uses four concise evidence categories and retains the original scientific boundaries.
- Figure 1/2 PNG and PDF hashes were compared with pre-task hashes; all match exactly. Revised PNGs were confirmed at 340 DPI; vector PDFs contain drawing objects and text. A4 proof pages were rendered at 16.5 cm figure width and reviewed.
- Scientific conclusion, data counts and study interpretation were not changed. Linux compatibility and public redistribution terms remain unresolved.


## Figure 3 arrow-legibility refinement (2026-12-14)

- The short vertical edges did not show dashed/dotted patterns clearly at report scale. Replaced mixed line patterns with the requested solid-arrow design and retained teal/orange/purple evidence colors. Added the evidence word beside each KER ID and changed the legend to solid lines.
- Rendered Figure 3 alone, inspected the PNG and vector PDF, and reviewed A4 color and grayscale proofs. All eight source KER IDs, directions, levels and eight Events remain unchanged; Event 352 remains AO in AOP12.
- SHA-256 checks confirm Figures 1, 2 and 4 were untouched. No new data or API calls.


## STEP 06 ??report-generation Skill (2026-12-14)

- Read the repository rubric, course guide, current research plan/status, audits, claim validation, report input manifest, final figures/generator, and instructor example README/SKILL/report builder. Reviewed the local OpenCode Solar configuration example for the Solar model IDs; did not copy or edit configuration and did not expose credentials.
- Wrote `skill/evidence-report/SKILL.md` with a manifest-first evidence workflow, verified scope and counts, direct-vs-context evidence rules, interaction/AOP/psychiatric/PGx boundaries, current Figure 1?? instructions, English 5?? page target / 20-page cap, references, model disclosure, and report validation gates. The example's shared-node heuristic is explicitly not treated as proof of interaction.
- Added a concise `README.md` because the repository had none; it points future agents to the Skill and manifest and separates offline analysis from later Solar report authorship. Added the Skill to the existing input manifest and marked the rubric status partial until a Solar-authored report is tested.
- Static source/path review passed. No report was drafted, no Solar model was called, no code/data/figure was changed, and STEP 07 remains unstarted.
- Note: the local instructor OpenCode config example identifies `solar-pro4` and `solar-mini-4-5`; current availability must be checked when STEP 07 is authorized. Linux reproduction and provider redistribution conditions remain unresolved.


### STEP 06 example report inspection note

Extracted the local example DOCX text and checked the two-page PDF. It presents extracted data and identifier-based linking, then bounded results, attempts, limitations, and references in a compact format. It explicitly frames itself as a structure example, not a scientific finding. The Skill adopts the evidence-first concise structure but rejects common-node ranking as proof of interaction, consistent with this project's audited limits.

### STEP 06 course-guide cross-check

Read the UTF-8 course guide directly. Confirmed that INCB rows are not unique compounds, the PubChem crosswalk is an educational starting point, and unresolved chemical identity must remain unresolved. Added source-quality requirements and the public-data-only boundary to the Skill; no experimental handling or clinical-use guidance. No source data changed.

## STEP 06-FINAL (2026-12-14)

- Expanded `skill/evidence-report/SKILL.md` to emphasize the project's own database integration and evidence-based judgment separately from published study findings. Added detailed biological explanation requirements for Figure 3 and explicit methods/results/interpretation subsections for psychiatric and PGx analyses.
- Replaced the 6-page preferred target with an approximately 8??2-page target and retained the 20-page cap. Added the six required report sections, anti-redundancy responsibilities, and explicit title-level Solar model attribution.
- Checked the actual manifest columns/status values, current final figure paths, example workflow, and local Solar provider example. Corrected manifest instructions so roles, status values, and public redistribution are not conflated. No data or figures changed; no database or literature lookup, Solar call, or report generation was performed.
- Static validation and source-path checks are recorded for this step; STEP 07 remains pending user approval.

## STEP 06-FIX (2026-12-14)

- Reorganized skill/evidence-report/SKILL.md: consolidated scientific interpretation rules; added the approved six-page content plan, section-specific anti-redundancy roles, A4 layout specifications, database-summary schema, input classes, and future report output/model requirements.
- Corrected malformed text in the previous Skill (including the ?9-THC/cocaine-ethanol names, citation language, and page target). No research data, figures, analysis, or audited conclusions changed.
- Static checks confirmed all 15 requested scientific rule categories remain represented, all four current figures and required audit/source paths exist, and the report-generation boundary is explicit. No data collection, report generation, Solar invocation, or STEP 07 work occurred.

### STEP 06-FINAL-REFINEMENT (2026-12-14)

- Updated the current Evidence Report Skill with cross-report routing for mandatory project findings and corrected the remaining ambiguous report-section reference.
- Rechecked current saved summary CSVs: 373 INCB master rows; 81 manual-review rows; 4,488 ChEMBL activities; 254 ChEMBL target metadata rows; 38,863 evidence rows; 18,543 linkage rows; 80 network nodes/123 edges; 29 AOP KER audit rows; species counts 755 Human, 229 Mouse, 2,931 Rat, 573 Other/Unknown; psychiatric/PGx summary 30 CTD records, 4 psychiatric Open Targets associations within 15 screened, 0 normalized ClinPGx annotations, and 1 CPIC/PubMed item.
- Did not copy comparison counts into report results; the Skill still requires source recounts when used.
- Blocking discrepancy: the primary research question in `research_plan.md` differs from the prior Skill wording. Asked the user to select the approved verbatim question; left the question field pending rather than synthesizing one.
- No data, analysis, figures, manifest, or research scope changed. No external lookup/API call, Solar call, or report generation. STEP 07 not started.

### STEP 06-FINAL-PATCH (2026-12-14)

- Refined the existing Evidence Report Skill locally; no second Skill file was created.
- Added mandatory Table 1 wording and separated it from Figure 1 (database links) and Figure 4 (integrated appraisal). Added mandatory quantitative findings with section placement, denominator/interpretation safeguards, and optional status for full graph counts.
- Added traceability requirements for project-derived evidence, clarified species-priority versus evidence directness, checked AOP status/citation/any stated use conditions, specified immutable reuse of the existing Figures 1-4, and added audit-validity-based offline reproduction checks.
- Current source recounts matched prior comparison values: 373 master rows; 81 review-queue rows; 4,488 activities; 254 distinct ChEMBL target IDs and 254 metadata rows; 18,543 linkage rows; 38,863 evidence rows; 29 AOP KER audit rows; and species counts 755/229/2,931/573 (sum 4,488). The 29 audit rows are not asserted to represent 29 unique KERs. Psychiatric/PGx summary: 30 CTD screen rows, 4 psychiatric Open Targets associations among 15 screened, 0 normalized ClinPGx annotations, and 1 CPIC/PubMed summary row.
- All four report PNG paths exist and are marked Required in the manifest. The manifest lists one instructor reference as local-only and it is not a repository file.
- Blocking: the user-approved Korean primary question was found in prior conversation context, but an approved English sentence was not found in repository files. Presented a faithful translation and requested confirmation per instruction; retained the Skill question placeholder pending that confirmation.
- Static checks only. No research data, analysis, figures, manifest, or existing conclusions changed. No database/literature retrieval, Solar call, report creation, or GitHub upload. STEP 07 not started.

## STEP 07 independent Skill-based report generation test (2026-12-15)

- Confirmed the user-approved primary question and replaced only the Section 3 placeholder with: ?Can integrating multiple biological databases explain the biological mechanisms of reported learning and memory impairment and adverse effects related to drug interactions involving INCB-controlled substances??
- Prepared a clean repository copy (391 files, 86,811,812 bytes) containing the submitted project data, experiment, Skill, README, status/plan, rubric, requirements, and ignore file; no conversation history or local-only instructor files were included.
- Actual execution: `opencode run --pure --model upstage/solar-pro4 "Read the provided SKILL.md and follow its instructions to generate the research report using the supplied repository files."` OpenCode 1.19.5; Upstage provider/model ID `upstage/solar-pro4`. The model received no supplementary report instructions.
- Preserved under `report/`: `report_content.md` (Solar-authored; 41,257 bytes, 5,630 words), `build_report.py` (17,988 bytes), and `report.docx` (52,137 bytes). No PDF. DOCX contains 0 embedded images. Report source contains 0 bracketed numbered in-text citations and a numbered reference list. Page count unverified.
- Recorded failures: malformed regex in initial renderer; Bash commands incompatible with PowerShell; ReportLab Times New Roman font mapping failure; missing PDF and repeated failed page-count probes. Codex stopped the repetitive loop after saving the first report source and generated DOCX. The model did not successfully complete final figure, citation, or pagination validation.
- The model installed `python-docx`, `lxml`, `reportlab`, and Pillow 13.0.0 into the shared base Python environment; package resolution uninstalled Pillow 12.3.0. Record as environment contamination; no credentials exposed.
- No outside scientific database or literature retrieval, no data/analysis/figure changes, no Solar content edit, and no regeneration of `report_content.md`. The only Skill change was the user-approved question. Report outputs were copied unmodified from the isolated run to the project repository.
- Result: FAIL for complete STEP 07 generation/validation; first-run artifacts preserved. No further report/Skill edits or reruns performed.


## STEP 07-REBUILD ? 2026-12-15 (submission staging; conditional)

- Reviewed the professor example at the user-supplied local path. Used its `data/`, `experiment/`, `skill/`, `report/`, README, and pre-authored `report/build_report.py` pattern as a structural reference only; no example data or code was copied.
- Preserved the research source directory. Its inventory remained 395 files / 86,929,506 bytes; the original Skill SHA-256 remains unchanged. Edited a separate Skill copy for this staging repository.
- Updated the staged Skill for 11 pt body text, required DOCX/optional PDF, strict Markdown figure insertion, a fixed validated formatter boundary, local virtual environments, and the required AI validation log. Research question and scientific scope were retained.
- Created a separate local Git repository at the staging root with no remote and no commits. Copied 51 project files (9,283,037 bytes, excluding Git metadata). All copied source files that were meant to remain byte-identical passed SHA-256 checks; authored staging documents and Skill were updated in the copy only.
- The submitted manifest copy now has repository-inclusion and submission-note columns. It records 19 required inputs withheld due unresolved redistribution terms, including the four final figures, course documents, CTD/PubMed/AOP materials, and dependent analyses. The Skill is included for local review; public release remains conditional.
- The failed first-run report, failed builder, and DOCX were not copied. The report folder contains only a status note. No formatter was built, no Solar/API call occurred, no packages were installed, and no GitHub upload occurred.
- Static checks: Skill validator passed; copied Python scripts parsed; no absolute drive paths or credential-like literals were found. The static path scan found unresolved project-relative references, including withheld inputs and expected output paths; no execution/reproducibility success is claimed.
- Status: CONDITIONAL PASS for local staging structure only; not ready for public release or report generation.


## STEP 07-REBUILD-FIX ? 2026-12-15 (local inputs restored; public hold)

- Preserved the research source directory; copied files only. Restored all 21 extant missing Required Manifest assets (17 data/table/course-summary inputs plus four final PNGs) and the exact instructor review PDF from the user Downloads folder. Corrected that local-only pseudo-path to the actual repository-relative `Downloads/` location in the staging Manifest.
- Restored 14 additional saved inputs referenced by the README-documented offline analysis/figure scripts where source copies existed (12 principal inputs plus ChEMBL target components and Figure 4 case-evidence source data). Added corresponding Manifest rows for these reproduction-only inputs. No script was executed.
- Figure 1 through 4 SHA-256 values match the source; PNG signatures/IHDR dimensions were validated. Required Manifest paths resolve locally. The source directory inventory remains unmodified.
- Explicit `.gitignore` entries now exclude local/public-rights-pending inputs. `git ls-files` remains empty; no commit or upload. Ignore rules do not establish permission.
- Current upstream terms reviewed for Upstage, CTD, PubMed and AOP-Wiki. External AI transmission was not performed: Upstage/API mode and account configuration are not established, and source-specific rights remain unresolved for multiple assets.
- Static dependency check found the README analysis script's saved-data inputs present. The Figure-generation script still has a missing saved input, `data/processed/step04_3/chembl_target_components.csv` was restored; final static check should confirm no remaining direct inputs. Formatter remains unbuilt.
- No research data or figures were edited, regenerated or deleted; no package changes, Solar call, report generation, commit, or GitHub upload.

- Correction to the immediately preceding static-check note: after copying `chembl_target_components.csv` and the Figure 4 case-evidence source, the README-documented analysis and figure scripts' statically enumerated input paths all resolve locally. This is a path-presence check only; neither script was executed. The Manifest initially had 22 absent Required paths (including four figures and one local-only course reference), rather than the earlier anticipated 19; all 22 are now present.

- Final staging check: the Manifest now has no duplicate `File path` values; all 53 rows classified as Required (including qualifiers) resolve in the candidate repository. The exact instructor PDF was copied from the local Downloads directory and remains local-only/Git-ignored. The README-documented offline analysis and final-figure scripts have no missing statically enumerated input paths.
- Added a README safeguard that the final-figure builder writes into approved final-output paths and must only be run in an isolated copy/output location; no figure regeneration was performed.


## STEP 07-FINAL preflight ? 2026-12-15 (blocked before Formatter/Solar)

- Rechecked 53 Required Manifest entries: all exist locally. CSV/JSON/PDF/PNG structural checks found no malformed required inputs; Figure 1 through 4 hashes match the preserved source and all four PNGs decoded successfully. Static input-path checks for the README offline analysis and final-figure scripts resolve. No analysis code was run.
- Git-filtered checkout check: 22 required entries are omitted by public-hold ignore rules; no files are currently tracked. Therefore GitHub-only reproduction is not available from the present public-safe file set.
- OpenCode config declares `upstage/solar-pro4` and `https://api.upstage.ai/v1`; no model request, auth test, or provider usage call was made. Provider/account service mode is unverified.
- External transmission authorization remains unresolved for course-provided rubric/guide/review PDF, CTD-derived files, PubMed abstract-derived records, AOP-Wiki page-specific material, and derived evidence dependent on those sources. Per the task gate, stopped before Formatter creation, environment setup, and Solar execution.
- No report, DOCX, PDF, analysis output, or figure was generated. No packages, source repository files, commits, or uploads were changed by this preflight.


## STEP 07-FORMATTER ? 2026-12-15

- Created fixed `report/build_report.py`; it formats Markdown only and contains no report content. It validates the six report sections, Table 1, model attribution, exact Figure 1 through 4 syntax/captions/paths, unique figure IDs, in-text citation/reference agreement, embedded image count, DOCX ZIP/openability, 11 pt Normal style, and rendered page cap. It refuses to overwrite an existing deliverable and writes via a validated temporary DOCX.
- Created repository-local `.venv` on Windows using Python 3.14.7. Installed only `python-docx==1.2.0`, `Pillow==13.0.0` and their resolved dependencies (`lxml==6.2.1`, `typing_extensions==4.16.0`); updated `requirements.txt`. Shared Python environment unchanged.
- Synthetic test DOCX: one table, four embedded existing PNGs, correct aspect ratios, page field, 11/14/12 pt styles; Microsoft Word paginated it to 3 pages. Seven negative cases were caught (missing figure directive/file, wrong path, duplicate figure, missing citation, mismatched references). Overwrite protection and >20-page rejection passed. CLI also succeeded when invoked from outside the repository root. Temporary test documents were removed.
- Updated README, report status note, Skill formatter invocation, PROJECT_STATUS, and AI validation log. No actual report Markdown/DOCX, Solar request, PDF, analysis execution, package changes to shared Python, GitHub upload, or commit was made.
- Limitation: visual screenshots were not inspected; Word COM repagination and structural checks were performed. Linux/WSL execution remains untested. Solar remains blocked on external-AI transfer rights for required sources.

## STEP 07-FINAL-EXECUTION ??first report output (2026-12-15)

- Prepared an isolated authoring copy from the candidate repository with 35 files (~1.58 MiB), using project-authored validated results and evidence summaries; excluded raw CTD/PubMed payloads, raw DB dumps and research scripts from Solar input. User confirmation covers instructor-provided assignment materials only.
- Fresh OpenCode CLI session ran `upstage/solar-pro4` (`--pure`, JSON events), session `ses_d86b1fcbeffeYjB0puV5be7uU0`; exact prompt was the mandated single sentence recorded in `ai_validation_log.md`. No fallback was observed. Provider billing telemetry is unavailable.
- Solar wrote report Markdown and invoked the fixed Formatter. Byte-identical outputs were copied to `report/report_content.md` and `report/report.docx`. SHA-256 values are recorded in `ai_validation_log.md`. Formatter/Word checks: four embedded figures, 11 pt body, Times New Roman, 10 rendered pages. No PDF was made.
- Review found one required content gap (representative psychiatric association not described with identifiers/score in Results) and incomplete public traceability for claims citing excluded CTD source-export paths. Solar could not extract the instructor review PDF text. These findings were not repaired and the report was not regenerated.
- No source-repository changes, new data collection, analysis, GitHub commit or upload. Result: CONDITIONAL PASS for report generation; public-release and cross-platform reproduction remain unverified.

- Erratum: Report Section 5.1 does satisfy the representative psychiatric association requirement (PCP?뱒chizophrenia CTD record and CNR1?뱒chizophrenia Open Targets record with IDs/score). The earlier AI-log statement claiming that it did not is withdrawn. Remaining issue is citation/path traceability for project-derived CTD/source exports omitted from the authoring copy; no report edits or rerun were made.

## STEP 08 ??layout/Skill refinement and blocked Solar rerun (2026-12-15)

- Updated Skill for 8??0 page preference, evidence-led biological explanation, image-first figure placement, reduced repetition, and repository-valid source paths. Existing scope/science limitations remain.
- Formatter probe passed: Table 1 title and 11-row table on one rendered page; all four image/caption pairs on the same page; inline filename underscores preserved. Probe report was temporary and not final. Word rendered the probe to 11 pages; this is not a page count for a new report.
- Professor review PDF text extraction via Word automation timed out; no claim of PDF text review is made. Rubric, course guide and example Skill/report structure were checked.
- Fresh Solar run (`upstage/solar-pro4`, `--pure`, exact required prompt) loaded the approved 35-file isolated input set, but stopped after the permission reviewer rejected the environment-check Bash call. No fallback or retry; no STEP 08 Markdown/DOCX was generated.
- STEP 07 report is preserved at canonical paths and backed up externally. Figure sources and analysis were not changed. Overall STEP 08 is incomplete pending an allowed Solar execution; no upload.

- Pagination detail: old Table 1 title and rows 1?? occupied page 1, rows 6??1 page 2; the modified formatter probe placed the title and all 11 rows on page 2. Probe length was 11 pages, not a new report count. The CLI wrapper exit code was 0, but the model's Python-check call was explicitly rejected and no new report files exist; do not interpret exit 0 as success.

- Cleanup note: the temporary formatter probe remains outside the repository at `%TEMP%\step08_formatter_probe\probe.docx`. A cleanup command was rejected by the filesystem/tool policy, so I did not retry through another method. It is not part of the candidate repository or Solar input.

## STEP 08-RETRY diagnosis (2026-12-15)

Trace confirms OpenCode auto-rejected a requested `external_directory (D:\*)` permission while using noninteractive `opencode run --dir ... --pure`; the target directory is outside the configured `<USER_PROFILE>` workspace. Rejected Bash command: `cd /d <EXTERNAL_STEP08_RUN_DIR> && python -V && python -c "import docx, PIL, lxml; ..."`. Since it never executed, no Python interpreter was resolved. Host PowerShell bare `python` points to Miniforge; the repo venv interpreter is at `<PROJECT_ROOT>\.venv\Scripts\python.exe`. `--auto` was not used; no policy/config was changed; no rerun. Do not grant the broad D:\* scope. Waiting on a safe folder-scoped approval path.

## STEP 09 ??Final report refinement (2026-12-15)

Inventoried external STEP 07/08 run folders; created `.archive/` backups and ignored it in Git. Preserved STEP 07 and STEP 08 outputs/event traces. Solar Pro 4 revised only a curated report Markdown copy; two editing sessions were interrupted due repeated edit-tool failures, and one targeted session completed. The fixed formatter generated a structurally valid 12-page DOCX with four unchanged Figures, matching citations, and 11-pt body text. Table 1 remains whole on p.2; Figure/caption pairs share pages. The audit table still splits across p.4?? and the report exceeds the preferred 8??0 pages. The canonical DOCX is open/locked, so final matched files remain versioned as `report/report_content_step09.md` and `report/report_step09_final.docx`; prior canonical pair remains unchanged. No GitHub upload or external-folder deletion.

- Final promotion retry (2026-12-15): copying the verified Step 09 DOCX to canonical `report/report.docx` was denied by Windows because another process still has that file open. The canonical DOCX (902,673 bytes) and canonical Markdown (SHA-256 `92B27A02B593FA71327D8A80099909B480E55C8844CF200A2F475C34EBB70DDB`) remain unchanged; the verified matched Step 09 pair remains in the versioned paths. No process was closed or forced.

## STEP 10 ??Final scientific report review (2026-12-16)

Verified the specified STEP 09 baseline hashes and archived the Markdown, DOCX, Skill, AOP Figure tables, source-derived KER/Event snapshots, and KER audit under `.archive/step10/baseline/`. Cross-checked all eight AOP 12 KERs against the processed AOP snapshot and saved validation table; KER 353 is Event 381 -> Event 55, Low. Updated the Skill's length/repetition guidance and AOP mapping; updated the audit summary.

Solar Pro 4 (`upstage/solar-pro4`) refined only the isolated copy of the STEP 09 Markdown; one initial run and one focused correction were used. The source Markdown baseline and all original project data/Figures were preserved. The fixed Formatter generated and validated a 13-page DOCX with four source-identical Figures, 11 pt body text, and matched citations/references. Table 1 fits page 2; Figure/caption pairs share pages. All pages were visually reviewed.

Residuals: the report exceeds the preferred 8-10 pages but is below 20; the 80/123 graph count remains repeated across Sections 2 and 4; some Section 3 explanation is repetitive; psychiatric/PGx subheading labels are bold inline labels rather than numbered 5.1/5.2 headings; references extend to a sparse page 13. These remain conditional; Codex did not edit report prose. Candidate output: `report/report_content_step10.md` and `report/report_step10_final.docx`. Canonical STEP 07 report pair remains unchanged. No GitHub upload.

## STEP 10-LAYOUT (2026-12-16)

Backed up the STEP 10 source Markdown, existing STEP 10 DOCX, and formatter under `.archive/step10_layout/`. Updated `report/build_report.py` with paragraph widow/keep-together controls, heading keep-with-next and page starts, Table 1 intro/title grouping, figure intro-image-caption-first-explanation grouping, and Section 5.1/5.2 heading promotion. Rebuilt `report/report_step10_layout.docx` from the byte-identical Solar Markdown with the project `.venv`; Word rendered 15 pages. All pages were reviewed using Word screenshots. No model execution or source-content changes occurred. Page 15 contains only reference [13] because its long project-source entry is kept intact.


## STEP 11 FINAL ? Skill adoption and Solar report generation (2026-12-16)

- Adopted `skill/evidence-report/SKILL_redesign_v2.md` as canonical `skill/evidence-report/SKILL.md`. Previous canonical Skill, report Markdown/DOCX, and formatter were copied to `.archive/step11_final/20261216_230925/` before replacement. Canonical Skill SHA-256: `8c2770962e22542c22b71aef616bb2ebcfab7103079b162a9b668d0f5e51044c`.
- Corrected the README report-generation sentence to state that Solar writes Markdown only and the local operator runs the fixed Formatter.
- Verified model availability as `upstage/solar-pro4`. The required prompt was used verbatim: `Read the provided SKILL.md and follow its instructions to generate the research report using the supplied repository files.`
- First invocation was mis-rooted: OpenCode treated `<PROJECT_ROOT>/` as the project root despite the nested authoring workspace. The trace shows a repository-wide filename listing and reads of existing `report/report_content.md`, `report/report_content_step10.md`, `experiment/logs/ai_validation_log.md`, `experiment/logs/attempt_log.md`, and `experiment/tables/aop_step02_final_audit.csv`, which were outside the manifest-approved Solar input set. The filename listing exposed names only; no raw database export contents were read. Write attempts were denied/failed. No project file was changed. Trace: `.archive/step11_final/20261216_230925/solar_step11_events.jsonl`.
- A later isolated invocation used a nested Git root and resolved the workspace-local permission configuration. All successful reads were confined to the curated workspace; requests for omitted `attempt_log.md` and `experiment/tables/final/final_research_audit.md` failed because they were absent. Solar returned an empty final response and created no Markdown. Trace: `.archive/step11_final/20261216_230925/solar_step11_authoring_events.jsonl`.
- One permitted correction invocation used the same model, curated workspace, and verbatim prompt. It again produced no Markdown; the trace records repeated reads and an unavailable `write` tool because the path-specific permission rule did not expose that tool to the agent. OpenCode returned exit code 0, but this is not report-generation success. Trace: `.archive/step11_final/20261216_230925/solar_step11_correction_events.jsonl`.
- No Solar fallback occurred. No Formatter run or DOCX was possible because no report source was produced. Word counts, page comparison, content review, citation validation, and visual review are NOT RUN.
- Existing canonical `report/report_content.md` and `report/report.docx` still match their pre-run archived SHA-256 copies. STEP 10 source and DOCX remain unchanged. No data or Figure was modified.
- Status: canonical Skill adoption PASS; Solar report generation FAIL; final report quality and submission checks NOT RUN. Further Solar execution is paused until the scoped OpenCode `write` permission is technically verified and separately authorized. The first mis-rooted invocation's extra reads are disclosed here; no credentials were recorded.


## FINALIZATION ??report selection and repository readiness (2026-12-16)

- STEP 11 failure review: the project-root/path write issue persisted in the one additional authorized Solar Pro 4 run. OpenCode (`upstage/solar-pro4`) received the required prompt verbatim: `Read the provided SKILL.md and follow its instructions to generate the research report using the supplied repository files.` The CLI's isolated workspace was rooted under `.archive/step11_final/20261216_230925/solar_workspace`; the Solar write tool nevertheless rejected the report path. No permission broadening or automatic approval was used.
- Under the user's explicit unchanged-content fallback, Codex saved the latest complete Markdown payload from the rejected Solar write call as `.archive/step11_final/20261216_230925/report_content_step11_failed.md`; its SHA-256 is `783499c632ad4021b54a3f30c5edc6378f6017ce8662039f6b81aee0e8412be4` (25,053 bytes). It was not edited. No corresponding DOCX was generated.
- The local Formatter was run in audit mode. The report has 3,051 words (2,703 body + 348 references; versus STEP 10 5,013, a decrease of 1,962 / 39.1%). Counts by block: Intro 280, Integration 350, Analysis 352, Biological Mechanism 463, Integrated Results 363, Evidence Appraisal 237, Discussion & Conclusion 658, References 348. Word-budget results are advisory warnings. The formatter's normal conversion correctly exited 2 because no numbered in-text citation was found before References; the reference list alone does not satisfy citation validation. `report/report_step11_final.docx` was not created. This citation failure was not repaired by Codex and no further Solar run was attempted.
- Compared the reviewed STEP 10 pair. `report/report_content_step10.md` SHA-256 `78209cc7449f5353c7dd0ae64fa3c9374b47887f17cb3a17f70c9f1592aa551f`; `report/report_step10_final.docx` SHA-256 `b1216cee887a951423f40daca83ed2c5a7e2a4fad0b8cc3aca23bf3198611757`. Existing logs record Word-rendered 13 pages, Times New Roman 11 pt, A4/20 mm, four source-identical figures, Table 1 on one page, figure/caption pairs together, citations [1]??13], and full-page visual review. Candidate remains CONDITIONAL PASS due exceeding preferred 8??0 pages, repeated graph counts/pathway discussion, inline rather than numbered 5.1/5.2 labels, and a sparse final references page.
- `report/report_step10_layout.docx` is the same Markdown rendered with layout-specific pagination: 15 Word pages. Visual comparison shows extra forced page starts and larger white areas; reference [13] alone on page 15. It is not recommended over the 13-page STEP 10 final DOCX.
- Recommendation: retain `report/report_content_step10.md` + `report/report_step10_final.docx` as the current submission candidate; do not promote STEP 11. Current canonical `report/report_content.md` / `report/report.docx` remain the older STEP 07 pair and are not the recommended latest candidate. No report files were overwritten or deleted.
- Repository inventory: 444 files / 109,282,740 bytes excluding `.venv` and Python cache; `.archive` contains 321 files / 70,855,813 bytes. Current Git index has zero tracked files; no commit or upload occurred. Manifest: 87 rows; local inclusion/use and public redistribution are distinct fields. Categories include 35 `Included`, 31 `Included locally; public hold`, 13 `Withheld / not selected`, and other qualified rows. `.gitignore` excludes `.archive`, `.venv`, credentials and specified public-hold paths; this alone is not rights clearance. Data exports and course/reference materials need row-specific review before a public release.
- File-role classification for consolidation: A) submission core: README, requirements, research plan/status, canonical Skill, one selected report pair, and required top-level `data/experiment/skill/report`; B) research reproduction: `data/`, `experiment/scripts/`, processed inputs and final output tables; C) evidence/logs: approved evidence brief, manifest, claim/rubric/figure/reproducibility audits, AI validation and attempt logs; D) `.archive/` prior reports, Skills, run traces and backups (retain internally, exclude publicly); E) probe/temporary files and editor locks (exclude; no deletion performed); F) `.venv`, local-only or rights-held source exports, instructor/source materials, and credentials/config patterns (never upload credentials; determine per manifest/authorization before release).
- README and PROJECT_STATUS now record the selected candidate, failed STEP 11 citation validation, and distinctions between report status, analysis reproduction, and public-release readiness. No external folder was deleted or inspected beyond the project scope; historical logs mention external STEP 07/08 workspaces, but their current contents/hashes were not rechecked. No files were deleted.
- Status: STEP 11 report generation FAIL; STEP 10 candidate CONDITIONAL PASS; analysis reproduction status is based only on existing audits; public GitHub release CONDITIONAL / NOT READY pending per-file redistribution review and a clean submission allowlist.


- OpenCode process closeout: the single additional `upstage/solar-pro4` CLI process remained active with no new output after the complete write payload and validation failure were captured. It was interrupted after waiting; no new session was launched. The Markdown and event trace are preserved; generation remains failed because in-text citations are absent.

## FINAL PROJECT CLEANUP ??2026-12-17

- Report gate remains CONDITIONAL, so the recommended STEP 10 candidate was not promoted over the existing canonical report pair. This preserves the candidate and avoids claiming it was generated with the current canonical Skill v2. The README now records the current folder structure, research scope, databases, offline analysis command, formatter command, report status, and rights/reproduction limits.
- The current Formatter regenerated the STEP 10 candidate to an archive-only verification DOCX; it passed format validation, Word reported 13 pages, and citation/reference checks passed. The temporary regenerated DOCX was then removed. The selected candidate Markdown/DOCX remain unchanged.
- Moved the failed STEP 11 Markdown, alternate 15-page STEP 10 layout DOCX, and the v2 source copy to `.archive/`. Removed active STEP 09 Markdown/DOCX and the redesign draft only after their SHA-256 matched exact archived copies. Removed `report/__pycache__/build_report.cpython-314.pyc`; no research data, analysis output, final Figure, validation record, or current report candidate was deleted.
- Manifest review: 87 entries; all required file paths exist. Twelve absent paths are optional historical/superseded or withheld Figure files. No required manifest reference became invalid through cleanup; the manifest was not altered because its existing status fields already mark these absent files as optional/withheld.
- No analysis or Figure inputs were moved. The report folder still contains both the older canonical STEP 07 pair and the recommended versioned STEP 10 pair because promotion is gated on full report/Skill alignment. The Skill folder now contains only canonical `SKILL.md`.
- GitHub protection review: `.archive/`, `.venv/`, credentials/config patterns, cache/temp patterns and specified source-data paths are ignored. The four final PNGs are also currently ignored/public-hold in the manifest. Git has zero tracked files. Ignore rules do not establish redistribution permission; no commit, push, or upload was performed.
- Active README/status/log files had user-profile and external-workspace absolute paths replaced with portable placeholders. Raw OpenCode traces remain unchanged under ignored `.archive/` for provenance. External STEP 07/08 workspaces were not inspected or deleted outside the project boundary; their deletion eligibility is NOT VERIFIED.
- Final inventory: see the completion record below for current file and byte counts. Overall submission readiness remains CONDITIONAL; public GitHub release is NOT READY until file-level redistribution review and explicit allowlist preparation are complete.

## FINALIZATION CLEANUP RESULT ??2026-12-17

- Current inventory excludes `.venv/` and Python caches: 437 files, 108,295,022 bytes. `.archive/` contains 323 files, 72,174,323 bytes. The selected STEP 10 source and DOCX remain in `report/`; current canonical STEP 07 Markdown/DOCX remain unchanged. Because STEP 10 is conditional and not generated under current Skill v2, the standard canonical pair was not replaced.
- Archived: failed STEP 11 Markdown at `.archive/step11_final/20261216_230925/report_content_step11_failed.md`; STEP 10 layout-only DOCX at `.archive/step10_layout/report_step10_layout.docx`; Skill v2 source copy at `.archive/step11_final/20261216_230925/SKILL_redesign_v2_used.md`.
- Removed active STEP 09 Markdown and DOCX only after SHA-256 equality with copies already in `.archive/step10/baseline/`. Removed active redesign draft only after equality with its existing archived copy. Deleted the clear formatter cache `report/__pycache__/build_report.cpython-314.pyc`, empty cache directory, five temporary audit helper scripts created during this turn, and the archive-only rebuilt STEP 10 verification DOCX after recording its passing check. No research data, analysis result, evidence record, Figure, or selected candidate was deleted.
- The current Formatter successfully regenerated the STEP 10 DOCX from its unchanged Markdown in an archive-only check; formatter validation passed and Microsoft Word reported 13 pages. Candidate DOCX and Markdown hashes did not change. All four Figure files remain at their approved paths; prior byte-identity validation in the STEP 10 audit is retained.
- Manifest has 87 rows and zero missing required paths. Twelve missing paths are optional historical, superseded, or withheld Figure files; their existing classifications are retained, so no Manifest change was needed. Git index remains empty. `.gitignore` excludes `.archive/`, `.venv/`, credentials and designated restricted files; final Figures are currently ignored and held from public release.
- Root and report-folder READMEs now describe the actual tree, validated findings, environment/formatter commands, candidate status, and publication limits. Active documentation/logs replace local user-profile and external-workspace absolute paths with placeholders; raw session evidence remains only in `.archive/`.
- No external workspace was deleted or checked outside `D:/final_datamining/`. The external STEP 07 backup and STEP 08 run workspace mentioned in preserved history remain deletion-eligibility NOT VERIFIED. No GitHub commit or upload occurred.
- Final disposition: local project organization CONDITIONAL PASS; report finalization CONDITIONAL PASS; GitHub publication NOT READY until Skill/report provenance is resolved and a rights-cleared public allowlist is approved.

## FINAL REPRODUCIBILITY TEST and SKILL OPTIMIZATION — 2026-12-18

- A one-session GitHub-only Solar Pro 4 report reproduction was completed from commit `4e15f42ca38cef100c172e226839f88693dfae0a` using OpenCode because OMX was unavailable. The existing canonical report was excluded from Solar inputs. The generated report was not promoted.
- The generated DOCX passed structural and Microsoft Word rendering checks (12 pages, 11 pt, four embedded Figures, Table 1 kept to one page). Content review identified misplaced Figures 1–2, an incorrect lead-author attribution for PMID 38863207, a truncated CTD URL, and a missing numbered ChEMBL citation in the Figure 2 caption. The report also remained essentially the same length as the canonical report (4,992 versus 5,013 words). See the dated entry in `experiment/logs/ai_validation_log.md` for output hashes and execution details.
- The canonical Skill was then optimized to address those observed reproduction failures while preserving its approved research scope, numerical results, and scientific interpretation rules. Its word count changed from 8,121 to 8,208 (+87 words): repeated quantitative values and placement instructions were consolidated while citation, source, placement, and same-session concision checks were made explicit. The prior Skill is preserved at `.archive/skill_final_optimization_20261218/SKILL.md.pre_optimization`.
- No report, Formatter, research data, analysis result, or Figure was modified. No new Solar run, commit, or push was performed.

## FINAL SUBMISSION ??2026-12-17

- Hash-verified STEP 10 Solar-authored report pair and actual STEP 10 Skill snapshot. Promoted report contents unchanged to canonical report filenames and restored that exact Skill snapshot as canonical. Existing canonical STEP 07 pair and Skill v2 were already preserved under `.archive/`; the active STEP 10 versioned report copies were removed only after their identical `.archive/step10_layout/*.bak` copies were confirmed.
- Re-rendered canonical Markdown with the current formatter in the project `.venv` to an archive-only verification DOCX. Structural checks passed: 4 embedded images, citation/reference numbering, Times New Roman, 11 pt body; renderer reported 13 pages. Microsoft Word 16.0 independently opened/repaginated canonical DOCX to 13 pages. Original Markdown/DOCX and all four source PNG hashes match the STEP 10 validation record. No report body edits.
- Updated READMEs and manifest to identify the actual STEP 10 Skill/model/formatter provenance and figure-specific source conditions. `.gitignore` now includes the four final PNGs in the public candidate set; raw source exports remain excluded. Manifest has 87 rows, 0 missing required paths; its 12 missing paths are optional historic or PDF-only figures.
- Public source notes: ChEMBL data require CC BY-SA 3.0 attribution/share-alike; AOP-Wiki AOP 12 page specifies BY-SA attribution/share-alike; CTD content is for research/educational use and commercial reproduction/use requires prior express written permission. The README preserves these per-source terms and does not grant a blanket project license. Public repository release remains subject to final review of actual Git-filtered files and applicable source terms.
- Current Git index: no tracked files; no commit, push, or upload. Windows reproduction passed for report formatting and Word pagination. Analysis reproduction from Git-filtered files, Linux/WSL, and provider telemetry remain unverified.




## 2026-12-19 ? FINAL RECOVERY Solar report reproduction

- **Purpose:** Diagnose the prior GitHub-only DOCX generation failure, reconcile report-authoring inputs and references, and run one fresh Solar Pro 4 report with at most two model-authored corrections.
- **Source workspace:** GitHub-only clean clone, commit `f8071f9491d6fa7472043a6d8bea0e679d292bd4`; comparison report excluded from Solar authoring inputs.
- **Input scope:** 40 manifest rows marked Solar-direct; 42 project files in the isolated authoring copy before generated report/cache. The earlier successful run's 92-file count is in its log, but its exact path list is not preserved. The failed archive's 41-file count omitted PubMed citation records. Verified citation metadata was provided through the reference registry; raw PubMed export/abstract payload was not sent. No local project-only file was used to supplement the GitHub clone.
- **Skill/formatter:** Solar read Skill SHA-256 `63898D47E2BD0A1AF10CA080B47FE7F88361ECA72F31A23E8EB8CF84EC75B537` (3,360 words); the fixed formatter SHA-256 is `5DD16A798B4F5B62E547BFF5EC770513901EBFB560C91BA983861F6030E02350`.
- **Model/runtime:** OpenCode 1.19.5, `upstage/solar-pro4`, requested `max`; model config reports context 524,288 and output 131,072. Provider-effective context/telemetry unverified. OMX unavailable. No model fallback observed.
- **Prompt:** `Read the provided SKILL.md and follow its instructions to generate the research report using the supplied repository files.`
- **Attempts:** One initial report-generation call plus two bounded Solar corrections in the same session. Initial direct write was denied by path-scoped permission mismatch; the complete response was preserved without content changes. After narrowly allowing only the report output path, Solar performed correction 1 (section routing/table structure/heading/encoding) and correction 2 (formatter-required model disclosure and one supported citation). No Codex report-body authorship or edits.
- **Output:** `report_content.md`, SHA-256 `1FE04CB9B7F3BEF4B8B524BB4EA56F51A6FC0A629A352DDC1D8F83B73CC16D9F`; `report.docx`, SHA-256 `C3264CBA6B131FCBE9EB827642F26C7A143CD91E9B87809CF28CD6F033A44C98`. DOCX formatter exit code 0.
- **Validation:** Structural validation passed; 4 original figures embedded; Table 1 has 5 columns and remains on one page; body style 11 pt; A4 and 20 mm margins; Word pagination 13 pages. Figure directives routed/order checked. Citation/reference number sets [1]?[25] match. KER 353 validated as Event 381 ? Event 55, Low. Figure 2 cites ChEMBL. Full manual raster review was not completed.
- **Length:** 4,592 body + 829 references = 5,421 words; advisory upper limit 4,150 exceeded by 1,271 (WARNING only). 13 pages meets the hard 20-page limit; advisory 8?10 page target not met.
- **Reference registry:** PMID 32163506 title corrected to verified `Δ9` metadata; registry SHA-256 `C84AEEB31AAA61FBC451A1702A06537A7C862E4D0DBAC39C141A69C7A584AFB1`.
- **No changes:** Existing final report, its source Markdown, study data/results and original Figures remain protected. No Solar rerun beyond the two corrections, no new research, and no GitHub commit/push.

## STEP FINAL Abstract candidate (2026-12-19)

| Stage | Result |
|---|---|
| Skill/Formatter | Added Abstract placement and 150-200-word validation to the existing Skill/Formatter. Formatter SHA-256: `BD76B4FA042836F391E3A71E0FB4A941E4BC4A7A44A21AE63021D4CC9D62430B`; Skill SHA-256: `3E046C553F74C47D5409F6940D21E0D184AEB5390C04AD1C050CCCF20F475E16`. |
| Solar execution | Upstage Solar Pro 4 (`upstage/solar-pro4`), OpenCode 1.19.5, requested variant `max`; context metadata 524,288, effective provider context unverified. Initial tool writes failed on scoped path permissions. Solar subsequently returned Abstract text; the selected final response was 170 whitespace-delimited words (173 by Formatter visible-text tokenization) and includes the verified `[2]` citation. |
| Body preservation | Solar response inserted mechanically; no body prose was edited. Removing the Abstract block exactly reproduces the supplied 5,421-word Markdown. |
| Formatter and Word | Formatter exit 0; final DOCX SHA-256 `B48B26FDEB8E822E053703038F8EB083061D5CF84D7AADAB00A2BBB9E4A8F2D8`; Microsoft Word reports 13 pages. Table 1 spans page 2 only. Figures 1-4 are on pages 4/5/6/9 with captions on the same pages; four embedded PNG hashes match source. |
| Review outputs | `D:/final_datamining_recovery_review/report_content_stepfinal.md` (SHA-256 `167EBDA18B902AD735BF86696EFF8FC948F7C2AEB583D3160805E6A94C9C1011`) and `D:/final_datamining_recovery_review/report_stepfinal_final.docx`. The original recovery source and canonical STEP 10 report remain preserved. |
| Limitations | Total 5,595 words; above the 4,150 advisory guidance by 1,445, warning only. Page maximum and body format pass. No complete new bibliography audit, manual all-page screenshot review, OMX test, or GitHub update. |
### STEP FINAL selected candidate (2026-12-19)

The later Abstract revision added `[1]` for official AOP 12 and retained `[2]` for PMID 28648819. The selected Solar paragraph is 171 whitespace-delimited words (173 by Formatter). Final pair: `D:/final_datamining_recovery_review/report_content_stepfinal.md` SHA-256 `23B623F9B778637A88109DCAA8E5E4C3E5B7D8187104A5487D09420F903ADD72`; `D:/final_datamining_recovery_review/report_stepfinal_abstract_final.docx` SHA-256 `35001955562B3ED08CC3E18F601535DB8876BC5DB403D91B2EE52B5286244CCC`. Word reports 13 pages. Earlier DOCX iterations are retained but superseded.
## STEP FINAL — 실행·교정 기록 (2026-12-19)

- 전체 Skill 최적화 후 backup `D:/final_datamining/.archive/step_final_compression_20261219/skill__evidence-report__SKILL.md`와 비교했다. 기존 3,448단어/172행/ SHA-256 `3E046C553F74C47D5409F6940D21E0D184AEB5390C04AD1C050CCCF20F475E16`; 수정본 2,770단어/144행/SHA-256 `2022D77EA7079C2B2B24BBD02D40079E1BC5341C4DFC8D5F6AB0BC32E94D980D`.
- Formatter의 보고서 단어 예산 및 Abstract 감사를 수정했다. Abstract는 150–180단어로 별도 집계되고 전체에도 포함된다. 섹션·캡션·전체 분량 초과는 경고이며 문서 생성을 차단하지 않는다. Formatter SHA-256 `6F07CC174CFC0F66C95020949D44DE0978A34FAD5922BD419E484BA879588A8F`.
- 실제 Solar 모델은 `upstage/solar-pro4`; requested/applied variant `max`가 sanitized session에서 확인됐다. configured context limit 524,288; 실제 요청별 context 사용량은 미확인. 최초 편집은 권한 거부 12건으로 중단했고, 로컬 작업 폴더에 한정한 설정으로 교정 후 진행했다.
- 사용자 제공 1차 프롬프트를 사용했다. 후속 Solar 교정은 분량 감사(초기 결과 5,669), 이후 5,302/4,969단어 감사, Formatter citation mismatch(Reference [23] 미인용), Figure 3 KER 중복 문제를 전달했다. 수정 패스별 JSONL은 `D:/final_datamining_final_review/solar_run*.jsonl`에 보존했다.
- 최초 결과 감사 순서: baseline 5,573 → 첫 저장 결과 5,669 → 교정 5,302 → 4,969 → 인용 교정 4,911 → Figure 3 중복 교정 최종 4,857. 모든 수정은 Solar 세션에서 수행했으며, Codex는 보고서 본문 문장을 수정하지 않았다.
- 최종 Formatter 실행은 성공했고 경고는 섹션 예산·캡션 길이 초과뿐이다. Reference 번호 일치, Figure 1–4 및 Table 1, 본문 11pt, Word 13페이지 검증은 통과했다. 사용자가 검토하기 전까지 canonical pair/GitHub는 변경하지 않는다.


## STEP FINAL ? Human-centered report redesign (2026-12-20)

- Preserved baseline hashes and copies before work under `.archive/final_editorial_review/`; baseline canonical report SHA-256 values remain unchanged (Markdown `78209CC7449F5353C7DD0AE64FA3C9374B47887F17CB3A17F70C9F1592AA551F`, DOCX `B1216CEE887A951423F40DACA83ED2C5A7E2A4FAD0B8CC3ACA23BF3198611757`). Original Figure 1 through 4 PNG hashes also match the snapshot.
- Solar OpenCode execution: `upstage/solar-pro4`; requested reasoning `max`; configuration advertised context 524,288. Effective per-call context usage not verified; OMX unavailable. Exact first prompt: `Read the provided SKILL.md and follow its instructions to generate the research report using the supplied repository files.` Same-session corrections followed; no Codex report prose edits.
- Final Solar Markdown SHA-256 `09B5AFF828EF9BD37A290E54FFFAD129BEBCCF636809B277F74B2154B69FB76F`; copy hash matches isolated workspace. Final DOCX SHA-256 `10554D3305AB1A30DA73EF2788D84CA711348D78BFC5762BE857652E19C9D3E9`; Word count 9 pages. Final Word render images are in `.archive/final_editorial_review/final_pages_final/`.
- Fixed formatter reports 2,988 words, 190-word Abstract, citations/references structurally matched, 4 ordered figures and 3 tables; body 11 pt; formatter status passed with advisory budget warnings.
- Figure script rerun with project `.venv` using pinned pandas 3.0.5 and Matplotlib 3.11.2. Recreated new PNG hashes match the DOCX embeds. Original PNGs were not overwritten.
- Modifications are limited to Skill, Formatter, three added review PNGs and their generator, figure/input manifests, and review/log documentation. Existing research results, Reference Registry, canonical report pair and original Figure PNGs are preserved. No GitHub operation performed.


### Final bounded correction record

Solar received three narrowly scoped follow-up requests in the same `upstage/solar-pro4` session after the initial report: (1) remove the explicit answer label, shorten repeated Section 5/Table 2 prose and captions; (2) remove redundant prose around Tables 2 and 3; (3) add one concise interpretation sentence beneath 5.2. All edits were applied by Solar to the isolated review Markdown. The final local DOCX was rebuilt with the existing project formatter. A formatter-only rule then kept prose paragraphs up to 160 visible tokens together when possible; the 149-word paragraph no longer splits across pages. Final output is 9 Word-rendered pages.


### Final editorial refinement - review-only run

- Solar model: `upstage/solar-pro4`; OpenCode session `ses_d70461183ffeRN81dugcYXHc3e`; requested reasoning `max`; effective context NOT VERIFIED.
- This was an editorial refinement using a supplied report draft, not a blind Skill-only reproduction. The initial bounded edit and same-session corrections were performed by Solar; Codex did not author or edit report prose.
- During output handling, a copy command accidentally replaced the isolated workspace draft with the canonical Markdown. The canonical file was not modified. Solar's completed content was recovered from the OpenCode session export, reconstructed using the actual Solar write input and completed Solar edit operations, and verified byte-identical to the review Markdown.
- Formatter validation passed; final DOCX is 10 Word pages, body 11 pt, 4 embedded figures, 3 tables. Word export-to-PDF stalled, so full page raster visual inspection is NOT VERIFIED.
- Review Markdown SHA-256 `b3c5c97dac8c6f4ae39a30b70ed087afbf44f9fdd2bc368732935e03d058d1c7`; DOCX SHA-256 `509a3d00b55eea35d01150bbbac77a3b735e6512c7d948e57e9a249306ce21b9`.
- Canonical report pair remains unchanged. No GitHub commit or push. Overall status CONDITIONAL PASS.


### FINAL REPORT POLISH (2026-12-20)

- Input basis: latest review Markdown at `.archive/final_submission_review/report_content.md` and its paired review DOCX; generated output is review-only.
- Solar: `upstage/solar-pro4` via OpenCode, requested `--variant max`; effective context not verified. Initial prompt: `Read the provided SKILL.md and follow its instructions to generate the research report using the supplied repository files.` Solar made the Abstract, emphasis, and editorial changes in its file-edit tools. Formatter execution was local with the project Python.
- OpenCode initially did not find a root-level `SKILL.md`; it then read `skill/evidence-report/SKILL.md`. An initial lookup for the psychiatric/PGx summary filename failed; Solar located the actual file under `experiment/tables/final/`. No data was missing. Bash/Python tool calls inside OpenCode were denied by the isolated config; Solar file writes succeeded, and Codex ran the formatter locally. No broad permissions were granted.
- Formatter first rejected Abstract at 217 tokens and unmatched reference [22]. Solar corrected Abstract to 193 tokens and cited the project AOP source table [22] in Section 3. Formatter then passed structural/citation checks. Advisory word-budget warnings remain.
- Solar also added limited bold emphasis to Section 2 identifier results and Table 3 psychiatric/PGx findings. References were unchanged.
- Final Markdown SHA-256 `e2ec727b17b6056effd47e377deaa93435111516008748ab0679d03f57bb7e6c`; final DOCX SHA-256 `e8a8e7b1c34554c207441d36222e85cea74a878bf357a9e91e0d8655bde9bc82`. Final DOCX: 10 Word pages, 11 pt body, 3 tables and 4 embedded figures.
- Table page map: Table 1 p.2; Table 2 p.7; Table 3 p.8. Figure/caption pages: Figures 1-2 p.3, Figure 3 p.4, Figure 4 p.5. Full page-image visual review NOT VERIFIED because PDF export stalled.
- Protected canonical report pair unchanged (Markdown `78209cc7449f5353c7dd0ae64fa3c9374b47887f17cb3a17f70c9f1592aa551f`, DOCX `b1216cee887a951423f40daca83ed2c5a7e2a4fad0b8cc3aca23bf3198611757`). Original/display Figure hashes match the manifest. No canonical replacement and no GitHub operation.
- Previous review DOCX was preserved as `report_before_final_polish.docx`; the intermediate pre-bold DOCX is `report_pre_bold.docx`.
- Overall status CONDITIONAL PASS pending human visual review.


### Figure provenance clarification (2026-12-20)

- Final candidate image byte streams were compared against the preserved `report_final3.docx` baseline and match for all four images.
- The current `experiment/tables/final_figure_manifest.csv` hashes differ from the report baseline/review images for Figures 1-3; Figure 4 matches. The manifest was not edited and no figure was regenerated. This is an existing provenance discrepancy, not a change in this final polish.
- Review validation documents were corrected to distinguish baseline-image preservation from manifest-hash verification.


### Final polish closeout (2026-12-20)

- OpenCode was invoked with `upstage/solar-pro4 --variant max`. The first invocation checked the draft but made no edits; four bounded Solar edit passes then changed the Abstract, placed the existing project citation [22] on the AOP source-table statement, and added limited Markdown bold to existing Section 2 and Table 3 findings. The final draft was copied byte-for-byte from Solar's workspace.
- Formatter warnings are advisory: Section 1 422 versus 300 guidance; whole document 2,472 versus 3,200-3,800 editorial range; Figure 4 caption 39 versus concise target. No minimum-length requirement or validation threshold was changed.
- Microsoft Word confirmed 10 pages, tables 1-3 each on a single page, four inline figures, and figure/caption page pairing. Full-page visual inspection remains NOT VERIFIED because Word PDF export did not complete.
- Updated review artifacts: `skill_before_after.md`, `report_comparison.md`, `validation_result.md`, and `figure_validation.md`. Figure provenance note: final embedded images match the preserved report_final3 baseline; the current Figure manifest differs for display Figures 1-3 and matches Figure 4.
- Final candidate remains review-only. Canonical report pair remains unchanged; no GitHub commit/push.


### FINAL SUBMISSION closeout (2026-12-20)

- Resumed from the approved review candidate; no Solar process was running. Existing OpenCode and Word processes were observed but not terminated. Local `HEAD` and `origin/main` were both `f8071f9491d6fa7472043a6d8bea0e679d292bd4` before publication work. The existing `.archive/final_submission_review/pre_canonical_promotion/` backup contains 16 files (2,547,644 bytes).
- Figure mismatch cause: the approved report uses the review-build image set under the local scientific-review archive. The then-current canonical Figure 1-3 files were produced by a later, smaller-type variant. The review-build script was adapted to write to canonical repository paths and to write its manifest under `experiment/tables/`. Regenerated Figures 1-3 byte-match the approved DOCX images; Figure 4 was already identical. No figure data or content was changed.
- Approved DOCX promoted byte-for-byte: SHA-256 `e8a8e7b1c34554c207441d36222e85cea74a878bf357a9e91e0d8655bde9bc82`. The Solar Markdown was changed only in four image paths from local `.archive` paths to canonical `experiment/figures/final/` paths; reversing those four substitutions yields the original Solar Markdown byte-for-byte (original SHA-256 `e2ec727b17b6056effd47e377deaa93435111516008748ab0679d03f57bb7e6c`; repository Markdown SHA-256 `b838fe366b50f4bf241c975c2599a97300cda90a83e7de31b17e3b8f793cc091`).
- Delivery Skill SHA-256 `846cc771e8f41e691ffdb84292c0e3a3a1f833175aab2ec9d03b4c02b5a378b0`; delivery Formatter SHA-256 `9ab34ba047ecd952b796211bf7b802992c49448cbd05a5378f0448041e148cf3`. Changes were limited to canonical Figure paths; report scientific prose was not changed. Final figure-generation script SHA-256 `5d79b8bdf3a362682bfeaaae3e9e01a8458a91e45ba0b8d3f33ba8cd6e133c6c`.
- Final image SHA-256: F1 `bdf0cbb509bfa81e9adb5dbc48ccabe9c76d2ae7f5c4e18286fad3f78452bd25`; F2 `b2cfd13df96b6176f6c1dabb8b16317051dd5bc81b61610c51446f06ed3cdfa4`; F3 `749752460d04cf3fcf17c0d3f1a5b96d7fbbd4235839caab8a0dc8eb7c4d267f`; F4 `9477f92cf3eaba2df976fa841a1978240fc8e37df5edcd7e5e6e0f9575d6e5fd`.
- The report-input manifest has 50 Required paths and 0 missing local paths after removing three superseded authoring-helper entries. Report registry, psychiatric/PGx summary, final Figure manifest, generator, final Figures, formatter, Skill, report, and logs are designated current inputs/support.
- Final Word content remains the approved 10-page, 2,472-word report with 193-word Abstract, 4 figures, and 3 tables. Full-page raster review remains NOT VERIFIED (Word PDF export previously stalled); bibliography has not received a new external source audit.
- Publication checks and exact explicit staging review are in progress; no Solar rerun or push has occurred at this log entry.


### FINAL SUBMISSION pre-push verification (2026-12-20)

- Approved report was promoted to `report/report.docx` without rebuilding; it remains SHA-256 `e8a8e7b1c34554c207441d36222e85cea74a878bf357a9e91e0d8655bde9bc82`. `report/report_content.md` is Solar-authored original text with only the four Markdown image paths normalized; SHA-256 `b838fe366b50f4bf241c975c2599a97300cda90a83e7de31b17e3b8f793cc091`.
- Corrected Figure generator completed successfully. F1-F3 output hashes match the approved DOCX media and preserved baseline; F4 remains byte-identical. `final_figure_manifest.csv` now writes to `experiment/tables/` and records the canonical image paths.
- Formatter reproduction using an archive-only output succeeded: 10 rendered pages, 11 pt body, figure embedding and structure checks passed. Advisory length warnings were retained; no validation threshold was weakened. This test output is not the approved report. Full-page visual raster inspection remains NOT VERIFIED.
- Manifest now contains 94 entries and 59 unique paths carrying a Required qualifier; all 59 exist locally. Seven required paths are newly added to the repository candidate: the verified reference registry, psychiatric/PGx summary, final figure manifest, three current composite Figures, and their generator.
- Current publication changes are explicitly scoped to the approved report pair, report Skill/Formatter paths, final figure assets/generator/manifests, README instructions, and audit logs. No Solar call, scientific data analysis, or report prose edit was made. No GitHub operation has occurred yet.


### FINAL SUBMISSION publication verified (2026-12-20)

- Commit `c263d1253534c6de4c6a9c73e6cfbefa567014fd` was pushed successfully to `origin/main`; a fresh fetch confirmed local HEAD and remote main are identical. GitHub shows the repository as Public and renders the updated root README.
- Remote main contains 101 files totaling 36,436,936 bytes. All 59 unique Required-qualified Manifest paths exist remotely. The 17-file release commit contained 7 new files and 10 updates; it deleted no tracked files. `.archive`, `.venv`, temporary formatter output, and superseded local helper assets were excluded.
- Remote Git blobs for all 17 changed paths match the local Git-clean content; the approved DOCX, Markdown, current Skill, Formatter, and all four current Figure images match byte-for-byte.
- The report remained unchanged after the successful isolated Formatter check; Solar was not rerun. The working tree is clean.
