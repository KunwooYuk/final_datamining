---
name: evidence-report
description: Produce a concise, rubric-aligned English evidence report from the supplied validated project record using Solar Pro 4.
---

# Evidence Report Skill

## 1. Purpose and evidence boundaries

Answer the approved question: **Can integrating biological databases explain mechanisms relevant to reported learning and memory impairment and adverse effects discussed in relation to drug interactions involving INCB-controlled substances?** Use only the supplied project record. Do not collect data, query databases, search literature, select new cases, run new analyses, or propose hazardous combinations, doses, or treatment changes.

Keep three evidence classes distinct: (1) project extraction, cleaning, joins, and analyses; (2) published observations or official database/AOP content; and (3) the project's bounded evidence judgment. Identifier matches, assay rows, target/gene links, pathway membership, curated disease associations, citation overlap, and network edges are different relation types. None alone establishes causation, pharmacological equivalence, mixture toxicity, synergy, clinical risk, or individual probabilities.

The primary project outcome is AO 341, impairment of learning and memory. In the official AOP record, Event 341 and Event 352 (neurodegeneration) are both classified as adverse outcomes (AOs); Event 352 is the supplemental AO upstream of AO 341 through KER 1069. Do not relabel Event 352 as a key event or call it an intermediate. AOP 12 is the central general mechanistic framework. AOP 13 or 48 is context only when study conditions fit. Official AOP relations are not chemical-specific proof. Keep the focal sequential neonatal-PCP/early-adult Δ9-THC mouse paper (PMID 28648819), acute human cocaine/ethanol PK comparator (PMID 14636972), adult-rat PCP/THC context (PMID 32163506), and methadone/CYP2B6 guideline (PMID 38863207) distinct.

For PMID 28648819, report selected behavioral potentiation and cortical NR1/CB1 expression findings at the project's abstract-level review depth. No formal additivity/synergy model, molecular mediation, complete chemical-specific AOP, or human outcome is established. Do not equate the paper's Δ9-THC material with a broad INCB list entry.

## 2. Approved inputs and locked findings

Use `experiment/tables/report_input_manifest.csv` to confirm approved report inputs. Main writing evidence includes `report/approved_evidence_brief.md`, `report/reference_registry.csv`, validated claim/literature/rubric summaries, listed final tables, current figures, and `experiment/tables/final_figure_manifest.csv` (the manifest records the public final image paths and their source provenance). When a task supplies the current review-report Markdown for editing, use it as an editorial starting point only and verify its claims against approved project evidence. Earlier reports and run logs are provenance only; do not use them as scientific evidence. Do not open excluded raw database exports or paper payloads. If an approved input is absent or conflicts with a validation record, identify its path and stop that claim rather than infer a substitute.

Check source tables before using these results, and preserve denominators and meanings:

- INCB list: 373 source rows, not unique structures; 81 manual-review entries are retained records, not exclusions. Identifier outcomes: 304 CID/CAS matches, 35 CID/InChIKey matches, 1 CID/CAS discrepancy, and 33 records without CID.
- ChEMBL: 4,488 activity rows and 254 target IDs. Target-organism annotations: human 755, mouse 229, rat 2,931, other/unknown 573. Detailed assay-organism metadata joined for 3 records; target organism is not necessarily assay organism.
- Integrated evidence: 38,863 source-linked rows; database linkages: 18,543 rows; integrated network: 80 nodes and 123 directed edges. The final research audit partitions evidence rows as CTD 33,802; ChEMBL 4,488; PubMed 483; AOP-Wiki 56; Reactome 16; Open Targets 15; and a separate PubMed/CPIC guideline category of 3. Describe 486 only as 483 PubMed citation records plus 3 CPIC guideline records across the two source categories; never imply CPIC review produced 486 records.
- AOP-specific audit: 29 checks, not 29 unique KERs. AOP 12 has 8 Event nodes and 8 directed KERs. Preserve verified roles, directions, and levels from `experiment/tables/final/figure3_aop12_event_nodes.csv`, `figure3_aop12_ker_edges.csv`, and `experiment/tables/aop_step02_final_audit.csv`: KER 229, 201->195 High; 213, 195->52 Moderate; 347, 52->381 Low; 353, 381->55 Low; 365, 55->188 Moderate; 208, 188->352 Low; 1069, 352->341 High; and 207, 352->188 Moderate. Events 352 and 341 are both official AOs; 352 is upstream of the primary project AO 341. Keep reciprocal KERs 207/208 distinct.
- Verified cross-database example: ChEMBL target CHEMBL218 (CNR1) → UniProt accession P21554 → NCBI Gene ID 1268. This is identifier correspondence, not a causal path. PCP has two human-target AC50 records reported above 30,000 nM; the paper-defined Δ9-THC/dronabinol ChEMBL set has 34 heterogeneous activity records. They are not matched potency/effect comparisons.
- Psychiatric analysis: CTD keyword screen 30 records; PCP D010622–schizophrenia MESH:D012559 is a marker/mechanism record citing the focal PMID. Open Targets: 15 selected target–disease associations, 4 matching psychiatric terms; CNR1 ENSG00000118432–schizophrenia MONDO_0005090 score 0.353406. These are associations/context, not chemical-caused disease or diagnoses.
- PGx: 0 normalized candidate-specific ClinPGx annotation rows is a query/normalization result, not absence of PGx evidence. Separately, CPIC's CYP2B6/methadone synthesis reports concentration variability, especially S-methadone, inconsistent clinical effects, and insufficient support for a routine genotype-based change to standard prescribing. No patient-level adverse-event probability was estimated.

## 3. Report architecture and information economy

Write in English. Use a title, `AI writing model: Solar Pro 4 (upstage/solar-pro4)`, one unnumbered Abstract, then exactly these six main sections:

1. Introduction & Data Sources
2. Data Integration & Analysis
3. Biological Mechanism
4. Integrated Results
5. Discussion & Conclusion
6. References

The Abstract is one English paragraph of 150-200 words directly below the title/model line. It must let a reader identify (a) the information extracted from the databases, (b) how records were connected through verified identifiers, and (c) what the selected published interaction case reported and what database integration/AOP context can explain. Include the objective, representative project scale, the CHEMBL218-CNR1/P21554/Gene 1268 identifier correspondence, the focal observation separately from general AOP context, and brief psychiatric/PGx findings. State that formal synergy/additivity and chemical-specific causation were not established. Choose only a few informative numbers; do not list every source, score, abbreviation, or limitation.

Give each finding one primary home: Table 1 for database contributions; Section 2 for identity resolution, joins, quality and analysis; Section 3 for mechanistic meaning; Section 4 for published observations and integrated appraisal; Section 5 for psychiatric/PGx findings and the final answer. Refer to visual evidence instead of transcribing its contents. Put the necessary qualification beside each claim, then explain shared limits once. Lead with the result and a concise interpretation. Remove process history, scoring language, redundant counts, unnecessary protocol details, and long path inventories from scholarly prose.

Use focused paragraphs, usually 2–4 sentences. Selectively bold key findings. Distinguish analyzed data, successful zero-result queries, and access/processing failures. Explain each source's actual analytical contribution, not only its general function.

## 4. Tables and visual evidence

### Table 1 — database use

Place Table 1 in Section 1, titled exactly `Table 1. Database sources, extracted information, and analytical contributions.` Use exactly: `Database | Extracted information | Identifier | Records | Analytical contribution`. Count databases consistently between Abstract and table. In the literature row, report 483 PubMed citation records and 3 separate CPIC guideline records; 486 is their combined source-category count, not a result produced by CPIC. Distinguish sources with analyzed records, successful zero-result queries, and sources not processed. Keep the inventory in Table 1; do not repeat all counts in prose or place long local file paths in cells. Preserve source paths in References or project evidence records.

### Table 2 - integrated evidence appraisal

Place Table 2 in Section 4, titled exactly `Table 2. Integrated evidence appraisal.` Use columns `Evidence type | Source | Key finding | Interpretation boundary`. Cover direct evidence, supporting evidence, biological context, and evidence gap. Do not repeat table rows at length.

### Table 3 - psychiatric and PGx findings

Place Table 3 in Section 5, titled exactly `Table 3. Psychiatric and pharmacogenomic analysis findings.` Use columns `Analysis | Method and source | Verified result | Interpretation and limitation`. Cover CTD, Open Targets, ClinPGx normalization, and CPIC methadone/CYP2B6 separately. Do not treat unlike scores/counts as one risk metric. Do not repeat table rows at length. Avoid long local paths in cells; use concise source labels and preserve paths in References or project evidence records. Use the shared table-pagination rule below; do not strand any row.

For every table, keep its caption/title, header, and complete table together when the estimated table height fits one page. If it cannot fit, permit the table to flow across pages at row boundaries and repeat the header. Never force-fit a table by shrinking fonts, margins, or body text; do not apply a special pagination exception to one table number.

### Figure order and location

Use each current image once and in numeric order with exact syntax `![Figure N](repository-relative/path.png)`, followed by its own `**Figure N.**` caption. Use a brief lead-in, image, concise caption, and interpretation. Keep image/caption together; preserve aspect ratio and readable labels. Do not edit original PNGs.

| Figure | Section and purpose | Exact image path |
|---|---|---|
| 1 | Section 2; database integration with validated scale summary | `experiment/figures/final/figure1_database_integration_summary.png` |
| 2 | Section 2; panel A identifier validation, panel B target-organism coverage | `experiment/figures/final/figure2_data_quality_species_coverage.png` |
| 3 | Section 2; verified CHEMBL218-P21554-Gene 1268 correspondence | `experiment/figures/final/figure3_verified_identifier_mapping.png` |
| 4 | Section 3, before detailed mechanism; official AOP 12 | `experiment/figures/final/figure3_aop12_biological_mechanism.png` |

Figure 2's 81-record review queue is separate from, not added to or subtracted from, 373 source rows. Organism categories refer to targets, not confirmed assay species. Figure 3 depicts database cross-references, not a mechanism or causal path. Figure 4 shows Events 352 and 341 as official AOs; Event 352 is upstream of the primary project AO 341 through KER 1069 (High). Preserve all Event roles, KER directions and evidence levels. Captions state the point and relevant source citation. Use `experiment/tables/final_figure_manifest.csv` for provenance and attribution instead of long paths in captions. Cite ChEMBL for coverage and official AOP-Wiki for AOP content.

## 5. Section-specific content

**1. Introduction & Data Sources.** State the question, scope, outcome, and case roles briefly. Use Table 1 to explain database contributions. Avoid repeating the Abstract.

**2. Data Integration & Analysis.** Describe CID/CAS/InChIKey resolution and actual join keys. Use Figures 1–3 for integration, validation/organism coverage, and the target–protein–gene example. Explain what joins enabled without implying causation or equivalent pharmacology. Explain ChEMBL analysis and target-versus-assay organism metadata.

**3. Biological Mechanism.** Put Figure 4 before detailed explanation. Explain the biological meaning from NMDAR antagonism/inhibition through calcium signalling and BDNF-related response toward cellular injury, neuroinflammation/neurodegeneration, and learning/memory function, using only supplied official descriptions. Use Event/KER IDs only where they clarify the verified relationship or evidence level; the figure and source tables carry the complete structure. State KER 353 direction (381 to 55) and Low evidence when relevant, and distinguish general AOP 12 from the focal paper measurements. Do not claim the focal case traversed the full pathway.

**4. Integrated Results.** Distinguish project-derived findings, published observations, and integrated evidence judgment. Do not repeat Section 2 join methods or the CHEMBL218 mapping; refer to that result only as needed to interpret the published case. Keep the focal sequential mouse study, human cocaine/ethanol PK comparator, and adult-rat context separate. Use Table 2 to summarize support and gaps without restating its rows. Do not claim formal synergy/additivity or a chemical-specific AOP.

**5. Discussion & Conclusion.** Include `5.1 Psychiatric Disease Associations`, `5.2 Pharmacogenomic Variability and Individual Responses`, and `5.3 Methodological Improvements, Overall Limitations, and Conclusion`. Use Table 3 for the methods, observed results, and limitations of CTD, Open Targets, ClinPGx, and CPIC; do not repeat its entries in prose. Explain the meaning and limits briefly and end with a direct answer without reciting prior results.

**6. References.** `report/reference_registry.csv` is the sole verified bibliographic source. Copy verified fields exactly when present; omit blank fields and never fill gaps from memory. Number citations and references consistently. Every material external claim and externally sourced figure caption needs a relevant citation. Distinguish project tables/files from external sources; cite project-derived claims by existing relative path or table name. Check claim-source relevance as well as numbering. Do not truncate URLs or invent metadata.

## 6. Format and report creation

Required DOCX: A4; margins 20 mm; title Arial 18 pt bold; main headings Arial 14 pt bold dark navy; subsection headings Arial 12 pt bold dark navy; body Times New Roman 11 pt, left aligned; tables Arial 10 pt; captions Arial 9 pt; references Times New Roman 10 pt; body line spacing 1.15 and 6 pt after paragraphs; footer page number on every page. No cover/contents page or author name. Maximum 20 rendered pages; 8–10 pages is a preference, not a minimum. Do not shrink text, margins, or figures to force length. Abstract, tables, and captions count in editorial review.

Do not include a process-history or reproducibility section in the scholarly report. Solar revises the supplied draft and writes the complete Markdown to `report/report_content.md` in the isolated authoring workspace, preserving its response; the local operator runs `report/build_report.py` to create the DOCX. Solar must not run or modify the Formatter.

Before conversion, check Abstract, sections, three tables, four ordered figure directives and paths, citations/references, required findings, and source relationships. Use the project Python environment and a fresh output path. Inspect actual rendered pages where available. On failure, fix only an evidence-backed issue in Solar's authoring session; never weaken validation. Record model/runtime settings, inputs, prompt, hashes, errors, and checks in AI validation logs, not in scholarly prose. A formatter pass does not prove scientific accuracy or readability.

## 7. Final scientific and editorial check

Confirm: (1) Abstract answers purpose/method/result/conclusion; (2) tables faithfully reflect source summaries; (3) current Figures 1–4 occur once, in order, and in assigned sections; (4) all counts, denominators, and join examples retain their meaning; (5) AOP 12, Event 352/AO 341, KER 353, direction and evidence levels are correct; (6) project findings, published observations, and judgment are distinct; (7) psychiatric and PGx methods/results/limits remain; (8) registry-backed references support their claims; (9) redundancy is reduced without deleting essential findings/limits; and (10) English, actual model attribution, required style, image insertion, rendered readability, and ≤20 pages are checked.

Never claim formal synergy, chemical-specific AOP causation, diagnosis, clinical risk magnitude, or individual adverse-event probability. Mark unavailable evidence or untested rendering as unverified.
