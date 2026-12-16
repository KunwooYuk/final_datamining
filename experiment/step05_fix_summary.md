# STEP 05-FIX — Final refinement summary

Audit date: 2026-12-13. This step reuses staged project data; it does not add databases or perform bulk API collection. STEP 06, report generation, Solar calls, and GitHub publication remain unstarted.

## Verified current data counts

| Dataset | Rows / IDs | Interpretation |
|---|---:|---|
| INCB chemical master | 373 rows | List records, not unique chemical structures. |
| Manual review queue | 81 rows | Review queue, not excluded records. |
| ChEMBL activities | 4488 rows | Database activity records; not independent experiments or hazard scores. |
| ChEMBL targets | 254 activity-linked IDs; 254 metadata rows | Target organism is not assay organism. |
| Integrated evidence | 38863 rows | Source records can be duplicated/curated across records. |
| Linkage table | 18543 rows | Links are not causal evidence. |
| Full integrated network | 80 nodes / 123 edges | Mixed identifier, assay, pathway, and curated association relations. |
| AOP audit | 29 rows | Official AOP events/KERs; not a chemical-specific validated AOP. |

## Evidence interpretation retained

The focal PCP → paper-defined Δ9-THC evidence is a sequential mouse study (PMID 28648819) reviewed at abstract level in this project. It reports potentiation for selected behavioral endpoints; formal synergy/additivity is unclassified. The broad INCB THC entry is not asserted to be chemically identical to the paper compound. A separate open-access adult-rat PCP model (PMID 32163506) was added as context: findings vary by model, dose, and endpoint; it is not a direct replication or contradiction.

Cocaine–ethanol (PMID 14636972) remains a separate acute human PK comparator, not an AO341 experiment. Methadone/CYP2B6 (PMID 38863207) remains PGx context; genotype-associated PK differences do not justify patient-specific adverse-event probabilities or routine genotype-based prescribing changes.

CTD/Open Targets links are curated associations; Reactome links are pathway membership; ChEMBL records describe assay/target activity. None alone establish chemical-caused disease. Official AOP 12/13/48 structures are context aids only when developmental stage, exposure, species, and receptor-action direction match. No complete chemical-specific AOP is established.

## Figures for report consideration

1. `experiment/figures/step05_final/simplified_integrated_database_network.png` — compact, sourced database-linkage example; association types are separated and the figure disclaims causal interpretation.
2. `experiment/figures/step05_final/biological_process_interaction_evidence_map.png` — separate panels for sequential PCP/THC mouse evidence and distinct-context adult rat evidence, cocaine/ethanol PK, methadone/CYP2B6; observed evidence and gaps are visually distinguished.
3. `experiment/figures/step05/step05_case_evidence_matrix.png` — compact case comparison, if it remains nonredundant with the evidence map.
4. `experiment/figures/step05/step05_aop_context_fit.png` — AOP applicability limits.
5. `experiment/figures/step05/step05_chembl_species_coverage.png` — optional methods/coverage figure, clearly labelled target organism.

Coverage-only plots (CTD keyword counts, broad endpoint totals, target type) should not be in the main text unless they answer a stated question; move only necessary reproducibility details to supplement.



## Source terms checked (reviewed 2026-12-13)

- ChEMBL database: CC BY-SA 3.0, requiring attribution and share-alike for adaptations; [official ChEMBL licensing FAQ](https://chembl.gitbook.io/chembl-interface-documentation/frequently-asked-questions/general-questions).
- Reactome annotation data: CC0; its code, software, and pathway illustrations have separate CC BY 4.0 terms; [Reactome license](https://reactome.org/download/97/).
- UniProt data: CC BY 4.0; [UniProt license](https://www.uniprot.org/help/license).
- PubChem: source-level contributors set their own reuse conditions; inspect each contributing source rather than assuming one blanket PubChem license; [PubChem source licensing guidance](https://pubchem.ncbi.nlm.nih.gov/docs/data-sources).
- CTD: the 2025 CTD update states data are freely available to non-commercial users and commercial download requires a license; this does not by itself settle redistribution of the downloaded files in a public repository. Keep public redistribution conditional pending source-specific terms or written permission; [CTD 2025 update](https://pmc.ncbi.nlm.nih.gov/articles/PMC11701581/).
- PubMed abstracts: NLM does not claim copyright, but publishers/authors may; do not redistribute abstract text unless rights are confirmed; [NCBI policies](https://www.ncbi.nlm.nih.gov/home/about/policies/).
- AOP-Wiki: CC BY-SA is the default, but individual AOP pages can carry page-specific terms; check the exact pages before redistributing derived content; [AOP-Wiki content licensing](https://aopwiki.org/handbooks/4/download#page=9).

## Limitations and unresolved items

- PMID 28648819 and PMID 14636972 remain abstract-level appraisals; this project did not obtain their publisher full texts. No access controls were bypassed. PMID 38863207 was reviewed as an official full-text CPIC guideline.
- PMID 32163506 is an open-access full-text contextual comparison, not a directly matched replication.
- Public redistribution terms for some upstream records, especially CTD extracts and PubMed abstracts, are not conclusively established by the current local documentation. Keep them out of public redistribution until license/terms are confirmed; provide lawful retrieval instructions or omit restricted payloads.
- Linux/WSL execution and a clean virtual environment remain to be tested.
- No numeric rubric score is inferred. STEP 06 may use this audit package only after these remaining blockers are reviewed.


## Instructor rubric and example review

The course guide and final project review PDF were checked on 2026-12-14. The official teaching guide is present in `data/raw/incb/INCB_수업안내.md`; the original rubric is at the repository root. The PDF and `final_project_example.zip` remain in the local Downloads folder and are listed as local-only references in `report_input_manifest.csv`; the example ZIP contains `skill/evidence-report/SKILL.md`, which was read as a workflow/style example.

The instructor materials emphasize database/source tables, an identifier-based linkage map, an evidence table where one row is one claim, direct observation versus analyst-proposed links, counterexamples/missing data, a concise English report no longer than 20 pages, and report recreation from the repository. The example skill also describes shared-node counts as a network-based interaction heuristic. For this project that heuristic must be presented only as a bounded candidate/context measure when supported; it cannot override the approved rule that shared targets/pathways alone do not establish additivity, synergy, causality, or increased toxicity. No new harmful combinations are explored.


## Existing-case common-node result

The approved PCP/Δ9-THC case has two identifier-level convergence points in the saved evidence graph. Both compounds have ChEMBL activity records mapped to target CHEMBL218 (cannabinoid receptor 1): PCP has two human target-organism functional AC50 records reported as greater than 30,000 nM; Δ9-THC has 34 activity records spanning Ki, EC50, Emax, IC50, and other endpoints. The assay organism for these exact records was not joined in the detailed assay table, and the endpoint systems are not comparable. The shared target is an evidence-overlap node, not a mixture-effect result.

A second route converges on NCBI Gene 1268 (CNR1): one CTD PCP-gene record cites PMID 28648819 in a mouse context, while the THC route reaches the same gene through ChEMBL target CHEMBL218, UniProt accession P21554, and the protein-to-gene cross-reference. The CTD citation is not an independent replication of the focal paper. The mouse literature association and human target mapping do not establish matched effect direction, causality, or a complete AOP.

Exact rows and limits are saved in `experiment/tables/step05_final/shared_target_assay_detail.csv`, `shared_target_evidence_summary.csv`, and `existing_case_common_node_summary.csv`. This bounded common-node comparison addresses the instructor's network-overlap rubric without ranking new combinations or claiming synergy/additivity.
