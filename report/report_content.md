# Database Integration for Mechanisms of Learning and Memory Impairment and Adverse Effects of INCB-Controlled Substance Interactions

AI writing model: Solar Pro 4 (upstage/solar-pro4)

## Abstract

This project assessed whether integrating biological databases can explain mechanisms relevant to AO 341, *Impairment, learning and memory*, and adverse effects of INCB-controlled substance interactions. Identifier resolution extracted INCB lists (373 source rows), PubChem identifiers, and ChEMBL activity records (4,488 activities, 254 targets); cross-referencing across UniProt, Reactome, CTD, AOP-Wiki, PubMed (483 citations), CPIC guideline evidence (3 records), and Open Targets (15 associations) yielded 38,863 integrated rows and 18,543 linkages. A verified path links ChEMBL target CHEMBL218 (CNR1) to UniProt P21554 to NCBI Gene ID 1268—identifier correspondence, not causation. The focal study [2] (PMID 28648819) reported behavioral potentiation and cortical NR1/CB1 expression changes in a sequential neonatal PCP and early-adult Δ9-THC mouse model; these are reported observations, not project experiments. AOP 12 provided general developmental neurotoxicity context [1], not chemical-specific causal proof. Psychiatric evidence: 30 CTD keyword-screen records [12], four Open Targets psychiatric associations among 15 selected, CNR1–schizophrenia score 0.353406 [14]—associations, not chemical-caused disease. ClinPGx returned 0 normalized rows [15], a project query outcome, not evidence absence; the CPIC methadone/CYP2B6 guideline [4] reports concentration variability and inconsistent effects without support for routine genotype-based prescribing change. Formal synergy/additivity and chemical-specific causation were not established.

## 1. Introduction & Data Sources

The project examines whether database integration can explain mechanisms of AO 341, *Impairment, learning and memory* [1], with AO 352, *Neurodegeneration* [1], as the supplemental AO upstream of AO 341. **AOP 12 is the central mechanistic reference; AOP 13 and AOP 48 are contexts only when study conditions fit [1].** The focal case is the sequential neonatal PCP and early-adult subacute Δ9-THC mouse study, PMID 28648819 [2]. The cocaine–ethanol PK study, PMID 14636972 [3], is a comparator; the CPIC methadone/CYP2B6 guideline, PMID 38863207 [4], anchors the pharmacogenomic analysis; the adult-rat PCP/THC study, PMID 32163506 [5], is a distinct context. The focal mouse study provides direct observational evidence for its behavioral endpoints but is not human clinical evidence, not a formal synergy/additivity experiment, and not a chemical-specific AOP demonstration. The broad INCB THC row is not asserted to be chemically identical to the paper-defined Δ9-THC. Record counts are curation units, not unique structures, independent studies, effect sizes, or risk measures. Table 1 summarizes database contributions.

**Table 1. Database sources, extracted information, and analytical contributions.**

| Database | Extracted information | Identifier | Records | Analytical contribution |
|---|---|---|---|---:|
| INCB Yellow/Green Lists [6, 7] | Controlled-substance list scope and chemical entries | List row / common name | 373 | Scope definition; master list for identifier resolution |
| PubChem [8] | CID, CAS, SMILES, InChIKey where available | CID / CAS / InChIKey | 373 | Chemical identity crosswalk to ChEMBL and other sources |
| ChEMBL [9] | Assay activity records, target metadata, endpoint annotations | ChEMBL molecule ID / target ID / assay ID | 4,488 activities; 254 targets | Activity and target coverage; shared-target overlap analysis |
| UniProt [10] | Protein accession to gene cross-reference | UniProt accession / NCBI Gene ID | 5 mapped proteins | Protein identity bridge between ChEMBL targets and gene identifiers |
| Reactome [11] | Pathway membership by stable pathway ID | Reactome pathway ID | 16 pathway annotations | Pathway context; membership is not chemical perturbation |
| CTD [12] | Curated chemical-gene and chemical-disease associations with cited PMIDs | CTD chemical / gene / disease IDs | 33,802 | Curated association records; cited-literature context |
| AOP-Wiki [1] | Official AOP/Event/KER structures and evidence levels | AOP ID / Event ID / KER ID | 56 AOP-related records | Mechanistic framework; contextual, not chemical-specific |
| PubMed / CPIC [13, 4] | Citation metadata (PubMed) and appraised CPIC guideline evidence (PMID 38863207) | PMID / DOI | 483 PubMed citation records; 3 CPIC guideline records | Published case and guideline appraisal; 486 is the combined source-category count |
| Open Targets [14] | Selected target-disease association scores | Ensembl gene ID / disease ontology ID | 15 | Gene-disease association context; not chemical-caused disease |
| ClinPGx [15] | Normalized candidate-specific pharmacogenomic annotations (query resource: ClinPGx; result: 0 normalized rows) | Staged query result | 0 normalized rows | Query/normalization outcome; CPIC guideline evidence (PMID 38863207 [4]) reported separately; the zero-row result is a project query outcome, not a ClinPGx product or evidence |

## 2. Data Integration & Analysis

### 2.1 Identifier Resolution

Data integration proceeded through identifier resolution and record linkage using only the sources in Table 1. The INCB master list was retained in full; all rows are list entries, not unique chemical structures. Mapping against the PubChem crosswalk produced matches, a discrepancy, and records without CID [16]. An 81-record manual-review queue was generated; it is not an exclusion list.

![Figure 1](experiment/figures/final/figure1_database_integration_summary.png)

**Figure 1.** Database integration framework showing staged record linkage without implying causation. Source: project integrated evidence records [17, 18].

### 2.2 Cross-Database Integration

![Figure 2](experiment/figures/final/figure2_data_quality_species_coverage.png)

**Figure 2.** Identifier validation (panel A) and target-organism coverage (panel B). Target-organism annotations, not assay-organism confirmations. Source: project species-coverage table [21]; ChEMBL [9] under CC BY-SA.

PubChem identifiers [8] were cross-referenced to ChEMBL molecule identifiers to retrieve activity and target records [9]. UniProt supplied protein accession-to-gene cross-references [10], Reactome provided pathway membership annotations [11], CTD supplied curated chemical-gene and chemical-disease records [12], AOP-Wiki supplied AOP-related records [1], and PubMed supplied citation metadata; the CPIC guideline PMID 38863207 [4] was reviewed in full. Sources joined through shared identifier keys: INCB → PubChem → ChEMBL molecules → ChEMBL targets → UniProt → NCBI Gene IDs and Reactome pathways; CTD provided curated chemical-gene and chemical-disease links. The integrated evidence table and linkage table hold integrated records and links, not independent studies. The integrated graph's edges mix assay records, identifier cross-references, pathway memberships, and curated associations without encoding a continuous causal path. Only 3 activity rows join the detailed assay-organism table, so assay-organism metadata is sparse and the target organism may differ from the assay organism.

### 2.3 Data Analysis

![Figure 3](experiment/figures/final/figure3_verified_identifier_mapping.png)

**Figure 3.** Verified cross-database identifier correspondence: CHEMBL218 (CNR1) → UniProt P21554 → NCBI Gene ID 1268. Identifier correspondence, not a causal path. Sources: project shared-target evidence tables [19, 20].

A verified database-link example for the approved PCP/Δ9-THC case illustrates the integration without overstatement. Saved ChEMBL records share target ID **CHEMBL218 (CNR1)**: PCP has two human-target-organism AC50 records reported above 30,000 nM; Δ9-THC (represented in ChEMBL by the registered molecule dronabinol) has 34 heterogeneous activity records across endpoint types [19, 20]. A separate identifier route converges on NCBI Gene ID **1268 (CNR1)**: CTD's PCP association cites PMID 28648819 in a mouse-literature context, while the Δ9-THC mapping uses ChEMBL target/component records and UniProt P21554 [19]. These are distinct database and context routes. They do not establish matched activity, equal direction, a mixture effect, a causal bridge to behavior, or an AOP.

## 3. Biological Mechanism

![Figure 4](experiment/figures/final/figure3_aop12_biological_mechanism.png)

**Figure 4.** AOP 12: eight Event nodes and eight KERs. Events 352 (Neurodegeneration) and 341 (Impairment of learning and memory) are both official AOs; Event 352 is upstream of project AO 341 via KER 1069 (High). Source: AOP-Wiki [1, 23]; BY-SA.

AOP 12 describes a general developmental neurotoxicity pathway initiated by NMDA receptor antagonism [1]. NMDAR antagonism (Event 201) leads to NMDAR inhibition (Event 195), which decreases calcium influx (Event 52), reducing BDNF levels (Event 381). Reduced BDNF is linked to increased cell injury or death (Event 55, **KER 353, Low evidence**), which is linked to neuroinflammation (Event 188), which is linked to neurodegeneration (Event 352). Neurodegeneration is linked, through a High-evidence KER (KER 1069), to impairment of learning and memory (Event 341), the functional-level adverse outcome corresponding to AO 341 in this project [1]. A reciprocal Moderate-evidence KER (KER 207) connects Events 352 and 188. Evidence categories characterize support for each relationship, not toxicity magnitude, case-specific strength, or risk. The eight KER directions and evidence levels are documented in the project-audited source table [22].

In the focal mouse study, cortical NR1 and CB1 expression changes and selected behavioral potentiation were reported [2]; these are study-specific observations that do not establish the full AOP 12 cascade for this case, do not demonstrate molecular mediation through every AOP 12 key event, and do not equate to a chemical-specific causal pathway. AOP 12 is a mechanistic context, not a chemical-specific demonstrated pathway for the focal case. AOP 13 and AOP 48 describe different contexts and are not asserted to apply to the focal study conditions [1].

## 4. Integrated Results

### 4.1 Database-Integration and Analysis Findings

The integration added structure beyond an INCB source list [6, 7], linking resolved identifiers across the sources in Table 1. For the approved PCP/Δ9-THC case, two identifier-level convergences were identified through distinct database and context routes. **The CTD citation is not independent replication, and the mouse-literature association and the human-target mapping are not direction-matched; they do not constitute a chemical-specific AOP.** Identifier overlap, target or gene links, pathway membership, and network edges are different evidence relations; none alone establishes a mixture effect, synergy/additivity, or causal pharmacological equivalence [19, 20].

### 4.2 Previously Published Study Findings

The focal study, PMID 28648819 [2], is a developmental mouse study using a sequential exposure design: a single neonatal PCP dose, followed by subacute Δ9-THC in early adulthood. At abstract-level review, PCP alone changed Morris water maze and prepulse inhibition outcomes but not locomotor or novel object recognition outcomes; PCP followed by Δ9-THC showed potentiated locomotor, novel object recognition, and Morris water maze changes compared with PCP alone. Cortical NR1 expression decreased in the PCP and PCP+Δ9-THC groups; CB1 expression decreased in the THC and PCP+Δ9-THC groups [2]. These are reported observations, not project experiments. The abstract does not provide a formal additivity reference or model; formal synergy/additivity remains unclassified.

The cocaine–ethanol PK comparator, PMID 14636972 [3], is a separate acute controlled human study in which ethanol altered cocaine biotransformation, producing cocaethylene and lower benzoylecgonine concentrations, with more total intoxication reported for the combination [3]. This is a directly observed PK interaction; it is not AO 341 evidence, not a developmental AOP context, and not a formal synergy/additivity experiment.

The adult-rat PCP/THC study, PMID 32163506 [5], used a sub-chronic PCP adult-rat model; low THC doses improved selected schizophrenia-related measures, the high dose did not show the same benefit, and THC did not alter amphetamine-induced hyperactivity [5]. The species, model, timing, dose range, and endpoints differ from the focal neonatal-mouse study.

### 4.3 Evidence Appraisal

**Table 2. Integrated evidence appraisal.**

| Evidence type | Source | Key finding | Interpretation boundary |
|---|---|---|---:|
| Direct evidence | PMID 28648819; mouse; abstract-level | Selected behavioral potentiation; cortical NR1/CB1 expression changes reported | Sequential exposure; no formal additivity/synergy test; mediation unestablished. The paper's THC scope is not equated with the broad INCB entry |
| Supporting evidence | ChEMBL + UniProt; human target records | PCP and dronabinol records map to CNR1/Gene 1268; PCP has 2 AC50 records, both >30,000 nM; dronabinol has 34 mixed-endpoint records | Assays are not matched. Target mapping does not provide a causal bridge to behavior |
| Biological context | CTD + AOP-Wiki | CTD cites the same PMID; AOP 12/13 developmental NMDAR-antagonist context differs from adult AOP 48 receptor-overactivation context | CTD is not independent replication; no chemical-specific Event/KER assignment |
| Evidence gap | Integrated appraisal | No human AO 341 outcome or complete chemical-specific causal chain established | Formal interaction class and chemical-specific AOP remain unestablished |

## 5. Discussion & Conclusion

### 5.1 Psychiatric Disease Associations

**Table 3. Psychiatric and pharmacogenomic analysis findings.**

| Analysis | Method and source | Verified result | Interpretation and limitation |
|---|---|---|---:|
| CTD psychiatric keyword screen | Project keyword screen of curated CTD chemical-disease associations; approved evidence brief and final claim audit [12] | 30 keyword-screen records; PCP D010622–schizophrenia MESH:D012559 is marker/mechanism and cites PMID 28648819 | Screening count is not a validated psychiatric outcome classifier; the citation is the same focal mouse study, not independent replication or proof of PCP-caused schizophrenia |
| Open Targets psychiatric associations | Selected Open Targets target-disease associations; project selection table [14] | 15 selected associations; 4 match psychiatric terms. CNR1 ENSG00000118432–schizophrenia MONDO_0005090 score **0.353406** | Target-disease context is not a chemical-disease association or causal effect; scores are not comparable risk probabilities |
| ClinPGx normalization | Staged candidate-specific ClinPGx query and normalization; project query result [15] | 0 normalized candidate-specific annotation rows | A project query/normalization outcome; ClinPGx is the queried resource and the zero-row result is a project query outcome, not evidence that pharmacogenomic literature is absent; CPIC is a separate source |
| CPIC methadone/CYP2B6 | CPIC guideline evidence synthesis, PMID 38863207 [4] | CYP2B6 variants can alter methadone concentrations, especially **S-methadone**; clinical effects are inconsistent; guideline does not support a routine genotype-based change to standard prescribing | Population-level guideline synthesis, not patient-specific response or adverse-event probability; not treatment advice |

### 5.2 Pharmacogenomic Variability and Individual Responses

Documented CYP2B6-related pharmacokinetic variation [4] does not establish patient-specific adverse-event risk or support a routine genotype-based change to standard prescribing.

### 5.3 Methodological Improvements, Overall Limitations, and Conclusion

AOP 12 is retained as a contextual framework with no chemical-specific causal claim for the focal case [1, 23]; official AOP status, relationship evidence levels, and applicability to a specific chemical or study are separate properties [1]. Species, developmental stage, tissue, exposure timing and duration, receptor-action direction, assay context, and endpoint are preserved for each case; incompatible studies are not pooled [2, 3, 4, 5].

Based on the verified results and evidence boundaries of this project, database integration provides supporting biological context, identifier-resolved target and gene links, curated disease and pathway associations, and official AOP framework structure, but it does not, on its own, explain or establish the biological mechanisms of AO 341 impairment in a chemical-specific, causal sense for the focal case. **The AOP 12 framework [1] offers a plausible general neurodevelopmental-mechanism context for NMDA receptor antagonism, and the focal mouse study [2] reported sequential-exposure behavioral potentiation and cortical NR1/CB1 expression changes, but no complete chemical-specific AOP chain, no formal synergy/additivity classification, and no human AO 341 outcome are established by the supplied evidence.** Psychiatric and pharmacogenomic associations are contextual and do not establish clinical causation or individual risk [2, 4, 12, 14].

## 6. References

[1] OECD AOP-Wiki. Adverse Outcome Pathway 12: Binding of antagonist, NMDA receptors, leads to impairment, learning and memory. AOP-Wiki. https://aopwiki.org/aops/12. Event/KER source tables: `experiment/tables/final/figure3_aop12_event_nodes.csv`, `figure3_aop12_ker_edges.csv`.

[2] Rodríguez G, Neugebauer NM, Yao KL, Meltzer HY, Csernansky JG, Dong H. Δ9-tetrahydrocannabinol (Δ9-THC) administration after neonatal exposure to phencyclidine potentiates schizophrenia-related behavioral phenotypes in mice. *Pharmacol Biochem Behav*. 2017. PMID: 28648819. DOI: 10.1016/j.pbb.2017.06.010. https://pubmed.ncbi.nlm.nih.gov/28648819/.

[3] Harris DS, Everhart ET, Mendelson J, Jones RT. The pharmacology of cocaethylene in humans following cocaine and ethanol administration. *Drug Alcohol Depend*. 2003. PMID: 14636972. DOI: 10.1016/S0376-8716(03)00200-X. https://pubmed.ncbi.nlm.nih.gov/14636972/.

[4] Robinson KM, Eum S, Desta Z, Tyndale RF, Gaedigk A, Crist RC, Haidar CE, Myers AL, Samer CF, Somogyi AA, Zubiaur P, Iwuchukwu OF, Whirl-Carrillo M, Klein TE, Caudle KE, Donnelly RS, Kharasch ED. Clinical Pharmacogenetics Implementation Consortium Guideline for CYP2B6 Genotype and Methadone Therapy. *Clin Pharmacol Ther*. 2024. PMID: 38863207. DOI: 10.1002/cpt.3338. https://pubmed.ncbi.nlm.nih.gov/38863207/.

[5] Seillier A, Martinez AA, Giuffrida A. Differential effects of Δ9-tetrahydrocannabinol dosing on correlates of schizophrenia in the sub-chronic PCP rat model. *PLOS ONE*. 2020. PMID: 32163506. DOI: 10.1371/journal.pone.0230238. https://pubmed.ncbi.nlm.nih.gov/32163506/.

[6] International Narcotics Control Board. Yellow List of Narcotic Drugs. INCB. https://www.incb.org/incb/en/narcotic-drugs/Yellowlist/yellow-list.html.

[7] International Narcotics Control Board. Green List of Psychotropic Substances. INCB. https://www.incb.org/incb/en/psychotropics/green-list.html.

[8] NIH/NLM PubChem. PUG REST documentation. PubChem. https://pubchem.ncbi.nlm.nih.gov/docs/pug-rest.

[9] EMBL-EBI ChEMBL. ChEMBL database. https://www.ebi.ac.uk/chembl/. CC BY-SA.

[10] UniProt Consortium. UniProtKB entry P21554 (CNR1). UniProt. https://www.uniprot.org/uniprotkb/P21554.

[11] Reactome Consortium. Reactome pathway database. Reactome. https://reactome.org/.

[12] Comparative Toxicogenomics Database. CTD database. CTD. https://ctdbase.org/. Research and educational use; commercial reproduction/use requires prior express written permission.

[13] NCBI/PubMed. PubMed citation database. https://pubmed.ncbi.nlm.nih.gov/.

[14] Open Targets Platform. Open Targets Platform. https://platform.opentargets.org/. Platform data CC0 1.0.

[15] ClinPGx. Pharmacogenomic annotation resources. https://www.clinpgx.org/.

[16] Project mapping-validation and manual-review records. `experiment/tables/final_claim_validation.csv`.

[17] Project integrated evidence records. `experiment/tables/final_claim_validation.csv`; `experiment/final_research_audit.md`.

[18] Project integrated network records. `experiment/final_research_audit.md`.

[19] Project shared-target evidence for the approved PCP/Δ9-THC case. `experiment/tables/step05_final/existing_case_common_node_summary.csv`; `shared_target_evidence_summary.csv`.

[20] Project shared-target assay detail for the approved PCP/Δ9-THC case. `experiment/tables/step05_final/shared_target_assay_detail.csv`. ChEMBL CC BY-SA 3.0.

[21] Project species-coverage source (ChEMBL-derived). `experiment/tables/final/figure2_species_data_coverage.csv`. ChEMBL [9] under CC BY-SA.

[22] AOP 12 Event/KER source tables. `experiment/tables/final/figure3_aop12_event_nodes.csv`; `figure3_aop12_ker_edges.csv`. Official AOP-Wiki structure; BY-SA attribution applies.

[23] Project AOP step02 final audit. `experiment/tables/aop_step02_final_audit.csv`. AOP-Wiki pages 12, 13, 48 BY-SA; Event/KER pages BY-SA.
