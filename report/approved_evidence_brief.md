# Approved Report Evidence Brief

This project-authored brief summarizes results already extracted and validated in the repository. It is not a new analysis and does not reproduce database dumps or article abstracts. Use its claims with the cited project records and preserve their limitations. Do not query external databases or expand the study.

## Research scope

Approved question: Can integrating multiple biological databases explain the biological mechanisms of reported learning and memory impairment and adverse effects related to drug interactions involving INCB-controlled substances? AO 341 is primary; AO 352 is supplemental. AOP 12 is the central mechanistic reference; AOP 13 and AOP 48 are comparison contexts only when study conditions fit.

## Mandatory project results

- INCB/PubChem master: 373 list records, not unique chemical structures. All records were retained; 81 records are in the manual-review queue, which is not an exclusion count.
- ChEMBL: 4,488 activity records and 254 targets. Target-organism activity records: Human 755, Mouse 229, Rat 2,931, Other/Unknown 573. Target organism may differ from assay organism; counts describe database coverage, not risk or effects.
- Integrated evidence: 38,863 rows; database linkage: 18,543 rows. These are integrated records/links, not independent experiments.
- AOP-specific KER audit: 29 rows; do not equate these with 29 unique KERs.
- Full integrated graph: 80 nodes and 123 edges; optional context only, not the primary finding.

Use Table 1 in the report for database contributions. Explain the actual identifier linkage with the case evidence below rather than presenting record volume as the research contribution.

## Verified database-link example

For the approved PCP / paper-defined Δ9-THC case, saved ChEMBL records share target ID CHEMBL218 (Cannabinoid receptor 1): two PCP AC50 records reported >30,000 nM and 34 heterogeneous Δ9-THC activity records. A separate identifier route converges on NCBI Gene ID 1268 (CNR1): CTD's PCP association cites PMID 28648819 in a mouse-literature context, while the Δ9-THC mapping uses ChEMBL and UniProt human target identifiers. These are distinct database/context routes. They do not establish matched activity, equal direction, a mixture effect, a causal bridge to behavior, or an AOP.

Trace: `experiment/tables/step05_final/existing_case_common_node_summary.csv`, `shared_target_evidence_summary.csv`, and `shared_target_assay_detail.csv`.

## Published evidence cases (project appraisal; no abstract text supplied)

- Focal case, PMID 28648819, DOI 10.1016/j.pbb.2017.06.010: developmental mouse study; neonatal PCP followed by early-adult subacute, paper-defined Δ9-THC. The project’s abstract-level appraisal records potentiation of selected behavioral endpoints and cortical NR1/CB1 expression changes. The study is sequential, not simultaneous or chronic co-exposure. Formal synergy/additivity, molecular mediation, and human clinical outcomes are not established. The article’s Δ9-THC definition is not equated with the broad INCB THC entry.
- Separate context, PMID 32163506: adult-rat PCP study, reviewed as full text. It has distinct species, design, timing and endpoints; it is not a replication or direct contradiction of the focal mouse study.
- Separate PK comparator, PMID 14636972, DOI 10.1016/S0376-8716(03)00200-X: acute controlled human study reporting cocaethylene formation and altered metabolite measures after cocaine/ethanol exposure. It is not direct AO 341 or AOP 12 evidence and does not establish formal synergy/additivity.
- Separate PGx case, CPIC guideline PMID 38863207, DOI 10.1002/cpt.3338: CYP2B6 variation is relevant to methadone pharmacokinetics, especially S-methadone; clinical outcome evidence is inconsistent and the guideline does not support routine genotype-based change to standard prescribing. No patient-level adverse-event probability was estimated.

Trace: `experiment/tables/literature_validation.csv` and `experiment/tables/step05_simplified/table2_key_findings.csv`. These are project-authored appraisals, not independent experimental data. Keep the recorded abstract-level/full-text review levels.

## Psychiatric associations

Current CTD keyword screen: 30 records; this is a keyword screen, not a validated psychiatric-outcome classifier. A CTD chemical-disease row records PCP (`D010622`)–Schizophrenia (`MESH:D012559`) as `marker/mechanism` and cites PMID 28648819. The cited paper is the same focal mouse study, so the CTD row is not independent replication and does not establish chemical-caused schizophrenia.

Open Targets: 15 selected target-disease associations, of which 4 match psychiatric terms. One example is CNR1 (`ENSG00000118432`)–schizophrenia (`MONDO_0005090`), score 0.353406. This is a target-disease association, not a PCP-disease relation or causal effect. No full CTD export is included in this authoring brief.

Trace: `experiment/tables/final_claim_validation.csv`, Figure 4 appraisal files, and the validated local Open Targets selection. Cite CTD and Open Targets as database sources; explain that their associations are contextual.

## Pharmacogenomic variability

ClinPGx normalized candidate-specific annotation result: 0 rows in the staged query. This does not mean PGx evidence is absent. The separate stored CPIC guideline appraisal for methadone/CYP2B6 reports pharmacokinetic variability but inconsistent clinical outcomes and no routine genotype-based prescribing change. Do not infer individual adverse-event probabilities or prescribe changes.

## AOP 12 context

Use the supplied Figure 3 and its Event/KER source tables to explain the official general developmental-neurotoxicity pathway and relationship-specific High/Moderate/Low evidence levels. AOP 12 has 8 represented Event nodes and 8 KER relations in the final display; Event 352 is the AO in this AOP, with reciprocal KERs 207 and 208 between Events 188 and 352. AOP 12/13/48 were recorded as WPHA/WNT Endorsed in the saved AOP snapshot. Endorsement is not chemical-specific validation. No complete chemical-specific causal AOP is established for the focal case.

Trace: `experiment/tables/final/figure3_aop12_event_nodes.csv`, `figure3_aop12_ker_edges.csv`, and `experiment/tables/final/step05_visual_final_summary.json`. Cite the official AOP pages and retain attribution: https://aopwiki.org/aops/12, https://aopwiki.org/aops/13, https://aopwiki.org/aops/48.

## Evidence and source boundaries

Use the existing Figure 1–4 PNGs unchanged. Distinguish direct literature observations, measured assay records, identifier mappings, curated associations, official AOP relationships, and contextual pathway/disease links. Do not join separate cases into a single causal chain. The source-level claims and quantities above were validated locally before this report-authoring run; Solar should not reanalyze or recount omitted raw exports.
