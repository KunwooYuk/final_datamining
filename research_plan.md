# Rubric-led research plan

Updated: 2026-12-14  
Current stage: STEP 07 first report test failed; submission-repository staging is conditional and report generation is not complete.
Status authority: [PROJECT_STATUS.md](PROJECT_STATUS.md)

For report title and primary-question wording, use the user-approved question in `skill/evidence-report/SKILL.md`; the operational evidence-linkage question below does not replace it.

The pre-redesign plan and rubric crosswalk are preserved in `experiment/archive/plan_before_rubric_redesign_20261212/`. All data, code, API responses, audits, figures and logs from STEP 01 through STEP 04-2 remain in place. This revision redirects the remaining work toward scored analyses and final report outputs; it does not restart completed validation.

## 1. Purpose and guardrails

Use public database records and credible published studies to review previously observed central nervous system adverse effects and drug interactions, explain their supported biological links, and identify evidence relevant to adverse-effect prevention. The INCB lists and supplied PubChem crosswalk are candidate-identification inputs, not evidence of efficacy, toxicity, or legal status in Korea. The course guide explicitly distinguishes list rows from unique chemicals and requires manual review of mixtures, isomers, salts and uncertain mappings.

Do not rank chemicals by toxicity, search for new harmful combinations, recommend combinations, or explore conditions that increase toxicity. Review only interaction cases already reported in credible sources. Call an interaction synergistic, additive or antagonistic only if suitable combination experiments support that classification. Otherwise report the interaction as indeterminate or mechanistically plausible without demonstrated synergy. Never translate a shared target, gene, pathway or network node into proof of an adverse outcome.

## 2. Proposed scientific questions

**Primary question.** For an approved, identity-resolved INCB-listed chemical with prior credible CNS safety literature, what evidence links its measured assays, targets and metabolism to documented neurobehavioral, learning/memory, neurodegenerative or psychiatric outcomes, and how strong and context-compatible is each link?

**Interaction question.** In a previously published co-exposure or drug-interaction case involving the approved chemical, what was directly observed, what biological convergence is supported, and does a valid mixture experiment establish synergy or only a possible mechanism?

**Individual-variation question.** What published evidence connects pharmacogenetic variants, metabolizer phenotypes or other explicitly documented population factors to differences in response or adverse effects? Distinguish clinical guidance, observed association and mechanistic hypothesis. Do not predict individual probabilities without patient data.

### Approved outcome scope (2026-12-12)

The user approved AO 341 as the focal outcome, AO 352 as supplemental, and psychiatric association and individual response variability as bonus analyses. Existing AOP 12/13/48 results are retained and used only where actual study conditions match. Developmental and adult work, exposure timing/duration, species, and receptor action are kept distinct. The user approved reviewing already reported interaction cases without presuming synergy, and confirmed that no new harmful combinations, toxicity ranking, or toxic-effect optimization will be pursued.

### Adopted STEP 04-3 cases and collection results

The bounded shortlist is in `experiment/tables/candidate_shortlist.csv`. Current processed master and validation files were joined by exact `source_record_id`; cocaine (Yellow NC 004), phencyclidine (Green PP 005), and methadone (Yellow NM 002) each have a CAS/CID/InChIKey match and validation status `CID_and_CAS_RN_match`, and none appears in the 81-row manual-review queue. This establishes identity status only, not candidate-specific biological coverage.

The recommended primary case is the published mouse sequence PCP at P7 followed by sub-acute Δ9-THC at P55–80 (PMID 28648819). The paper reports potentiated changes in novel-object-recognition and Morris water maze outcomes and schizophrenia-related behavioral phenotypes. It does not by itself establish a formal toxicological synergy classification; its sequential exposure is not chronic developmental co-exposure. INCB Green PT 002 is flagged for isomer/scope review and must not be treated as an exact Δ9-THC mapping. Use the paper-defined exposure as an external co-exposure unless separately resolved.

Cocaine plus ethanol is an alternative case with a controlled adult-human PK study (PMID 14636972; cocaethylene formation measured), but the cited trial is not a learning/memory study and does not test formal synergy. Methadone is an optional PGx auxiliary anchor: the 2024 CPIC guideline discusses CYP2B6-associated pharmacokinetic variation but does not support genotype-based changes to standard prescribing; label-level benzodiazepine warnings are class-level and are not evidence for a specific methadone–diazepam experiment.

The user approved proceeding with these roles. STEP 04-3 collection reuses the PCP STEP 04-2 linkage probe and adds candidate-scoped ChEMBL, UniProt, CTD, Reactome, PubMed, ClinPGx and Open Targets queries. The normalized tables and query outcomes are under data/processed/step04_3/ and experiment/tables/step04_3_database_coverage_status.csv. CTD disease associations, psychiatric term subsets, structured interaction/PGx appraisals, source linkage edges and Matplotlib figures were generated. ClinPGx and Open Targets results are bounded query outcomes; empty normalized files are not biological null findings.

Collection summary: 4,488 ChEMBL activities; 32,788 CTD chemical-gene rows; 1,014 CTD chemical-disease rows; 483 PubMed records; 5 UniProt accessions; 16 Reactome memberships; 18,522 explicit linkage rows. See data/processed/step04_3/analysis_summary.json and unique_identifier_summary.csv for exact distinct-ID counts and caveats. The PCP–THC paper reports sequential neonatal/adult mouse exposures and behavioral potentiation; formal synergy/additivity remains unclassified. The cocaine–ethanol study gives direct PK evidence; methadone CPIC evidence records CYP2B6 PK variation but no genotype-based prescribing change recommendation.

### Earlier recommended outcome scope (historical wording)

Keep AO 341 (learning and memory impairment) as a focal outcome because it anchors the existing AOP work. Treat neurodegeneration/AO 352 and psychiatric diagnoses or symptoms as connected secondary outcome domains. AOP 12, 13 and 48 become **mechanism-reference overlays**, not mandatory inclusion filters or a claim that every selected chemical follows these pathways. Use an AOP only when species, tissue/brain region, life stage, exposure pattern/duration and receptor action direction match the underlying evidence.

This broader evidence frame is recommended because the rubric separately rewards psychiatric disease and individual-response analysis, while the course guide asks for chemical, assay, gene, protein, pathway, adverse-effect and published interaction evidence. Limiting every result to three AOP graphs would omit relevant records and could force incompatible studies into one causal chain. AOP 12/13 developmental chronic antagonist context remains distinct from AOP 48 adult agonist-driven sustained overactivation; AOP 48 does not define one universal duration.

## 3. Case unit and inclusion/hold rules

The proposed unit is **one identity-resolved INCB-listed chemical plus one already documented interaction/co-exposure case if a suitable published case exists**. The interacting partner need not be an INCB-listed chemical, but its identity and the source's actual exposure must be clear. Do not select a pair because it appears biologically promising. If no well-supported case is found for the user-approved chemical, report that limitation and do not manufacture a combination; the user may then decide whether to change the case scope.

| Decision axis | Include in analysis | Hold from shortlist / report limitation |
|---|---|---|
| Chemical identity | Specific INCB record and scope retained; CID-returned structure and full InChIKey agree; CAS cross-reference checked where present; salt/stereochemistry and source list/schedule recorded | Unresolved CID reuse, broad isomer wording, mixture/plant material/reporting code, or unexplained structure conflict stays in manual review; never delete the source row |
| Public evidence availability | Stable source IDs resolve a chemical-specific target/mechanism or curated toxicogenomic record, and an independent outcome/literature record can be linked; aim for at least three databases contributing useful records across the case | An API being available is not coverage. A timeout is unknown; a completed zero-hit query is no result only for that exact query. Sparse PGx/LINCS coverage does not become a negative biological finding |
| Interaction case | Prior clinical, epidemiologic or controlled experimental report describes the co-exposure and an adverse or neurobehavioral endpoint; original reference and context can be checked | Review-only speculation or a database co-treatment tag without study appraisal cannot establish synergy; retain as a lead, not a finding |
| AOP fit | Map a chemical-specific observation to the exact official Event/KER ID only when endpoint and context align | Target binding, gene association, pathway membership, shared ID or incompatible exposure context cannot support a complete AOP claim |
| Psychiatric/PGx | Disease and variant/phenotype annotations have stable IDs and traceable references; evidence type and population context are available | Disease association is not treatment benefit or causality; no patient-level prediction without patient data |

The three-database target is a study-feasibility and rubric-coverage target, not an exclusion based on biology or a score of hazard. If it cannot be met after targeted retrieval, document the missing sources and ask the user whether to narrow or replace the case.

## 4. Two linked collection axes

### Axis A — chemical-centered evidence

1. INCB row, list, schedule, original name/CAS and PubChem CID/full InChIKey/InChI/SMILES.
2. ChEMBL molecule form, target, assay, document, activity endpoint/value/unit/relation, organism, cell system and assay conditions.
3. UniProt accession, protein/gene identifiers, organism, isoform and cross-references.
4. Reactome stable pathway/event IDs and membership; retain orthology-inferred status.
5. Metabolism evidence, including enzyme/substrate/inhibitor or metabolite records when a source provides them. Do not infer metabolism from a gene/pathway name alone.

### Axis B — disease and adverse-effect evidence

1. CTD curated chemical–gene/protein, chemical–disease, chemical–phenotype and exposure records; separate imported annotations and computed/inferred relations.
2. PubMed primary literature describing neurotoxicity, learning/memory outcomes, neurodegeneration, psychiatric disease/symptoms or a prior interaction; capture PMID/DOI, species/population, model, tissue, life stage, exposure, endpoint and direction.
3. ClinPGx chemical/gene/variant, guideline, label and clinical annotation records; capture allele/variant IDs and metabolizer phenotype where provided.
4. Disease-associated genes/proteins and Reactome pathway links, joined using NCBI Gene ID, UniProt accession and Reactome stable ID.
5. Existing AOP-Wiki Events/KERs as a separately labeled mechanistic reference. Do not add edges based on similar event wording.

### Integration and evidence table

Use official identifiers first: INCB source record → PubChem CID plus full InChIKey/form → ChEMBL molecule/assay/target → UniProt accession and gene ID → Reactome pathway/event. Link CTD using its chemical/gene/disease IDs and PubMed using PMID/DOI. Link ClinPGx using its accession and actual external variant/gene/chemical cross-references. Preserve one-to-many mappings and rejected alternatives.

Each claim is a row in `evidence_table.csv` with claim ID, source DB and record ID, subject/object IDs, relation, evidence class, directness, effect direction, assay/population/model, species, tissue, life stage, exposure/dose/time if supplied, PMID/DOI, retrieval date and limitations. Use at least these evidence classes: direct chemical assay; direct measured adverse outcome; curated literature association; clinical/epidemiologic observation; pathway membership; computational inference; mechanistic hypothesis. AOP event evidence and KER evidence are separate classes. A KER claim needs evidence for both endpoints and their relationship under compatible conditions.

## 5. Database roles and collection policy

| Source | Axis/role | Planned minimum fields | Collection rule |
|---|---|---|---|
| ChEMBL | A: structures, forms, assay, target, mechanism and available metabolism evidence | ChEMBL IDs, structure key, target component, assay/document IDs, endpoint/value/unit/relation, organism, conditions | Exact validated chemical ID/form; retain unlike endpoints separately |
| UniProt | A+B: protein/gene identity and cross-reference | Accession, isoform, organism, gene ID/name, reviewed state, xrefs | Resolve proteins after target records exist; symbols alone are not join keys |
| CTD | A+B: curated toxicogenomic and outcome associations | Chemical/Gene/Disease/Phenotype IDs, taxa, relation/action, PMID, curated/inferred state | Targeted query or selected download; keep curated, imported and inferred records apart |
| Reactome | A+B: pathway membership | Stable pathway/event IDs, participants, species, inferred flag, external IDs | Use exact protein/gene IDs; pathway membership is not chemical-induced change |
| ClinPGx | B: PGx annotations and clinical guidance | ClinPGx accession, chemical/gene/variant IDs, phenotype, annotation/guideline level, references | Query only approved case; missing PGx annotation is reported as no coverage for query, not absence of genetic effect |
| PubMed | B: literature and interaction evidence | PMID, DOI, title/year, abstract if available, study type, population/model/context/outcome | Screen primary sources; search hit alone is not evidence |
| AOP-Wiki | Cross-cutting mechanism reference | Existing AOP/Event/KER IDs, source relation, applicability and evidence level | Reuse STEP02 official snapshots/audits; retrieve no duplicate AOP data unless the approved question needs a specific update |
| LINCS | Optional context only | Perturbagen/signature, exact chemical form, cell model, species, dose/time, measured/inferred genes | Not required; previous endpoint timeout remains documented. Use only if an approved case has a verifiable signature and interpretable conditions |

Before public GitHub inclusion, verify each source's reuse and redistribution conditions. Keep full raw responses for selected records only; do not download full database dumps. Save query, date, software, endpoint/version, raw response, pagination state, row count and error/zero-result state.

## 6. Rubric execution and analysis outputs

The detailed item-by-item plan and completion gates are in `experiment/tables/rubric_execution_matrix.csv`. High-value analyses are:

- **Chemical-to-target-to-pathway:** connect assay records to target components, UniProt genes and Reactome pathways; show measured assay context without pooling incompatible IC50/Ki/EC50 values.
- **Outcome/disease linkage:** connect CTD and primary-paper claims to genes/proteins/pathways and the documented adverse outcome; preserve positive, null and contrary evidence.
- **Prior interaction review:** describe the actual co-exposure and measured outcome. Compare direct combination experiment, human observation and mechanistic convergence; classify synergy only with suitable direct mixture evidence.
- **Psychiatric and PGx analysis:** separately report disease association, therapeutic indication, adverse reaction and variant-guided response. State population, allele/phenotype and clinical evidence level.
- **Context sensitivity:** stratify or annotate by species, tissue, developmental/adult stage, acute/chronic pattern and receptor action direction. AOP 12/13 and 48 remain distinct overlays.

Planned processed outputs under `data/processed/` include `chemical_assays.csv`, `chemical_targets.csv`, `metabolism_evidence.csv`, `adverse_event_evidence.csv`, `disease_associations.csv`, `pharmacogenomics_evidence.csv`, `literature_records.csv`, `identifier_crosswalk.csv` and `evidence_table.csv`. Planned analyses under `experiment/` include `interaction_evidence.csv`, `network_nodes.csv`, `network_edges.csv`, `sensitivity_analysis.csv`, `analysis_summary.md`, and reproducible scripts for collection, integration, analysis and figures. Only create outputs supported by actual returned data; empty results and request errors receive explicit statuses.

### Matplotlib figures

Generate three to five report figures from the same frozen processed tables:

1. **Two-axis evidence map:** chemical → assay/target/gene/pathway and disease/adverse outcome → gene/pathway, with evidence-class styles and source labels.
2. **Assay/target summary:** visualize records by target and assay type/standard endpoint; use separate panels or scales for distinct measures and display units, relation and species.
3. **Outcome evidence matrix:** chemical/gene/pathway by neurobehavioral, memory, neurodegenerative and psychiatric outcome; annotate citation count only as retrieved record counts, not risk.
4. **Previously reported interaction evidence map/table:** study context and observed outcome; visually separate direct mixture evidence from mechanistic hypothesis and counterevidence.
5. **Psychiatric/PGx evidence view:** variants/metabolizer phenotypes and cited evidence level; include only if useful records exist.

Every plot must be regenerated by code, use report-readable labels, have a source-linked data table and explain that missing records are not evidence of no effect. No centrality or pathway count will be presented as toxicity or causal strength.

## 7. English report blueprint

Target: **10–12 pages**, hard maximum 20 pages including figures/tables as required by the instructor. `experiment/tables/report_blueprint.csv` gives a proposed page budget totaling 12 pages.

1. Abstract (0.5)
2. Introduction and research questions (1.0)
3. Data sources and case definition (1.25)
4. Integration and methods (1.5)
5. Chemical-centered results (1.5)
6. Disease and adverse-outcome results (1.5)
7. Previously reported interaction case (1.25)
8. Psychiatric and pharmacogenomic variability (1.0)
9. Discussion, counterevidence and limitations (1.0)
10. Prevention-oriented conclusion (0.5)
11. References (1.0)

Use tables/figures to carry counts and joins; keep prose for interpretation, contradictions and limitations. The report is English; project documentation and Skill may be Korean. Solar Pro4 must generate the report from the committed Skill, data and experiment outputs.

## 8. Solar Pro4 Skill and conclusion-level reproduction

The future `skill/evidence-report/SKILL.md` must define the research purpose; exact input files and read order; analysis scripts; figure/table sources; English voice and section structure; citations; direct vs indirect evidence; AOP context rules; missing/error handling; no invented facts; safety boundary; 10–12 page target/20-page maximum; and final validation checklist.

Reproduction procedure: freeze data and code with a checksum manifest; run collection replay from stored responses and all deterministic processing/figure scripts in a clean environment; compare row counts, identifiers, directions, evidence classes and figure data; have Solar Pro4 generate a second report from only repository `data/`, `experiment/` and `skill/`; compare a structured claim checklist (case identity, key evidence, interaction verdict, psychiatric/PGx conclusion and uncertainty). Exact wording need not match. Core conclusion direction, evidence classification, cited records and uncertainty must not change. Revise the Skill or code and regenerate when they do; do not manually edit the generated report prose.

## 9. Existing assets: retain and reuse

**Core analytical inputs:** official INCB PDFs/workbook/class guide; `chemical_master.csv`, `mapping_validation.csv`, `manual_review_queue.csv`; raw and processed AOP 12/13/48 data; `aop_step02_final_audit.csv`; AOP collection/figure scripts and final figures. Reuse only the identity-resolved rows for an approved case; retain held rows and review reasons.

**Workflow and supporting assets:** PubChem raw responses/manifests; source registry; identifier and evidence-class designs; CTD download inventory and database feasibility matrix; selection criteria; STEP02/03 attempt logs; report and reproducibility rubric audit. These support provenance and rationale but are not biological outcome findings.

**Technical example only:** `data/raw/step04_2_probe/` and its PCP join tables demonstrate endpoint/identifier behavior. They are not study evidence unless the user later selects PCP and the original studies are reviewed. The LINCS timeout remains an access failure.

**Archive only / retain:** pre-redesign research plan, project status and rubric crosswalk in `experiment/archive/plan_before_rubric_redesign_20261212/`; old figure versions and their visual history. Do not delete any earlier files.

## 10. Remaining stages and decision gates

| Stage | Work and principal deliverables | Completion gate |
|---|---|---|
| STEP 04-2 — scope approval | Confirm AO/outcome scope; whether an already reported interaction case is required; nominate candidate(s) or approve a shortlist process; set organism/life stage/exposure context | User approval recorded in candidate manifest; no new bulk query before this |
| STEP 04-3 — targeted collection/integration | Collect bounded records only for the approved case; raw/API snapshots, cleaned tables, evidence table and identifier crosswalk | Provenance for every claim; errors vs zero hits; ID/form/species/context validation; at least three useful database contributions targeted or limitation reviewed with user |
| STEP 05 — interaction and biological analysis | Compare direct interaction/outcome observations, chemical targets/metabolism, disease axis, counterevidence and context-fit AOP links; sensitivity by evidence class | No unsupported causality; synergy only with suitable mixture experiment, otherwise indeterminate |
| STEP 06 — psychiatric/PGx analysis | Disease association plus variant/metabolizer evidence; tables and optional figures | Traceable claims and clear evidence/population limits; no patient probability prediction |
| STEP 07 — visual synthesis | Generate report figures/tables and validate each against data | All counts/edges trace to source CSV; readable at report scale; source-linked captions |
| STEP 08 — Skill and Solar Pro4 report | Build Skill and generator; generate English DOCX/PDF | All required content, citations, hard page limit and conclusion assertions pass |
| STEP 09 — GitHub/reproduction | Prepare README, requirements, source/license manifest, checksums; clean run and Solar Pro4 second generation; repository publication | Conclusion-level comparison stable; license checks complete; final review before submission |

See `experiment/tables/revised_remaining_steps.csv` for outputs and detailed completion rules. No new feasibility stage is planned.

## 11. Decisions requested before STEP 04-3

> Historical decision gate; superseded by the user approvals recorded in the STEP 04-3 and STEP 05 sections below. Do not treat the requests or hold instruction in this historical section as current.

1. **Outcome scope:** approve AO 341 as the focal outcome, with AO 352/neurodegeneration and psychiatric outcomes as secondary domains, and AOP 12/13/48 as optional context-matched overlays; or request a different outcome scope.
2. **Interaction case:** approve a case unit of one INCB-listed chemical plus one previously documented co-exposure/interaction if credible evidence exists; if no qualifying case exists, report no suitable case and seek a scope adjustment rather than inventing one.
3. **Candidate selection process:** nominate candidate(s) from the existing master, or approve a small evidence-based shortlist using existing master flags and already known public literature before any bounded queries. The technical PCP example is not a recommendation.
4. **Applicability context:** specify or approve the species/model and whether developmental chronic exposure, adult exposure, or both are relevant to the reported evidence. Do not merge AOP 12/13 and AOP 48 conditions.

Until these decisions are made, all existing materials are preserved and no STEP 04-3 collection is authorized.


## STEP 05 analysis implementation note (2026-12-13)

The approved AO 341/AO 352 scope, Human-primary and Mouse/Rat-supporting species scheme, existing cases, and no-risk-ranking/no-harmful-combination rules were applied in `experiment/scripts/analyze_step05.py`. The analysis reuses STEP 04-3 staged data without new database queries. ChEMBL endpoints remain separated by type, units, relation, assay type and target species; assay organism is only populated from exact assay-detail records. CTD disease names are screened with explicit keyword categories and remain association/coverage signals only. Existing AOP networks are contextual; this step does not claim a chemical-specific complete AOP. Detailed results and limits are in `experiment/step05_integrated_analysis.md`.

## STEP 05 final refinement (2026-12-13)

The approved scope and all staged inputs were retained. The STEP 05 analysis was rerun offline after figure refinements; no database was added and no API request was made. Counts remained 4,488 ChEMBL activity rows, 254 Target ChEMBL IDs, 80 network nodes and 123 source-supported directed edges. The case matrix was made more readable without changing the underlying appraisals, and the identifier network now distinguishes target/protein/pathway names from their IDs and marks complex/family targets. Target organism and assay organism remain separate.

All seven figure PNGs were checked for approximately 320 DPI; the seven paired PDFs were checked for valid PDF headers. CSV-backed figure totals for target metadata and analysis-scope categories equal 254. The edge-class audit sums to 123 including the 3 validated CAS + full-InChIKey chemical bridges. No edge or AOP relationship was added for visualization. The full network remains dense and should be placed in a landscape appendix; proposed main-text/appendix placement and residual limitations are in `experiment/step05_integrated_analysis.md`.

STEP 05 remains complete and awaits user review. STEP 06 Skill construction and Solar Pro4 report generation have not started.


## STEP 05 completion and current disposition (2026-12-13)

STEP 05 integrated analysis is complete using staged STEP 01-04 data only; the script made zero API calls. Outputs are organized under `data/processed/step05/`, `experiment/tables/step05/`, and `experiment/figures/step05/`. The analysis covers AO 341 as primary, AO 352 as supplemental, bounded psychiatric/PGx evidence, Human primary and Mouse/Rat supporting evidence, ChEMBL target/assay contexts, identifier-linked network evidence, and context-aware AOP assessment.

Six core figures and one supplementary CTD term-screen figure are saved as 320-DPI PNG and vector PDF, with aggregate data in CSV. Key counts and interpretation limits are summarized in `experiment/step05_integrated_analysis.md` and `data/processed/step05/analysis_summary.json`. CTD/Open Targets relationships are associations, not causal findings. Formal synergy/additivity is indeterminate for the reviewed cases; no patient-level adverse-effect probability was estimated.

STEP 05 is complete and awaits user review. STEP 06 Skill construction and Solar Pro4 report generation have not started. Do not mark the report/reproducibility rubric item complete until the English DOCX/PDF, page limit, and conclusion-stability checks are actually done.


## STEP 05-SIMPLIFY (2026-12-14)

The professor example has been reviewed as a model for question-focused visualizations, traceable source data and concise report tables. The project now has two body-figure candidates: a database identifier-linking framework and a separate biological/process evidence map with independent panels for the focal sequential mouse study, the human PK comparator and the methadone pharmacogenomic guideline. The complete network remains a reproducibility/source artifact, not the report's main figure.

Core counts and interpretations are unchanged. Report-ready tables and figure source trace files are under `experiment/tables/step05_simplified/`; figures are under `experiment/figures/step05_simplified/`. No Skill or final report has been generated. STEP 06 remains pending user review.
