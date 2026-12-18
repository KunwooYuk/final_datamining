---
name: evidence-report
description: Generate a concise, evidence-traceable English report from the approved INCB safety project data, analyses, audits, and figures. Read before drafting; preserve scope and do not collect new data.
---

# Evidence Report Skill

## 1. Purpose and boundaries

Write the final English report from the completed STEP 01–05 project. Solar's role is report author, not a new research analyst: explain the already completed data collection, curation, identifier linkage, comparisons, and evidence-based judgments alongside relevant published findings. Do not present published observations as experiments performed by this project. Do not let the literature summary obscure our project's analytical contribution.

Use saved and audited project materials only. Do not perform new database queries, literature searches, chemical/case selection, exploratory analyses, or harmful-combination discovery while preparing the report. Do not change source data, analyses, conclusions, or Figures 1–4 to strengthen prose. When invoked for report generation, complete only the user-authorized task; this Skill does not itself authorize new data transfer, external queries, or scope expansion.

## 2. Repository preflight and input selection

Work from the repository root and use relative paths. Before writing:

1. Read `README.md`, `PROJECT_STATUS.md`, and `research_plan.md`. `PROJECT_STATUS.md` is the current scope/status authority; `experiment/logs/attempt_log.md` documents history, not current truth.
2. Read the repository rubric `데이터마이닝-채점기준표.txt`, course guide `data/raw/incb/INCB_수업안내.md`, and instructor review slides `Downloads/w14-1-Final_Project_Network_Review_KO_v2 (1).pdf`. The user confirmed these course materials were provided for this assignment and may be included in the submission repository; that confirmation does not grant rights to unrelated database or article content. If a PDF cannot be read in the active runtime, use the included rubric, course guide, and `experiment/tables/final_rubric_audit.csv`; disclose the PDF as unread rather than claiming it was reviewed.
3. Read `experiment/tables/report_input_manifest.csv` and use its actual column names and values. Its columns are `File path`, `File role`, `Required or optional`, `Related report section`, `Supported claim`, `Evidence type`, `Source traceability`, `Interpretation limitation`, and `Public redistribution status`. The `Required or optional` field has values including `Required`, `Optional`, and specific required/optional qualifiers; blank values are not a status. Historical/supplementary material is identified in `File role`, while reuse terms are recorded separately in `Public redistribution status`. Do not invent a `reuse-status` field or new manifest categories. Resolve ambiguous/blank entries by inspecting the row and source; do not assume they are required or reusable.
4. Read the available project-authored validation/reporting inputs: `experiment/final_research_audit.md`; `experiment/tables/final_claim_validation.csv`; `experiment/tables/final_rubric_audit.csv`; `experiment/tables/final_figure_review.csv`; `experiment/tables/step05_simplified/table1_database_extraction_summary.csv`; `experiment/tables/step05_simplified/table2_key_findings.csv`; `experiment/tables/step05_simplified/table3_attempts_mistakes_improvements.csv`; `report/approved_evidence_brief.md`; and the final Figure 1–4 source tables. Check each manifest row for workflow role and rights note.
5. The project's source-level validation and data analysis were completed before report generation. Use the validated claims, curated evidence appraisals, stable record identifiers, source links, and stated limitations as the report evidence. Do not re-open or re-analyze raw database exports, API responses, full-text article files, or full abstract payloads during Solar report writing. Paths listed only for provenance may be absent from the Solar input copy; do not treat that as a new analysis failure.
6. Confirm that every required Solar-authoring input and all four approved figures exist in the supplied execution copy. If a required authoring input is missing, or the supplied summaries/audits materially conflict, stop and report the exact file and discrepancy. Do not silently repair or replace results.

Use only files supplied in the isolated report-authoring copy. Do not traverse into parent/source repositories, read excluded raw exports, search for hidden or ignored files, or access external sources. Project-relative provenance paths in summaries identify the prior validation trail; they are not instructions to fetch those files during report writing.

Solar is the report author, not a new research analyst. Do not run saved-data analysis, visualization, collection, or database-query scripts while drafting. The saved-data commands in `README.md` are for separately authorized local reproduction only.

## 3. Approved scope and case roles

Keep the approved study scope fixed:

**Approved primary research question:** Can integrating multiple biological databases explain the biological mechanisms of reported learning and memory impairment and adverse effects related to drug interactions involving INCB-controlled substances? Use this wording as the report title's scope guide, state it in Report Section 1, and answer the same question in Report Section 5. The title must reflect the approved scope and must not claim toxicity enhancement, clinical causation, or a newly discovered harmful combination.

- Primary adverse outcome: AO 341, *Impairment, Learning and memory*.
- Supplemental outcome: AO 352, *Neurodegeneration*.
- AOP 12 is the central mechanistic reference. AOP 13 and AOP 48 are comparison contexts only when actual study conditions fit.
- Human evidence is primary for human applicability and clinical interpretation. Assess directness for each specific question separately from species priority: the focal mouse study is direct observational evidence for its mouse behavioral endpoints, while the separate human PK comparator cannot substitute for the focal behavioral evidence. Do not merge studies with different questions, species, endpoints, or designs into one direct causal claim. Mouse and rat findings remain animal evidence.
- The focal safety case is the already published sequential PCP/Δ9-THC mouse study (PMID 28648819).
- The cocaine–ethanol human PK study (PMID 14636972) is a separate interaction comparator, not direct AO 341 evidence or part of the focal mechanism.
- The methadone/CYP2B6 CPIC guideline (PMID 38863207) is a separate PGx/individual-variability case.
- PMID 32163506 may be used as a separate adult-rat context only if the validated literature record supports the claim; it is not a direct replication or contradiction of PMID 28648819.
- Psychiatric and PGx analyses are required supporting discussions for the bonus rubric, bounded by the actual stored evidence.

**Supporting analytical questions:** Use the approved plan's interaction question to assess what existing studies directly observed and whether a formal mixture model supports synergy/additivity; use its individual-variation question to assess evidence for genetic/metabolizer/population differences. Do not broaden either question beyond the approved case list.

The detailed interpretation boundaries for these cases are in Skill Section 10. Do not extend the approved scope.

## 4. Final report structure, content, and length

Use the following six main sections. The page allocation is a guide, not a forced page break:

In this Skill, labels written as `Report Section N` refer to the final paper outline below, not to the numbered Skill sections.

| Section | Required content | Suggested length |
|---|---|---:|
| 1. Introduction & Data Sources | Research question, scope, and database contribution summary | ~1 page |
| 2. Data Integration & Analysis | Data preparation, identifiers, integration, analytical methods, Figures 1–2 | 1–2 pages |
| 3. Biological Mechanism | Biological explanation of AOP 12, Figure 3, and evidence/applicability boundaries | 1–2 pages |
| 4. Integrated Results | Our analysis findings, published case observations, evidence-based judgments, Figure 4 | 2–3 pages |
| 5. Discussion & Conclusion | Psychiatric and PGx analyses, methodological improvements, overall limits, prevention meaning, answer to research question | 2–3 pages |
| 6. References | Verified scientific and database sources | ~1 page |

Aim for 8–10 pages and about 3,000–3,800 words of report body. Keep references separate in the word audit; about 4,150 words total including references is a recommended upper guide, not a hard limit. These targets never override the absolute 20-page maximum or scientific completeness. Allocate space by analytical importance rather than repeating evidence: Section 1 introduces scope and sources; Section 2 explains integration and coverage; Section 3 explains the mechanism; Section 4 presents findings and the judgment; Section 5 covers the psychiatric/PGx analyses, implications, limitations, and direct answer. After drafting, make one same-session editorial pass: remove repeated counts, case narration, generic background, duplicated limitations, and long captions/path lists while retaining each material finding, biological explanation, citation, and claim-specific qualification. Do not cut essential evidence to meet a target. Do not add background to fill space or reduce body type, margins, or figure legibility. Keep internal production notes, approval/workflow instructions, and rubric language out of the scholarly report. State the approved question once in Section 1 and answer it directly in Section 5; the title should be concise and need not restate it.

### 4.1 Introduction & Data Sources

Explain the research question, approved scope, case roles, and which databases contributed usable data. Introduce the database and extraction purpose, but do not pre-state detailed results or conclusions.

Include the following mandatory Table 1 in Report Section 1.

**Table 1. Database sources, extracted information, and analytical contributions.**

| Database | Extracted information | Identifier | Records | Analytical contribution |
|---|---|---|---:|---|

Include every source that contributed actual analyzed information. Distinguish sources with usable results from empty successful queries and access/processing failures. Report a meaningful analysis unit or count only when its denominator and meaning are clear; do not invent counts when units differ or cannot be verified. Table 1 answers what information each source contributed; Figure 1 shows how verified records were connected. Do not repeat the full table in prose.

### 4.2 Data Integration & Analysis

Describe only methods actually performed and supported by the saved code/data: INCB record preservation and chemical-identity review; PubChem structure/identifier validation; ChEMBL activity/target retrieval; protein/gene mapping; Reactome pathway annotation; CTD/Open Targets disease or chemical associations; AOP Event/KER data; literature appraisal; and human versus animal evidence handling, where used.

Show at least one real, audited identifier-link example and explain what the connection enabled analytically. The saved PCP/Δ9-THC case summary records overlapping ChEMBL Target ID `CHEMBL218` and NCBI Gene ID `1268` (`CNR1`) through distinct routes. If using this example, cite `experiment/tables/step05_final/existing_case_common_node_summary.csv` and `experiment/tables/final_claim_validation.csv`; explain that endpoint/context differences and shared identifiers do not establish a mixture effect. Do not invent a new join.

Explain preprocessing, inclusion scope, identifier joins, and evidence classes here; place Figures 1 and 2 according to the fixed routing in Skill Section 8. Leave case outcomes for Report Section 4.

#### Mandatory Project Findings Across the Report

The report must include a concise result for each domain below. Use the project-authored final audit, claim-validation register, and report tables as the approved, already source-verified record. The report-authoring input copy intentionally omits raw database exports; do not recount source datasets or treat their absence as permission to query or recreate them. Present each number once in its most relevant report section.

| Analytical domain | Report section | Required reporting content |
|---|---|---|
| Data curation | Report Section 2 | Number and scope of master records, identity-validation outcomes, and treatment of unresolved/manual-review records. The review queue is not an exclusion list. |
| Database integration | Report Section 2 | Actual successful cross-database joins, at least one stable-identifier example, and what the join enabled analytically. |
| Species coverage | Report Section 2 | Human and animal target-organism coverage, analytical roles, and the distinction from assay organism. |
| Biological context | Report Section 3 | AOP Event/KER data actually available, evidence levels, and the bounded way they were used. |
| Integrated analysis | Report Section 4 | What cross-source comparison added beyond listing sources, including relevant agreement, differences, or disconnected evidence. |
| Evidence appraisal | Report Section 4 | Directly supported facts, contextual/curated evidence, disagreements, evidence gaps, and the reasoning behind the final judgment. |

Include supporting graph counts only when they answer a research question; do not treat node/edge volume as an effect or as the study's main result.

#### Mandatory quantitative project findings

Check the following quantitative results against the current project-authored final audit and claim-validation/report tables. These values were checked against source files before the Solar run; do not independently re-count raw exports. If the supplied approved records conflict, stop and disclose the conflict. Place each result once in its most relevant section; Figure 2 may carry the species counts, with the prose explaining their role and imbalance rather than repeating every value.

| Result | Previously audited comparison value | Preferred report location |
|---|---:|---|
| INCB master records | 373 | Report Section 1 or 2 |
| Chemical-identity mapping outcomes | 304 CID/CAS matches; 35 CID/InChIKey matches; 1 CID/CAS cross-reference discrepancy; 33 with no CID | Report Section 2 |
| Manual-review queue | 81 | Report Section 2; explicitly not exclusions |
| ChEMBL activity records | 4,488 | Report Section 2 |
| ChEMBL targets | 254 | Report Section 2 |
| Database linkage rows | 18,543 | Report Section 2 or 4, with linkage meaning |
| Integrated evidence rows | 38,863 | Report Section 2 or 4, with evidence-row meaning |
| AOP-specific KER audit rows | 29 | Report Section 3; not assumed to be unique KERs |
| Human target-organism activity records | 755 | Figure 2 / Report Section 2 |
| Mouse target-organism activity records | 229 | Figure 2 / Report Section 2 |
| Rat target-organism activity records | 2,931 | Figure 2 / Report Section 2 |
| Other/Unknown target-organism activity records | 573 | Figure 2 / Report Section 2 |

These identifier-outcome counts are verified in `experiment/final_research_audit.md` and `experiment/tables/final_claim_validation.csv`; report them once as mapping-validation row outcomes, not as unique compounds or independent samples. For each listed result, explain briefly how the approved audit defines it and what it contributes; counts alone are not findings. INCB master rows are not unique chemicals. The manual-review queue is not an exclusion count. Target organism may differ from assay organism. Record totals are not independent studies, participants, effect sizes, toxicity magnitude, interaction strength, or risk. The 29 KER-audit rows may include repeated KERs. Full-graph node/edge totals remain optional supporting metrics and must not replace biological interpretation. This table is a Skill-side checklist, not a report table: do not reproduce it as a second audited comparison table. Include each result once in concise prose or Figure 2 in the relevant section. Do not recreate the old audited comparison table; move any unique necessary result into concise prose without duplicating Figure 2.

### 4.3 Biological Mechanism

Place Figure 3 according to Skill Section 8: give a short orienting sentence, then the figure and caption before detailed explanation.

Use Figure 3 and the official AOP 12 source records to explain the biological sequence, including how the molecular initiating event relates through the listed key events to the adverse outcome. Explain, using official Event descriptions and verified source records, (a) the biological meaning of the molecular-level initiating change, (b) the ensuing cellular changes, (c) how supported cellular changes relate to tissue/neural-system changes, and (d) how these changes relate to learning and memory function. For each step, explain the biological meaning and direction of the KER and how its evidence level qualifies that relationship; do not merely list Event IDs, KER IDs, or evidence labels. Preserve official branches, convergence, reciprocal relations, and direction; do not force a complex network into a single linear chain.

For AOP 12, preserve this validated Event/KER mapping: 229: 201->195 (High); 213: 195->52 (Moderate); 347: 52->381 (Low); 353: 381->55 (Low); 365: 55->188 (Moderate); 208: 188->352 (Low); 1069: 352->341 (High); and 207: 352->188 (Moderate). KER 353 is specifically Reduced BDNF (Event 381) -> Increased cell injury/death (Event 55), not Event 52->55. Verify against `experiment/tables/final/figure3_aop12_ker_edges.csv`, `experiment/tables/final/figure3_aop12_event_nodes.csv`, and `experiment/tables/aop_step02_final_audit.csv`; stop if they conflict. The saved AOP 12 relation tables and audit are authoritative over conflicting historical report wording; identify such wording as superseded rather than reproducing it.

Explain molecular-, cellular-, tissue/neural-system-, and functional-level concepts only to the extent supported by official Event descriptions and validated project sources. Do not assign new biological levels or mechanisms to an Event from intuition. Explain what a KER relationship means biologically and how its official High/Moderate/Low evidence category qualifies that relationship. State that these evidence categories assess support for the relationship, not toxicity magnitude, risk, or the focal case's evidence strength.

Integrate project-derived evidence only where an audited link to the biological event is actually established. Distinguish official AOP relationships, project database evidence, direct observations reported by published studies, contextual support, and unresolved links. Explain which mechanistic facts come from official AOP/Event descriptions versus which outcomes were reported in the focal literature appraisal; the project did not experimentally measure either. If a direct link is absent, say so; do not fill the gap with a newly inferred relation. Explain how the general AOP helps organize interpretation of the approved case while identifying where case-specific evidence does not connect to the full pathway. AOP 12 is a general mechanistic framework, not a complete chemical-specific causal pathway for the focal case. Use AOP 13/48 only when their developmental/adult, receptor-action, species, exposure, and other conditions match the comparison being made. Do not duplicate detailed focal-study outcomes from Report Section 4.

Use the current Figure 3 as stored: do not change its content/design; preserve Event and KER IDs, directions, solid arrows, and evidence-level colors/text. Keep the image's aspect ratio and provide a concise caption. Do not substitute a caption for biological explanation.

### 4.4 Integrated Results

This is a central results section. Separate and label three kinds of statements:

1. **Our database-integration and analysis findings:** results produced by this project's extraction, cleaning, identifier resolution, species comparison, cross-database analysis, AOP-fit review, and evidence appraisal.
2. **Previously published study findings:** observations reported by the cited original studies or guideline; never attribute them to experiments performed by this project.
3. **Our evidence-based judgment:** the conclusion the project draws from the verified database results and published evidence, with the reasoning and uncertainty made explicit.

For every major judgment, answer: What did our analysis establish? Which verified rows/records support it? How does the published evidence agree, differ, or fail to address it? What conclusion is justified? What remains unresolved? State the case-selection rationale using validated evidence and the approved criteria, not toxicity ranking.

Present the findings most relevant to the research question: actual cross-database links; their biological or disease context; species-specific support; AOP context fit; and agreements, differences, or gaps between databases and literature. Explain how integration added interpretive information beyond a database list without repeating every count. Route Figure 4 as specified in Skill Section 8 and do not duplicate its content in another table.

For published cases, retain species, design, endpoint, exposure context, and review level. The focal study's record is abstract-level; do not invent its unchecked controls, statistical detail, or full methods. Explain the observed endpoint separately from a hypothesized mechanism. Keep the cocaine–ethanol PK comparator and methadone/CYP2B6 PGx case separate from the focal behavioral case. Formal synergy/additivity/antagonism remains unclassified unless the validation evidence meets the criteria in Skill Section 10.

## 5. Discussion & Conclusion

Discuss implications and the remaining limits without narrating the Results again. Use clear subsections so the bonus analyses are substantive and visible.

### 5.1 Psychiatric Disease Associations

Include all three elements:

- **Analytical methods:** identify the actual stored sources (e.g., CTD and Open Targets if used), query/selection criteria, disease/gene/target identifiers, and keyword-screen scope. Describe only methods present in the analysis code or audit.
- **Observed results:** report the current validated psychiatric-related rows/associations and relevant identifiers. The final audit records a CTD psychiatric keyword-screen count of 30 and 15 selected Open Targets associations, of which 4 match psychiatric terms. One supplied association example is CNR1 (`ENSG00000118432`) with schizophrenia (`MONDO_0005090`), score 0.353406; this is a target–disease association, not a chemical-caused disease finding. The 15 are not all psychiatric. Use these project-validated values and the supplied brief; do not re-open CTD/Open Targets raw exports or run a new screen.

Include at least one representative, source-verified association and explain its relevance to the project. The supplied project evidence brief records a CTD PCP (`D010622`)–schizophrenia (`MESH:D012559`) association labelled `marker/mechanism` that cites PMID 28648819; the CTD row has no gene field populated. It also records the separate Open Targets CNR1 (`ENSG00000118432`)–schizophrenia (`MONDO_0005090`) target–disease association (score 0.353406). Identify the Open Targets record as target–disease context, not a PCP–disease link. These records may describe database representation and cross-reference context; do not stitch them into a chemical-to-disease causal chain. PMID 28648819 remains an abstract-level mouse behavioral study, not a clinical schizophrenia diagnosis study. Do not access the omitted CTD export.
- **Interpretation and limits:** explain what the project can infer from the observed curated associations and what it cannot. Keyword-screen and database association records are not clinical diagnoses, treatment effects, independent study counts, or proof that a chemical caused a psychiatric disorder.

Do not replace the methods/results with only a limitations paragraph. Conversely, do not overstate the clinical meaning of these bounded association screens.

### 5.2 Pharmacogenomic Variability and Individual Responses

Include all three elements:

- **Analytical methods:** state the actual ClinPGx/CPIC/PubMed material reviewed, how variant/gene/drug-response evidence was identified, and why the stored methadone/CYP2B6 example is included.
- **Observed results:** report the verified stored findings and their source. The current summary records zero normalized candidate-specific ClinPGx annotations and one CPIC/PubMed methadone/CYP2B6 evidence synthesis; verify against the current summary, query audit, and guideline before stating. The stored evidence says CYP2B6 variants can alter methadone pharmacokinetics, particularly S-methadone, while clinical effects are inconsistent; the guideline does not support changing standard prescribing based on CYP2B6 genotype. A zero normalized ClinPGx row count describes that staged query/normalization result, not absence of PGx evidence. The CPIC source is separate evidence and must be represented accurately.
- **Interpretation and limits:** distinguish variant, metabolizer phenotype, pharmacokinetic variability, observed clinical response, adverse-event evidence, and prescribing recommendation. Do not infer patient-level probabilities, routine genotype-based prescribing changes, or treatment advice beyond the stored CPIC conclusion.

Again, report actual methods and results before explaining their limits. Do not claim an individual-response analysis was completed more broadly than the files support.

### 5.3 Methodological Improvements, Overall Limitations, and Conclusion

Select only material attempts and improvements actually recorded in `experiment/logs/attempt_log.md`: what issue was encountered, how it was addressed, and how the correction improved identity confidence, evidence interpretation, reproducibility, or figure readability. Do not list every work step or invent failed attempts.

Summarize limitations that apply across the study; keep case-specific qualifications next to the relevant Results claim. Explain the safety/prevention relevance without offering unvalidated clinical recommendations. In the conclusion, answer the research question directly using the project's own verified findings and evidence-based judgment. Do not introduce new findings or repeat the full Results.

## 6. References

Use numbered in-text citations and a matching numbered reference list. Verify each paper against `data/processed/step04_3/pubmed_records.csv` and `experiment/tables/literature_validation.csv`; copy verified authors, title, journal, date/year, PMID, DOI, and URL from those records, omitting fields that are absent rather than guessing. In particular, verify PMID 38863207 against its stored row (lead author Robinson KM); do not substitute an author from model memory. Keep PMID/DOI/title/author combinations internally consistent. Copy official database and AOP URLs exactly from supplied records or repository source notes; never shorten or reconstruct them. A URL such as `https://ctd.nc.` is truncated and invalid: use a complete verified CTD source URL or cite the verified CTD record/identifier with the included official source link. Every material factual claim needs a nearby citation that directly supports it; a bibliography entry alone is insufficient. Preserve abstract-level versus full-text appraisal status. Prefer peer-reviewed primary studies and official database, government, or institutional sources; exclude blogs and unverifiable sources.

## 7. Rubric coverage and evidence requirements

Address the actual rubric dimensions without asserting full satisfaction merely because files exist:

- **Database diversity (20):** name sources that contributed actual usable records and explain their specific contribution.
- **Cross-database links (20):** describe verified identifiers and what their integration added to the analysis.
- **Matplotlib visualization/readability (20):** use the four final figures generated by the stored Matplotlib workflow (`experiment/scripts/build_step05_visual_final.py`); keep each readable and correctly placed, and do not repeat all figure/table contents in prose. Do not regenerate or redesign the approved figures during report writing.
- **Skill and report reproducibility (20):** follow this Skill, identify actual Solar model, and report report-generation/reproduction checks honestly.
- **Psychiatric and individual response variation (up to 20):** include the methods, observed results, and interpretation limits in Report Section 5.
- **Conciseness:** remain within the 20-page cap and avoid repetitive prose; a shorter report is preferable only when required evidence remains clear.

Table 1 is mandatory under Sections 4.1 and 13. Additional source/evidence tables are optional and belong in the report only when they add information beyond Table 1 and Figures 1–4. Do not present record totals as independent experiments, patients, effect sizes, potency, risk, toxicity, or interaction strength.

## 8. Final figures and tables

Use the four Required PNGs in the manifest once each, in numerical order, at these fixed report locations: Table 1 in Report Section 1; Figure 1 in Report Section 2 after database integration is introduced; Figure 2 later in Report Section 2 after species coverage is introduced; Figure 3 near the start of Report Section 3 before detailed mechanism explanation; Figure 4 in Report Section 4 after the integrated evidence appraisal is introduced and before the judgment is closed. Do not put Figures 1–2 in Report Section 1. For every figure, use a brief lead-in, image, caption, then interpretation. Figure 4 should bridge the results judgment to Discussion. These section/sequence requirements override any generic instruction to place a figure wherever Solar prefers. Do not use historical/superseded images, change designs, crop, stretch, or alter image content. PDF companions are optional if the document workflow supports them without changing artwork.

1. `experiment/figures/final/figure1_database_integration.png` — verified database/identifier linkage framework; connectors are not all causal.
2. `experiment/figures/final/figure2_species_data_coverage.png` — ChEMBL activity coverage by target organism; target organism is not necessarily assay organism, and record counts are not biological effects.
3. `experiment/figures/final/figure3_aop12_biological_mechanism.png` — official AOP 12 structure and KER evidence labels; contextual, not a demonstrated chemical-specific pathway.
4. `experiment/figures/final/figure4_integrated_evidence_appraisal.png` — the project's appraisal of direct evidence, supporting evidence, biological context, and evidence gaps. It can be called a figure or evidence-appraisal table, but do not duplicate its contents in another table.

Use the four images exactly as stored at the repository-relative paths listed above. Solar writes captions and explanations but follows the fixed section mapping above; it must not create replacement visualizations or alter, redesign, recolor, crop, stretch, or substitute the approved Figures 1–4. Base explanations on the figure, stored source tables/code, official biological records, and validation files; image recognition is not the sole evidence source. Never claim to have visually inspected an image if the runtime could not display it.

In `report_content.md`, insert each figure using this exact parseable pattern, with a blank line between the image and caption:

```markdown
![Figure 1](experiment/figures/final/figure1_database_integration.png)

**Figure 1.** English caption describing the figure.
```

Use the matching approved file path and figure number for Figures 2-4. A prose mention of an image path does not insert a figure. Resolve paths from the repository root, not the current working directory or `report/`. The fixed, prevalidated `report/build_report.py` formatter must parse this pattern and embed each existing PNG once without changing its content, aspect ratio, or scientific meaning. Solar must not create or edit the formatter. If the formatter is absent or has not passed its validation, or any required image/path/insertion check fails, stop and report the blocker; never silently produce a successful report without all four figures. Do not generate replacement visualizations. Offline rerunning existing figure-generation code for a valid reproducibility check is separate from report rendering; use saved data and temporary outputs where feasible, and do not overwrite approved figures without authorization.

Write English captions of about 25–50 words and no more than 60 words when possible; source attribution or an essential interpretation boundary takes priority over the target. Every caption must provide traceable provenance: cite external data or AOP sources with the matching numbered citation and identify project source outputs for project-derived visuals. In particular, cite ChEMBL in Figure 2's caption and the official AOP source for Figure 3. Do not enumerate every value already legible in the figure. Preserve image aspect ratio and readable labels/legends; keep figure and caption together. Never shrink or alter artwork to meet the page target.

## 9. Citations, English style, and anti-redundancy

- Write the entire report in English and use clear academic prose accessible to a reader outside the narrow specialty.
- Define abbreviations at first use when present, including AO, AOP, MIE, KE, KER, NMDAR, BDNF, PK, PD, NOR, MWM, and PGx.
- Normally keep paragraphs to three sentences or fewer, while allowing enough space to explain a biological process or evidence-based judgment.
- State each major result once in its designated section. Do not repeat the same numbers, full table/figure content, study observation, or limitation in multiple sections. Use concise cross-references.
- Keep essential qualifications next to the claim they constrain. Avoid generic background, repeated disclaimers, inflated certainty, and unverified claims.
- Do not omit analysis, evidence, citations, or biological explanation merely to meet a page target.

### Project-derived evidence attribution

Apply the metadata and numbered-citation rules in Skill Section 6. Keep project findings distinct from published observations.

For project-derived findings, cite the actual repository-relative files present in the supplied authoring repository, plus the relevant analysis table/output and stable row/record identifier where available. Do not cite an absent source-file path as though a reader can open it. Where an upstream export is intentionally withheld, cite the included validated project-authored summary/claim-validation record and the external database's official source/record identifier or URL; label the statement as project-derived. Use a concise table source note, figure caption/source note, or nearby prose citation. State the source file clearly once where it supports a group of related results, then use concise cross-references; do not repeat long file paths after every sentence. Internal analysis tables and audit records are project evidence, not independent external studies.

## 10. Scientific Interpretation and Evidence Rules

This is the single authoritative section for scientific interpretation. Apply it to every section, table, figure caption, and conclusion; other sections should refer back here rather than restating rules. The final checklist may verify compliance but must not create additional interpretations.

### 10.1 Chemical identity, source hierarchy, and traceability

- A CAS number, PubChem CID, name match, or inclusion on an INCB list alone does not establish exact chemical identity, efficacy, or hazard. Follow the stored validation for structure and scope. Keep uncertain salts, stereoisomers, isotopes, mixtures, plant materials, and broad-scope entries unresolved; never force a one-to-one mapping.
- Follow this source hierarchy: official provider record or archived response with stable identifier; normalized project table retaining that identifier; claim/audit table; narrative summary. Every factual claim must be traceable to a project file and, when applicable, a record ID, PMID/DOI, source URL, and retrieval date.
- Prefer peer-reviewed primary research and official database, government, or institutional sources. Do not use blogs, unattributed information, or unverified sources. Mark unavailable information missing; do not infer it.
- A successful query with zero records differs from a failed or inaccessible request. Report each accurately.

### 10.2 Identifiers, assays, and database relationships

- **Identifier mapping** joins records; it is not biological causation, an effect, or an interaction.
- **Assay observation** applies only to the stated target, endpoint, relation sign, value, unit, assay type, organism, and conditions. Do not pool or directly compare incompatible IC50, Ki, EC50, or AC50 values, units, species, assay types, or conditions.
- Keep target organism separate from assay organism. Detailed assay-organism metadata is sparse in this project; state missingness when relevant.
- Protein/gene mapping identifies entities but does not establish a downstream effect. A ChEMBL target record is not automatically a direct measurement of every protein in a complex.
- Curated chemical–gene, target–disease, or chemical–disease associations are associations, not clinical diagnosis or causal disease findings. The same PMID encountered through multiple databases is one underlying study, not independent replication.
- **Pathway membership** means a gene/protein is annotated to a pathway; it does not establish chemical perturbation of the pathway.
- Separate direct study observations, database curation, pathway context, project-derived record connections, inference, and evidence gaps. Do not call a project cross-reference a new biological experiment.
- Required project counts and their approved source/placement are maintained once in the quantitative checklist in Skill Section 4.2. Verify them against the supplied project-authored audit/report tables; do not recount raw exports. If those records conflict, stop and disclose the discrepancy. Counts are not independent studies, subjects, effect sizes, potency, toxicity magnitude, risk, or adverse-outcome probability; target organism is not necessarily assay organism. The manual-review queue is not an exclusion count, and KER-audit rows are not necessarily unique KERs.

### 10.3 Species, developmental context, and study conditions

- Human evidence takes priority for human applicability and clinical interpretation. Separately assess directness for each research question: the focal mouse study is direct observational evidence for its own mouse behavioral endpoints, while the separate human PK comparator cannot replace that behavioral evidence. Mouse and rat findings remain animal evidence and must not be translated into human clinical outcomes. Do not merge evidence with different questions, species, endpoints, or designs into one direct causal claim.
- Preserve species, life stage, tissue, exposure timing and duration, receptor-action direction, assay conditions, and endpoint when the source provides them. Do not combine data across incompatible contexts.
- AOP 12 and AOP 13 concern chronic NMDAR-antagonist contexts during development in the stored scope notes; AOP 13 highlights a species- and brain-region-dependent synaptogenesis window. AOP 48 concerns sustained glutamate-receptor/NMDAR overactivation in adults and does not define one universal duration. Use AOP 13/48 only where the actual comparison fits; do not treat the pathways as equivalent.

### 10.4 Published observations and interaction classification

- Distinguish sequential exposure from simultaneous/concurrent administration; PK interaction from PD interaction and behavioral co-occurrence; authors' wording from what the study directly demonstrated; and potentiation from formal synergy/additivity.
- Use the supported categories as appropriate: synergistic, additive, antagonistic, other/observed interaction, type unclassified, mechanistic association only, or cannot determine. Formal synergy/additivity/antagonism requires suitable direct combination evidence and an appropriate explicit comparison/model. Shared targets, genes, pathway membership, CTD links, or network scores cannot establish it. Otherwise preserve the validated unclassified/indeterminate status and name the missing evidence.
- **PMID 28648819:** keep the paper-defined sequential PCP then Δ9-THC mouse study, exposure stages, behavior, and reported molecular observations within the abstract-level appraisal. Do not describe it as concurrent/chronic human co-exposure or formal synergy/additivity. Molecular expression observations do not prove mediation. Do not assert identity with the broad INCB THC entry.
- **PMID 14636972:** describe only the reviewed human cocaine–ethanol PK finding. It is not direct AO 341 evidence and must not be joined causally to the PCP/THC animal case.
- **PMID 38863207:** describe methadone/CYP2B6 as the stored PGx/PK guideline case. Separate pharmacokinetic variability from adverse-event outcomes; do not claim individual risk estimates or standard genotype-based prescribing changes beyond the guideline.
- **PMID 32163506:** if used, retain it as a separate adult-rat context with its own model/endpoints, not a direct replication or contradiction of PMID 28648819.
- A literature appraisal marked abstract-level cannot support unreviewed controls, detailed methods, statistics, or full-text conclusions.

### 10.5 AOP, psychiatric disease, and pharmacogenomics

- Use the official AOP source tables for Event/KER IDs, roles, direction, evidence level, AOP status, and applicability. Check the official citation and any stated use/reuse restrictions; follow restrictions that are actually stated and do not presume a restriction exists. Keep endorsement/status, relationship-specific evidence level, and case-specific applicability as separate properties. In AOP 12, Event 352 is an AO; retain official reciprocal KER 208 and 207 between Events 188 and 352. Do not carry an Event's role from one AOP into another.
- Official AOP relations are general mechanistic relationships unless case-specific evidence establishes the link. No complete chemical-specific causal chain is established by current audits. AOP endorsement is not case validation. Figure 3's biological-scale annotations are interpretive display labels, not official AOP-Wiki fields.
- Psychiatric term screens and target/disease links are not clinical diagnoses, therapeutic effects, or proof of chemical-caused disease. Describe the actual query/selection method and its scope. An empty normalized Open Targets or ClinPGx result does not prove that no biological or PGx evidence exists; cite the precise staged query outcome and distinguish no normalized result from access/parse failure. The stored CPIC evidence is a separate source.
- For PGx, distinguish variant, metabolizer phenotype, pharmacokinetic difference, observed response/adverse event, clinical recommendation, and population context. Do not infer individual probabilities or offer medication advice from these data.

### 10.6 Evidence uncertainty and course safety

- Do not fill missing links with plausible-sounding mechanisms. State what is supported, what is contextual, and what remains unresolved. Record counts are not automatically independent studies, sample sizes, effect sizes, potency, toxicity, risk, or adverse-outcome probabilities.
- The study uses public data and literature for safety understanding and adverse-effect prevention. Do not search for harmful combinations, toxicity-enhancing doses/conditions, hazard rankings, or intervention recipes. Do not provide instructions to acquire, synthesize, handle, administer, or self-experiment with controlled substances. Do not present a computational candidate as a treatment, antidote, emergency response, or medication recommendation.

## 11. Manifest and reuse-status handling

Respect the manifest's actual schema: `Required or optional` is the status column; `File role` describes purpose and may identify historical/supplementary materials; `Public redistribution status` records reuse restrictions. There is no separate `reuse-status` column. Preserve the source values and do not rewrite the manifest's taxonomy in the report.

`Related report section` is descriptive and may retain older labels such as Methods or Background/Mechanistic framework. Treat it as a routing hint, not a status/category field; map the row to the current six-section report using its `File role`, `Supported claim`, and source traceability.

- Use rows marked `Required` or a specific `Required ...` qualifier for their stated purpose, subject to the row's traceability and redistribution note.
- Use `Optional`/`Optional ...` files only when they substantiate a report claim or provide a needed validation. Historical/supplementary figures are not current body figures.
- A blank `Required or optional` value is not permission to include or ignore a file; inspect its role and claims and consult the authoritative current status.
- Respect `Public redistribution status` independently of analytical use. Public accessibility or educational/noncommercial use does not by itself authorize GitHub redistribution. Do not copy restricted source payloads into the report or repository; cite/link or disclose the lawful retrieval limitation as the manifest directs.
- Figure 1–4 current PNGs are Required body figures; their PDF companions are Optional. Use no superseded picture in the body.

## 12. AI model attribution and output format

For the professor's OMX-based reproduction, use Solar Pro 4 when it is available in the actual evaluator runtime; Solar Mini 4.5 is an alternative only when the evaluator selects or authorizes it. Do not infer that an OpenCode model identifier is valid in OMX/Codex: resolve and record the exact model/provider ID exposed by the active runtime. Upstage's current API alias is `solar-pro-4` (the former `solar-pro4` alias remains supported), but the evaluator's configured provider may expose a different identifier. The existing STEP 10 report was authored in OpenCode 1.19.5 with `upstage/solar-pro4`; its reasoning-effort label and configured/effective context length are **Not recorded** in the preserved run evidence. Do not retroactively assign settings to that run.

For a future evaluator run, use the professor-directed maximum context available in that runtime and request the highest reasoning effort the selected Solar model/provider and runtime actually support. Upstage documents Solar Pro 4 reasoning values through `max`; OMX/Codex surfaces have their own supported settings, and an OMX `max` setting is capability-dependent rather than guaranteed. Do not silently translate `max` to `xhigh` or claim a setting was applied without runtime evidence. Record the actual model/provider ID, requested and effective reasoning label if observable, context limit/configuration if observable, runtime and version, and any unsupported setting as **Not supported** or **Not recorded**. This project does not pin an OMX configuration or claim OMX execution has been tested.

Place this disclosure immediately below the report title:

`AI writing model: [Actual model name] ([Actual model ID])`

Also record generation date and relevant reproduction run details in the reproducibility note. Do not assume school AIMy credits cover Solar Mini 4.5. Do not attribute prose written by another model/person to Solar. Never store API keys, tokens, account data, or private machine paths in the repository, report, code, or logs.

Use this output structure in the authorized report-generation step, checking current repository contents first:

```text
report/
  report_content.md
  build_report.py  # prevalidated fixed formatter; Solar does not author/edit
  report.docx      # required output
  report.pdf       # optional output
```

Create `report/` if needed. Solar writes and preserves `report/report_content.md` as the English report source, including its title, model attribution, six report sections, tables, exact Figure 1-4 image syntax/captions, numbered in-text citations, and references. `report/build_report.py` is a fixed, prevalidated formatter supplied in the repository; it converts the Markdown source to the required `report/report.docx` and must not contain a prewritten report body or alter scientific claims. Solar may run this formatter but must not author, patch, or replace it. If it is missing, not validated, or fails a required check, stop and report the failure rather than writing substitute code or claiming success. From the repository root, invoke the validated formatter using the repository-local virtual-environment Python documented in README; it reads `report/report_content.md` and writes `report/report.docx`. A nonzero exit or failed structural check means the DOCX was not successfully generated. DOCX is required; PDF is optional and may be produced from the same source only if the documented workflow supports it. Verify that the DOCX opens, contains all four embedded figures, and preserves required formatting. If a page renderer is available, record the count and fail above 20 pages. If no renderer is available, retain the structurally validated DOCX, record `page_count: NOT VERIFIED`, and report CONDITIONAL PASS until page count is checked. Preserve prior deliverables before any overwrite. Record the actual model, prompt, outputs, validation results, page-count status, and errors in `experiment/logs/ai_validation_log.md`; never record credentials or private session details.

The fixed formatter supports the report Markdown syntax and checks structure, citation/reference number consistency, and figure insertion. These mechanical checks do not establish that a cited source supports its claim, that metadata are correct, or that a figure is in the correct report section; Solar must verify those against the supplied evidence and this Skill. The formatter must not invent citations or alter scientific content.

## 13. Document layout and figure use

Use the following document layout, subject to a quick check that the font is installed in the current generation environment. The professor's latest requirement sets body text to 11 pt:

- A4; 20 mm margins on every side.
- Times New Roman. If unavailable, use a consistent academic fallback and record the substitution.
- Main title 18 pt bold; main section headings 14 pt bold; subsection headings 12 pt bold; body text 11 pt.
- Body line spacing 1.15; paragraph spacing after 6 pt; captions 9 pt; table text 9–10 pt; references 10 pt.
- English throughout; consistent academic typography; page numbers in the footer.
- No decorative cover and no unnecessary contents page.
- Numbered in-text citations and matching numbered references.

Keep headings with their following text; do not leave a section heading alone at the bottom of a page. Apply the fixed figure and Table 1 routing in Skill Section 8. Keep captions with their figures/tables, avoid splitting table rows, and repeat a header if a table spans pages. Use content-appropriate column widths; never shrink body type, table type, margins, or artwork to force a fit. Use consistent reference numbering and a hanging indent. Check Times New Roman availability; if unavailable, record the consistent academic fallback.

The A4 text area between 20 mm left/right margins is at most 170 mm wide. Preserve all approved artwork and aspect ratios; keep labels, legends, and evidence semantics readable. Figure 3 and Figure 4 may use full text width or a figure-focused page when needed. Figure 2 has substantial whitespace within its approved PNG; retain it unchanged, and if that limits rendered chart readability, report the layout limitation rather than cropping or editing the asset.

Table 1's required columns and roles are defined in Skill Section 4.1. Figure 1 shows verified record links; Figure 4 summarizes the integrated evidence appraisal. Additional tables are optional only when they add information beyond Table 1 and Figures 1–4; do not duplicate Figure 4 as a table.

## 14. Reproducibility, revision, and final validation

Distinguish three reproducibility layers:

1. **Analysis reproduction:** use the existing local reproducibility record; Solar report writing does not rerun analysis or figures.
2. **AI report-generation reproduction:** use this Skill and the same approved data/model setup to regenerate prose. Exact wording need not match, but findings, counts, evidence classes, judgments, and uncertainty must remain consistent.
3. **Document-rendering reproduction:** convert the same Solar-written `report_content.md` to the required DOCX using the formatter; PDF is optional. Conversion alone does not prove AI-generation reproducibility.

The fixed formatter may create and structurally validate the DOCX without a Word/LibreOffice renderer. If no renderer is available, retain the DOCX and report `page_count: NOT VERIFIED` with a CONDITIONAL PASS; do not claim compliance with the 20-page limit until a renderer checks it. If a renderer is available, record its actual page count; more than 20 pages is FAIL. Do not modify or replace the formatter during Solar report writing.

During Phase A or B, verify current audit/status records and the presence of Figures 1–4 in the supplied input copy. Do not treat an older log's missing-file status as current when the current manifest and files show otherwise. Source-level reproducibility is distinct from report authoring; do not rerun analysis or figure scripts, query databases, or access omitted files.

For report generation, use these phases without creating unnecessary planning files:

- **A — Preflight:** verify approved scope, current manifest/required inputs, audits, final figures, and the Solar model available in the runtime.
- **B — Evidence:** verify required findings, joins, AOP, psychiatric/PGx results, literature review levels, and claim/source traceability. Stop or disclose missing/conflicting evidence.
- **C — Plan:** map evidence to the six report sections and fixed Figure routes; identify likely duplication.
- **D — Draft and edit:** Solar writes `report_content.md` directly, then completes one same-session evidence/citation and concision pass. Do not pass another model's finished report for attribution laundering or launch an automatic second session for a word-count warning.
- **E — Render:** use only the prevalidated formatter for DOCX; PDF is optional. Check tables, figures, citations, and styles. If no Word-compatible renderer is available, record `page_count: NOT VERIFIED`; otherwise record actual pages and fail above 20.
- **F — Audit:** verify claims, model attribution, page count, figures, and current validation consistency. A failed mandatory check is not complete; report optional PDF status separately.

Before accepting a future report:

- [ ] The approved research question is stated in Report Section 1 and answered directly in Report Section 5.
- [ ] Mandatory Table 1 is present; any additional evidence table adds information beyond it and Figures 1–4.
- [ ] Report the required quantitative findings from the approved project audit and report tables, with their meaning and limitations; keep full graph node/edge totals optional.
- [ ] Project-derived claims are traceable to repository-relative source files, relevant outputs, stable identifiers, and validation records where available.
- [ ] Read current status and manifest; required inputs exist and were used according to their actual values/roles.
- [ ] Check each reported quantity against the supplied project-authored validation records; stop on internal conflict and do not attempt a new source-data recount.
- [ ] Verify every major project finding, cited study statement, identifier link, and judgment against `final_claim_validation.csv` and underlying records.
- [ ] Clearly label our project analysis, original published-study findings, and our evidence-based judgment.
- [ ] Explain the biological meaning of Figure 3's events/relationships without inventing links or representing the full AOP as chemical-specific proof.
- [ ] Psychiatric and PGx subsections each state actual method, stored result, and interpretation boundary.
- [ ] Figure directives appear once each in numeric order and in Report Sections 2, 2, 3, and 4; Table 1 is in Report Section 1.
- [ ] The exact Markdown image syntax is present for each current Figure 1–4; the fixed formatter embeds all four once from repository-root-relative paths, unmodified, readable, and captioned correctly; source citations and project provenance are present in each caption. No replacement visualization was generated.
- [ ] Official AOP status, Event/KER identifiers, evidence levels, applicability, citation, and any stated use restrictions were checked.
- [ ] The six main report sections and 8–10 page preference are applied without forced page breaks or redundant repetition. Aim for 3,000–3,800 body words and about 4,150 total words or less as advisory guidance; word-count warnings alone never block DOCX generation. The required DOCX exists and is structurally validated. If a page-count renderer is unavailable, record the count as NOT VERIFIED and report CONDITIONAL PASS. PDF, if generated, is optional.
- [ ] Each cited claim is checked for source relevance, not only number matching; PMID/DOI and bibliography metadata are copied from verified records. In particular, verify the stored metadata row for PMID 38863207 and reject malformed/truncated URLs such as `https://ctd.nc.`. Review level and study context are accurate.
- [ ] Actual Solar model name/ID/generation date are recorded; no secret or private path is exposed.
- [ ] Existing local analysis-reproduction status is described accurately and kept distinct from Solar prose generation and DOCX/PDF conversion; no new analysis was run.
- [ ] Licensing, missing-source, failed-query, zero-result, and untested-platform limitations are disclosed.
- [ ] `experiment/logs/ai_validation_log.md` records the actual model/provider ID, exact prompt, outputs, validation checks, and failures without credentials or private session details.

Use project-relative paths, staged data, and README commands. Never rerun database collection during report generation. Report only platforms actually tested. When a report needs revision, revise this Skill or verified generation/formatting code and regenerate with the approved Solar model; do not manually edit final report prose to conceal a generation defect.
