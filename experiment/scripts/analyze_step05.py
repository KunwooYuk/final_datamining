#!/usr/bin/env python
"""Reproducible STEP 05 analyses from the staged STEP 04 data.

No API calls are made. Target species and assay species are kept separate;
activity endpoints are summarized within their original type/unit strata.
All record counts describe database coverage, never toxicity or risk.
"""
from pathlib import Path
import json
import re
import textwrap

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import networkx as nx

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "processed" / "step04_3"
PROC_OUT = ROOT / "data" / "processed" / "step05"
FIG = ROOT / "experiment" / "figures" / "step05"
TAB = ROOT / "experiment" / "tables" / "step05"
SOURCE_TAB = ROOT / "experiment" / "tables"
PROC_OUT.mkdir(parents=True, exist_ok=True)
FIG.mkdir(parents=True, exist_ok=True)
TAB.mkdir(parents=True, exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9,
                     "axes.titlesize": 12, "figure.dpi": 120,
                     "savefig.bbox": "tight"})
sns.set_theme(style="whitegrid", context="notebook")

def read(name):
    return pd.read_csv(DATA / name, low_memory=False)

def save_figure(fig, stem):
    fig.savefig(FIG / f"{stem}.png", dpi=320, facecolor="white")
    fig.savefig(FIG / f"{stem}.pdf", facecolor="white")
    plt.close(fig)

def save_data_figure(df, name):
    df.to_csv(TAB / name, index=False, encoding="utf-8-sig")

def write(df, name):
    df.to_csv(TAB / name, index=False, encoding="utf-8-sig")

activities = read("chembl_activities.csv")
targets = read("chembl_target_metadata.csv")
assays = read("chembl_assays.csv")
chembl_mols = read("chembl_molecules.csv")
selection = pd.read_csv(SOURCE_TAB / "target_selection_audit.csv", low_memory=False)
ctd_gene = read("ctd_chemical_gene_interactions.csv")
ctd_dis = read("ctd_chemical_disease.csv")
reactome = read("reactome_pathways.csv")
uniprot = read("uniprot_proteins.csv")
edges = read("database_linkage_edges.csv")
lit = read("literature_case_appraisal.csv")
aop_case = read("aop_case_applicability.csv")
pgx = read("pharmacogenomics_evidence.csv")
pubmed = read("pubmed_records.csv")
ot = read("opentargets_target_disease_associations.csv")
entities = read("chemical_entities.csv")

# Target-level scope and inclusion status, preserving all metadata categories.
target_dist = (targets.merge(selection[["target_chembl_id", "selection_status", "research_role"]],
                             on="target_chembl_id", how="left", validate="one_to_one")
              .groupby(["target_type", "organism", "selection_status"], dropna=False)
              .agg(unique_target_ids=("target_chembl_id", "nunique"),
                   activity_records=("target_chembl_id", lambda s: int(activities["target_chembl_id"].isin(s).sum())))
              .reset_index())
write(target_dist, "step05_target_scope_summary.csv")

# Compact target type x species x selection status counts for the target distribution figure.
target_type_species = (targets.merge(selection[["target_chembl_id", "selection_status"]], on="target_chembl_id", how="left", validate="one_to_one")
                       .assign(species_scope=lambda d: d.organism.map({"Homo sapiens":"Human", "Mus musculus":"Mouse", "Rattus norvegicus":"Rat"}).fillna("Other / unknown"))
                       .groupby(["target_type", "species_scope", "selection_status"], dropna=False)
                       .agg(target_ids=("target_chembl_id", "nunique")).reset_index())
write(target_type_species, "step05_target_type_species_selection.csv")

# Join target metadata and assay metadata only on official ChEMBL identifiers.
act = activities.merge(targets, on="target_chembl_id", how="left", validate="many_to_one", suffixes=("", "_meta"))
act = act.merge(selection[["target_chembl_id", "selection_status", "research_role"]],
                on="target_chembl_id", how="left", validate="many_to_one")
assay_cols = ["assay_chembl_id", "assay_organism", "assay_tax_id", "assay_type_description",
              "confidence_score", "confidence_description", "relationship_type", "assay_tissue", "assay_cell_type"]
act = act.merge(assays[assay_cols], on="assay_chembl_id", how="left", validate="many_to_one")
act["assay_organism_status"] = np.where(act["assay_organism"].notna(), "REPORTED_IN_DETAIL_TABLE", "NOT_REPORTED_IN_BOUNDED_ASSAY_TABLE")
act["analysis_species_scope"] = act["organism"].map({"Homo sapiens":"PRIMARY_HUMAN", "Mus musculus":"SUPPORTING_MOUSE", "Rattus norvegicus":"SUPPORTING_RAT"}).fillna("OUTSIDE_CORE_OR_UNSPECIFIED")
cols = ["entity_id", "activity_id", "molecule_chembl_id", "target_chembl_id", "target_name", "target_type", "organism", "taxonomy_id",
        "uniprot_accessions", "selection_status", "research_role", "assay_chembl_id", "assay_organism", "assay_tax_id",
        "assay_organism_status", "assay_type", "assay_type_description", "confidence_score", "confidence_description",
        "relationship_type", "standard_type", "standard_value", "standard_units", "standard_relation", "pchembl_value",
        "data_validity_comment", "data_validity_description", "document_chembl_id", "document_year", "analysis_species_scope"]
act[[c for c in cols if c in act.columns]].to_csv(PROC_OUT / "chembl_activity_context.csv", index=False, encoding="utf-8-sig")

core = act[act["analysis_species_scope"].isin(["PRIMARY_HUMAN", "SUPPORTING_MOUSE", "SUPPORTING_RAT"])].copy()
coverage = (core.groupby(["entity_id", "analysis_species_scope", "target_type", "selection_status"], dropna=False)
            .agg(activity_records=("activity_id", "nunique"), unique_targets=("target_chembl_id", "nunique"),
                 unique_assays=("assay_chembl_id", "nunique"), endpoint_types=("standard_type", "nunique"),
                 assay_species_reported_records=("assay_organism", "count"),
                 records_with_validity_flag=("data_validity_comment", "count"))
            .reset_index())
write(coverage, "step05_activity_coverage.csv")

# Review set only: prior anchors plus the metadata-audit candidates; not a potency ranking.
review_status = selection.selection_status.astype(str).str.startswith(("INCLUDE_EXISTING_", "PRIORITY_CANDIDATE_STEP05_"))
review_ids = set(selection.loc[review_status, "target_chembl_id"])
review_activity = act[act.target_chembl_id.isin(review_ids)]
review_counts = (review_activity.groupby("target_chembl_id", dropna=False)
                 .agg(activity_records=("activity_id", "nunique"),
                      chemical_entities=("entity_id", lambda x: ";".join(sorted(set(x.dropna().astype(str))))),
                      endpoint_types=("standard_type", lambda x: ";".join(sorted(set(x.dropna().astype(str))))),
                      unique_assays=("assay_chembl_id", "nunique"))
                 .reset_index())
review_table = (selection[selection.target_chembl_id.isin(review_ids)]
                .merge(review_counts, on="target_chembl_id", how="left", validate="one_to_one"))
review_table.to_csv(TAB / "step05_target_selection_activity.csv", index=False, encoding="utf-8-sig")

# Endpoint values are never pooled across endpoint type, units, relation, assay type or species.
endpoint = (core.groupby(["entity_id", "analysis_species_scope", "standard_type", "standard_units", "standard_relation", "assay_type"], dropna=False)
            .agg(activity_records=("activity_id", "nunique"), unique_targets=("target_chembl_id", "nunique"),
                 unique_assays=("assay_chembl_id", "nunique"), values_reported=("standard_value", "count"),
                 validity_flagged=("data_validity_comment", "count"), confidence_scores_reported=("confidence_score", "count"))
            .reset_index())
write(endpoint, "step05_assay_endpoint_summary.csv")

# CTD disease term screen: curated labels only, not validated clinical outcomes.
def outcome_bucket(name):
    x = str(name).lower()
    if re.search(r"learn|memory|cognit|amnestic", x): return "AO341_related_term_screen"
    if re.search(r"neurodegener|alzheimer|parkinson|huntington", x): return "AO352_related_term_screen"
    if re.search(r"schizophren|psych|bipolar|depress|anxiety", x): return "psychiatric_term_screen"
    if re.search(r"nervous system|neurolog|seizure|ataxia", x): return "other_neurologic_term_screen"
    return "other_curated_disease"
ctd_dis["screen_category"] = ctd_dis["DiseaseName"].map(outcome_bucket)
ctd_out = (ctd_dis.groupby(["query_entity", "screen_category"], dropna=False)
           .agg(curated_records=("DiseaseID", "size"), unique_disease_ids=("DiseaseID", "nunique"),
                unique_pmids=("PubMedIDs", lambda s: len(set(p for v in s.dropna() for p in str(v).split("|") if p))))
           .reset_index())
ctd_out["interpretation"] = "CTD curated disease-term screen; association is not clinical causation or incidence"
write(ctd_out, "step05_outcome_evidence_summary.csv")

# Exact source-specific coverage summaries; counts are records/edges, not independent studies.
link_summary = (edges.groupby(["from_database", "relationship", "to_database", "evidence_scope"], dropna=False)
                .agg(edge_records=("from_id", "size"), unique_source_ids=("from_id", "nunique"),
                     unique_target_ids=("to_id", "nunique"), unique_endpoint_pairs=("from_id", lambda s: 0))
                .reset_index())
pair_counts = edges.groupby(["from_database", "relationship", "to_database", "evidence_scope"], dropna=False).apply(
    lambda d: d[["from_id", "to_id"]].drop_duplicates().shape[0], include_groups=False).to_numpy()
link_summary["unique_endpoint_pairs"] = pair_counts
write(link_summary, "step05_cross_database_linkage_summary.csv")

# Provenance-bearing, case-scoped graph edges. Joins use saved official IDs; CTD-to-INCB
# chemical links are only included when full InChIKey and CAS both support the mapping.
graph_edges = []
def add_edge(src_type, src_id, src_label, dst_type, dst_id, dst_label, source, relation, evidence_class, species="", records=1, source_ids="", note=""):
    graph_edges.append({"source_node_type":src_type,"source_id":str(src_id),"source_label":str(src_label),
                        "target_node_type":dst_type,"target_id":str(dst_id),"target_label":str(dst_label),
                        "source_database":source,"relationship":relation,"evidence_class":evidence_class,
                        "species_context":species,"record_count":int(records),"source_record_ids":source_ids,"interpretation_note":note})

# ChEMBL chemical -> selected target assay records.
entity_labels = dict(zip(entities.id.astype(str), entities.name.astype(str)))
mol_to_entity = chembl_mols.set_index("molecule_chembl_id").entity_id.to_dict()
review_ids = set(selection.loc[review_status,"target_chembl_id"].astype(str))
target_lookup = targets.set_index("target_chembl_id")
activity_graph = act[act.target_chembl_id.astype(str).isin(review_ids)].copy()
for (entity, tid), g in activity_graph.groupby(["entity_id","target_chembl_id"]):
    tm=target_lookup.loc[tid]
    add_edge("Chemical",entity,entity_labels.get(str(entity),entity),"ChEMBL target",tid,tm.target_name,
             "ChEMBL","assay activity record","Direct assay measurement record (endpoint-specific; not an adverse outcome)",
             str(tm.organism),g.activity_id.nunique(),";".join(g.activity_id.astype(str).head(30)),"See activity context table; measurements not pooled")

# Target -> protein and protein -> gene from component accession and UniProt cross-reference.
accession_to_protein = uniprot.set_index("accession").to_dict("index")
target_components_edges=[]
for _,tm in targets[targets.target_chembl_id.astype(str).isin(review_ids)].iterrows():
    for acc in str(tm.uniprot_accessions).split(";"):
        acc=acc.strip()
        if not acc or acc.lower()=="nan": continue
        prot=accession_to_protein.get(acc,{})
        add_edge("ChEMBL target",tm.target_chembl_id,tm.target_name,"Protein",acc,prot.get("protein_name",acc),
                 "ChEMBL / UniProt","target component accession","Identifier cross-reference; complex components not individual measured outcomes",str(tm.organism))
        if prot:
            geneid=str(prot.get("gene_ids",""))
            add_edge("Protein",acc,prot.get("protein_name",acc),"Gene",geneid,prot.get("gene",geneid),
                     "UniProt","protein-to-gene cross-reference","Exact UniProt accession record",str(prot.get("organism","")))

# Protein -> pathway membership; membership is contextual, not chemical causality.
for _,r in reactome.iterrows():
    p=accession_to_protein.get(str(r.uniprot_accession),{})
    add_edge("Protein",r.uniprot_accession,p.get("protein_name",r.uniprot_accession),"Pathway",r.pathway_id,r.pathway_name,
             "Reactome","pathway membership","Curated pathway membership only",str(r.species))

# Verified CAS + exact full InChIKey bridges from approved INCB records to CTD chemical IDs.
master=pd.read_csv(ROOT/"data"/"processed"/"chemical_master.csv",low_memory=False)
master=master.rename(columns={"InChIKey":"master_inchikey","CAS Number (INCB 기재)":"master_cas","CID":"master_cid"})
master["master_cid_norm"]=master.master_cid.astype(str).str.replace(r"\.0$","",regex=True)
entity_by_cid={str(int(r.cid)):r for _,r in entities.dropna(subset=["cid"]).iterrows()}
master_by_cid=master.set_index("master_cid_norm")
ctd_chem=pd.concat([ctd_gene[["query_entity","ChemicalID","CasRN"]],ctd_dis[["query_entity","ChemicalID","CasRN"]]],ignore_index=True).drop_duplicates()
ctd_map={}
for _,r in ctd_chem.dropna(subset=["CasRN"]).iterrows():
    cas=str(r.CasRN).strip()
    hits=master[master.master_cas.astype(str).str.strip().eq(cas)]
    for _,m in hits.iterrows():
        cid=m.master_cid_norm
        ent=entity_by_cid.get(cid)
        if ent is not None and str(m.master_inchikey)==str(ent["PubChem_InChIKey"]):
            ctd_map[(str(ent["id"]),str(r.ChemicalID))]=(cas,str(ent["name"]),str(r.query_entity))
for (entity,ctdid),(cas,name,qname) in ctd_map.items():
    add_edge("Chemical",entity,name,"CTD chemical",ctdid,qname,"INCB / PubChem / CTD","CAS + full InChIKey crosswalk",
             "Cross-database chemical identity validated by exact CAS and full InChIKey",records=1,source_ids=cas)

# CTD curated chemical-gene and chemical-disease relationships for exactly bridged entities only.
ctd_ids_by_entity={ent:ctdid for ent,ctdid in ctd_map}
geneid_to_protein={str(v.get("gene_ids")):acc for acc,v in accession_to_protein.items() if v.get("gene_ids")}
for ent,ctdid in ctd_ids_by_entity.items():
    sub=ctd_gene[ctd_gene.ChemicalID.astype(str).eq(ctdid)]
    for geneid,g in sub.groupby("GeneID",dropna=True):
        geneid=str(int(geneid)) if str(geneid).endswith(".0") else str(geneid)
        if geneid not in geneid_to_protein: continue
        protacc=geneid_to_protein[geneid]; prot=accession_to_protein[protacc]
        add_edge("CTD chemical",ctdid,str(g.ChemicalName.iloc[0]),"Gene",geneid,str(g.GeneSymbol.iloc[0]),"CTD","curated chemical-gene relation",
                 "Literature-curated relation; action text/PMIDs retained in source table",str(g.Organism.iloc[0]),len(g),";".join(g.PubMedIDs.dropna().astype(str).head(20)),"Not a direct AOP or clinical causal claim")
    dis=ctd_dis[ctd_dis.ChemicalID.astype(str).eq(ctdid)]
    dis=dis[dis.DiseaseName.map(outcome_bucket).isin(["AO341_related_term_screen","AO352_related_term_screen","psychiatric_term_screen"])]
    for _,r in dis.iterrows():
        add_edge("CTD chemical",ctdid,str(r.ChemicalName),"Disease",r.DiseaseID,r.DiseaseName,"CTD","curated chemical-disease association",
                 "Curated association; not causality/incidence",records=1,source_ids=str(r.PubMedIDs),note=str(r.DirectEvidence))

# Exact gene-to-disease target associations, not chemical causation.
for _,r in ot.iterrows():
    geneid=next((str(v.get("gene_ids")) for v in uniprot.to_dict("records") if str(v.get("ensembl_ids"))==str(r.ensembl_id)),"")
    add_edge("Gene",geneid or r.ensembl_id,r.gene,"Disease",r.disease_id,r.disease,"Open Targets","target-disease association",
             "Target-disease association; not chemical causation",records=1,source_ids=str(r.ensembl_id),note=f"association_score={r.association_score}")

gedges=pd.DataFrame(graph_edges).drop_duplicates(subset=["source_node_type","source_id","target_node_type","target_id","source_database","relationship","source_record_ids"])
gedges.to_csv(PROC_OUT/"integrated_network_edges.csv",index=False,encoding="utf-8-sig")
node_rows=[]
for side in ["source","target"]:
    typ_col=f"{side}_node_type"; id_col=f"{side}_id"; label_col=f"{side}_label"
    part=gedges[[typ_col,id_col,label_col]].rename(columns={typ_col:"node_type",id_col:"node_id",label_col:"label"})
    node_rows.append(part)
gnodes=pd.concat(node_rows).drop_duplicates(["node_type","node_id"])
gnodes.to_csv(PROC_OUT/"integrated_network_nodes.csv",index=False,encoding="utf-8-sig")

# AOP context matching table: official scope comes from the already staged AOP-Wiki notes.
aop_notes=pd.read_csv(ROOT/"data"/"processed"/"aop_scope_notes.csv")
aop_fit=aop_case.merge(aop_notes[["aop_id","exposure_and_stage_note"]],on="aop_id",how="left",validate="many_to_one")
aop_fit["event_level_match"]="No official Event/KER ID assigned from current case appraisal"
aop_fit["overall_fit_class"]="Contextual/partial; full AOP not asserted"
write(aop_fit,"step05_aop_evidence_mapping.csv")

# AOP application remains at evidence/context level. No chemical-to-AOP causal edge is fabricated.
aop_case = aop_case.copy()
aop_case["analysis_interpretation"] = "Contextual mechanism reference only; no complete chemical-specific AOP asserted"
write(aop_case, "step05_aop_applicability.csv")

# Capture interaction classifications from the bounded reviewed case set.
lit["step05_interaction_class"] = lit["case_id"].map({
    "CORE_PCP_THC": "Reported potentiation; formal synergy/additivity indeterminate",
    "ALT_COCAINE_ETHANOL": "Directly measured pharmacokinetic interaction; not an AO341 synergy test",
    "PGX_METHADONE": "Pharmacogenomic PK variability; interaction class not applicable"
}).fillna("Retain source appraisal; classification requires case-specific direct evidence")
lit["source_review_level"] = lit["case_id"].map({
    "CORE_PCP_THC": "PubMed abstract-level review",
    "ALT_COCAINE_ETHANOL": "PubMed/publisher abstract-level review",
    "PGX_METHADONE": "Official CPIC guideline full-text review"
}).fillna("Staged appraisal; review level unspecified")
write(lit, "step05_interaction_case_evidence.csv")

# Concise evidence inventory for the report and bounded bonus analyses.
bonus = pd.DataFrame([
    ["Psychiatric association", "CTD curated chemical-disease", int(ctd_dis[ctd_dis.DiseaseName.map(outcome_bucket).eq("psychiatric_term_screen")].shape[0]), "Broad keyword screen of disease terms; not causation or treatment effect"],
    ["Psychiatric association", "Open Targets psychiatric-term target-disease", int(ot.disease.map(outcome_bucket).eq("psychiatric_term_screen").sum()), "Target-gene disease association; not chemical causation"],
    ["Cross-domain context", "Open Targets all screened target-disease associations", len(ot), "Includes cognitive/neurodegenerative and psychiatric terms; not chemical causation"],
    ["Individual response", "ClinPGx normalized candidate PGx annotations", 0, "No normalized candidate-specific annotation in staged query; one status row is not an annotation"],
    ["Individual response", "CPIC / PubMed", int(pgx.PMID.notna().sum()), "Methadone CYP2B6 evidence synthesis; no genotype-based standard prescribing change"],
], columns=["analysis_domain", "source", "records", "interpretation_limit"])
write(bonus, "step05_psychiatric_pgx_summary.csv")

# Compact psychiatric evidence table from existing CTD, Open Targets and PubMed records.
psy_rows=[]
psy_ctd=ctd_dis[ctd_dis.DiseaseName.map(outcome_bucket).eq("psychiatric_term_screen")]
pubmed_lookup=pubmed.copy(); pubmed_lookup["PMID_key"]=pubmed_lookup.PMID.astype(str)
for _,r in psy_ctd.iterrows():
    pmids=[x for x in str(r.PubMedIDs).split("|") if x and x.lower()!="nan"]
    if not pmids: pmids=[""]
    for pmid in pmids:
        hit=pubmed_lookup[pubmed_lookup.PMID_key.eq(pmid)]
        psy_rows.append({"source":"CTD","chemical_query":r.query_entity,"chemical_id":r.ChemicalID,"gene_or_target":"",
                         "gene_id":"","disease":r.DiseaseName,"disease_id":r.DiseaseID,"PMID":pmid,
                         "PMID_title":hit.title.iloc[0] if len(hit) else "Not in staged PubMed citation table",
                         "relation_or_evidence":r.DirectEvidence,"evidence_class":"Curated chemical-disease association",
                         "interpretation_limit":"Association/curation label only; does not establish causal disease induction or treatment effect"})
for _,r in ot[ot.disease.map(outcome_bucket).eq("psychiatric_term_screen")].iterrows():
    psy_rows.append({"source":"Open Targets","chemical_query":"","chemical_id":"","gene_or_target":r.gene,
                     "gene_id":r.ensembl_id,"disease":r.disease,"disease_id":r.disease_id,"PMID":"",
                     "PMID_title":"","relation_or_evidence":f"association_score={r.association_score}",
                     "evidence_class":"Target-disease association","interpretation_limit":"Not a chemical-disease causal edge; score is not an individual risk probability"})
psy_table=pd.DataFrame(psy_rows)
write(psy_table,"step05_psychiatric_evidence_summary.csv")

# Figure 1: absolute counts plus composition, including other and unknown target taxa.
species_names = {"Homo sapiens":"Human", "Mus musculus":"Mouse", "Rattus norvegicus":"Rat"}
species_all = act.assign(species_display=act.organism.map(species_names).fillna("Other / unknown"))
species_counts = (species_all.groupby(["entity_id", "species_display"]).activity_id.nunique()
                  .unstack(fill_value=0).reindex(columns=["Human", "Mouse", "Rat", "Other / unknown"], fill_value=0))
species_comp = species_counts.div(species_counts.sum(axis=1).replace(0, np.nan), axis=0).fillna(0)
species_figure_data = species_counts.reset_index().merge(
    species_comp.add_suffix("_proportion").reset_index(), on="entity_id", validate="one_to_one")
write(species_figure_data, "step05_species_figure_data.csv")
sp_colors = ["#3269a8", "#e39b36", "#4c9a68", "#999999"]
chemical_short={"Cocaine":"Cocaine","Ethanol":"Ethanol","Methadone":"Methadone","Phencyclidine":"PCP","Delta-9-tetrahydrocannabinol":"Delta-9 THC"}
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5), gridspec_kw={"width_ratios":[1.1,1]})
species_counts.index = species_counts.index.map(lambda x: chemical_short.get(entity_labels.get(str(x), str(x)),str(x)))
species_comp.index = species_comp.index.map(lambda x: chemical_short.get(entity_labels.get(str(x), str(x)),str(x)))
species_counts.plot(kind="bar", stacked=True, ax=ax1, color=sp_colors, width=.72)
species_comp.plot(kind="bar", stacked=True, ax=ax2, color=sp_colors, width=.72, legend=False)
ax1.set(title="Absolute record counts", xlabel="Chemical", ylabel="ChEMBL activity records")
ax2.set(title="Composition of records", xlabel="Chemical", ylabel="Share of activity records", ylim=(0,1))
for ax in (ax1,ax2): ax.tick_params(axis="x", rotation=0)
ax1.legend(title="Target organism", fontsize=8, loc="upper right")
fig.suptitle("ChEMBL activity records by target organism", y=1.02)
fig.text(.5,.01,"Target organism is annotated target species, not necessarily assay organism; counts are database coverage only.",ha="center",fontsize=8)
fig.subplots_adjust(bottom=.18)
save_figure(fig, "step05_chembl_species_coverage")

# Figure 2: endpoint record counts split by Human and rodent target species.
# The display selection is saved; endpoint types and potency values are never pooled.
top_endpoints = endpoint.groupby("standard_type").activity_records.sum().sort_values(ascending=False).head(8).index
endpoint_selection = (endpoint.groupby("standard_type").activity_records.sum().reindex(top_endpoints)
                     .rename("total_records").reset_index())
endpoint_selection["selection_rule"] = "Top 8 endpoint types by staged activity-record count; descriptive coverage only"
write(endpoint_selection, "step05_endpoint_display_selection.csv")
endpoint_view = endpoint[endpoint.standard_type.isin(top_endpoints)].copy()
species_panels = [("PRIMARY_HUMAN","Human targets"),("SUPPORTING_MOUSE","Mouse targets"),("SUPPORTING_RAT","Rat targets")]
fig, axes = plt.subplots(1,3,figsize=(15,6),sharey=True)
vmax = max(1,int(endpoint_view.activity_records.max()))
for ax,(scope,title) in zip(axes,species_panels):
    sub=endpoint_view[endpoint_view.analysis_species_scope.eq(scope)]
    mat=sub.pivot_table(index="standard_type",columns="entity_id",values="activity_records",aggfunc="sum",fill_value=0)
    mat=mat.reindex(index=list(top_endpoints),columns=list(entity_labels.keys()),fill_value=0)
    mat.columns=[chemical_short.get(entity_labels.get(str(c),str(c)),str(c)) for c in mat.columns]
    sns.heatmap(mat,cmap="Blues",vmin=0,vmax=vmax,annot=True,fmt="g",linewidths=.25,
                cbar=(ax is axes[-1]),cbar_kws={"label":"Activity records"} if ax is axes[-1] else None,ax=ax)
    ax.set_title(title); ax.set_xlabel("Chemical"); ax.tick_params(axis="x",rotation=0,labelsize=8)
axes[0].set_ylabel("ChEMBL endpoint type")
fig.suptitle("Endpoint coverage by target species (record counts; no potency pooling)",y=1.02)
fig.text(.5,.01,"Top eight endpoint types selected by total record count. Counts are not activity magnitudes; assay organism is sparsely reported.",ha="center",fontsize=8)
fig.subplots_adjust(bottom=.16,top=.88,wspace=.16)
save_figure(fig, "step05_endpoint_coverage")

# Figure 3: selected curated outcomes, plotted as coverage counts only.
outplot = ctd_out[ctd_out.screen_category.isin(["AO341_related_term_screen", "AO352_related_term_screen", "psychiatric_term_screen"])]
if not outplot.empty:
    mat = outplot.pivot(index="query_entity", columns="screen_category", values="curated_records").fillna(0)
    mat.index=[chemical_short.get(entity_labels.get(str(x),str(x)),str(x)) for x in mat.index]
    mat=mat.rename(columns={"AO341_related_term_screen":"Learning / memory terms","AO352_related_term_screen":"Neurodegeneration terms","psychiatric_term_screen":"Psychiatric terms"})
    write(mat.reset_index().rename(columns={"query_entity":"Chemical query"}),"step05_ctd_outcome_figure_data.csv")
    fig, ax = plt.subplots(figsize=(8.8, 4.5))
    sns.heatmap(mat, cmap="Purples", annot=True, fmt="g", linewidths=.4, cbar_kws={"label":"CTD curated records"}, ax=ax)
    ax.set(title="CTD disease-term keyword screen", xlabel="Keyword category", ylabel="Chemical query")
    ax.tick_params(axis="x", rotation=0,labelsize=8)
    fig.text(.5, .01, "Keyword screen of staged CTD disease labels; not a validated outcome classifier, incidence estimate or causal analysis.",ha="center",fontsize=8)
    fig.subplots_adjust(bottom=.2)
    save_figure(fig, "step05_ctd_outcome_screen")

# Figure 4: named case summary with citation, design, observed result and limits.
case_names={"CORE_PCP_THC":"Phencyclidine followed by delta-9-THC",
            "ALT_COCAINE_ETHANOL":"Cocaine plus ethanol",
            "PGX_METHADONE":"Methadone and CYP2B6 genotype"}
case_order=["CORE_PCP_THC","ALT_COCAINE_ETHANOL","PGX_METHADONE"]
case_rows=[]
case_indexed=lit.set_index("case_id").reindex(case_order).reset_index()
case_display_facts={
    "CORE_PCP_THC": {
        "study_type":"Sequential mouse exposure; behavioral endpoints",
        "observed_result":"Potentiation reported for some locomotor, novel-object recognition and water-maze outcomes; cortical NR1/CB1 expression changes were reported.",
        "interpretation_limit":"Single neonatal PCP exposure followed by subacute early-adult THC; not simultaneous dosing or chronic co-exposure. No formal additivity reference; synergy/additivity unclassified.",
        "review_level":"Abstract-level review"},
    "ALT_COCAINE_ETHANOL": {
        "study_type":"Controlled acute pharmacology study; 10 healthy adults",
        "observed_result":"Mean 17 ± 6% of cocaine was converted to cocaethylene; urinary benzoylecgonine decreased 48%; greater subjective intoxication was reported.",
        "interpretation_limit":"Direct PK interaction evidence. Not an AO 341 study and not a formal synergy/additivity test.",
        "review_level":"Abstract-level review"},
    "PGX_METHADONE": {
        "study_type":"CPIC pharmacogenomic guideline",
        "observed_result":"CYP2B6 variation affects methadone pharmacokinetics; evidence does not support routine genotype-based standard prescribing changes.",
        "interpretation_limit":"Guideline evidence, not a co-exposure experiment; no patient-level adverse-event probability is estimated.",
        "review_level":"Official CPIC guideline review"}}
for _,r in case_indexed.iterrows():
    facts=case_display_facts[r.case_id]
    case_rows.append({"case_id":r.case_id,"case_name":case_names.get(r.case_id,r.case_id),"PMID":str(int(r.PMID)),
                      **facts})
case_figure_data=pd.DataFrame(case_rows)
write(case_figure_data,"step05_case_evidence_figure_data.csv")
display_case=case_figure_data.copy()
display_case["case_name"]=["PCP then delta-9-THC","Cocaine + ethanol","Methadone / CYP2B6"]
for col,width in [("case_name",19),("study_type",24),("observed_result",43),("review_level",20),("interpretation_limit",43)]:
    display_case[col]=display_case[col].map(lambda x:textwrap.fill(str(x),width=width))
fig, ax = plt.subplots(figsize=(18,8.5)); ax.axis("off")
case_cols=["case_name","PMID","study_type","observed_result","evidence_level","interpretation_limit"]
case_cols[-2]="review_level"
case_headers=["Case","PMID","Study type","Observed result","Review level","Interpretation limit"]
tbl=ax.table(cellText=display_case[case_cols].values,colLabels=case_headers,loc="center",cellLoc="left",
             colWidths=[.14,.07,.16,.25,.14,.24])
tbl.auto_set_font_size(False); tbl.set_fontsize(7.4); tbl.scale(1,4.6)
for cell in tbl.get_celld().values(): cell.get_text().set_wrap(True); cell.PAD=.08
for (r,c),cell in tbl.get_celld().items():
    if r==0: cell.set_facecolor("#dce8f4"); cell.set_text_props(weight="bold")
    elif r%2: cell.set_facecolor("#f5f7fa")
ax.set_title("Published safety and pharmacogenomic case evidence",pad=18)
save_figure(fig,"step05_case_evidence_matrix")

# Figure 5: full target type/species distribution and scope decisions.
type_totals = target_type_species.groupby("target_type").target_ids.sum().sort_values()
species_pivot = (target_type_species.pivot_table(index="target_type", columns="species_scope", values="target_ids", aggfunc="sum", fill_value=0)
                 .reindex(type_totals.index))
selection_view=selection.copy()
def scope_bucket(value):
    if str(value).startswith("INCLUDE_EXISTING_"): return "Existing anchors"
    if str(value).startswith("PRIORITY_CANDIDATE_STEP05_"): return "Priority candidates"
    if value=="HOLD_RELEVANCE_OR_SPECIES_REVIEW": return "Held: relevance/species"
    if value in ("HOLD_AMBIGUOUS_COMPONENT_SET","HOLD_INCOMPLETE_TARGET_IDENTITY"): return "Held: identity/components"
    return "Excluded from protein network"
selection_view["scope_bucket"]=selection_view.selection_status.map(scope_bucket)
status_totals=selection_view.scope_bucket.value_counts().sort_values()
if int(status_totals.sum()) != 254 or int(target_type_species.target_ids.sum()) != 254:
    raise ValueError("Target scope categories must sum to all 254 unique Target ChEMBL IDs")
target_bar_data=species_pivot.reindex(columns=["Human","Mouse","Rat","Other / unknown"],fill_value=0).copy()
target_bar_data["total_unique_target_ids"]=target_bar_data.sum(axis=1)
target_bar_data.reset_index().to_csv(TAB/"step05_target_type_figure_data.csv",index=False,encoding="utf-8-sig")
scope_figure_data=status_totals.rename("unique_target_ids").reset_index().rename(columns={"index":"analysis_scope"})
write(scope_figure_data,"step05_target_scope_figure_data.csv")
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8), gridspec_kw={"width_ratios":[1.45,1.2],"wspace":.62})
target_bar_data.drop(columns="total_unique_target_ids").plot(kind="barh", stacked=True,
    color=["#3269a8","#e39b36","#4c9a68","#9a9a9a"], ax=ax1, width=.78)
ax1.set(title="ChEMBL target type by target species", xlabel="Unique ChEMBL target IDs", ylabel="Target type")
ax1.legend_.remove()
status_totals.plot(kind="barh", ax=ax2, color="#6b84a3", width=.78)
ax2.set(title="Target analysis scope decisions", xlabel="Unique target IDs", ylabel="Selection status")
ax2.set_yticklabels(status_totals.index, fontsize=8, ha="right")
ax2.tick_params(axis="y", pad=5)
ax2.set_ylabel("")
ax2.margins(y=.05)
for yi,total in enumerate(status_totals.values): ax2.text(total+.5,yi,str(int(total)),va="center",fontsize=8)
for yi,(_,row) in enumerate(target_bar_data.iterrows()):
    ax1.text(row["total_unique_target_ids"]+.25,yi,str(int(row["total_unique_target_ids"])),va="center",fontsize=7)
ax1.set_xlim(0,float(target_bar_data.total_unique_target_ids.max())*1.25)
ax2.set_xlim(0,float(status_totals.max())*1.2)
fig.suptitle("Target coverage and analysis scope (not a toxicity ranking)", y=1.01)
fig.legend(handles=[plt.Line2D([0],[0],color=c,lw=7,label=l) for c,l in zip(["#3269a8","#e39b36","#4c9a68","#9a9a9a"],["Human","Mouse","Rat","Other / unknown"])],
           title="Target organism",loc="lower center",bbox_to_anchor=(.39,.015),ncol=4,fontsize=8,frameon=True)
fig.subplots_adjust(bottom=.15,top=.94)
save_figure(fig,"step05_target_type_species_selection")

# Figure 6: report-focused identifier-resolved core network; complete graph remains in CSV.
G=nx.MultiDiGraph()
for _,r in gnodes.iterrows(): G.add_node((r.node_type,str(r.node_id)), label=str(r.label), node_type=r.node_type, identifier=str(r.node_id))
for _,r in gedges.iterrows():
    u=(r.source_node_type,str(r.source_id)); v=(r.target_node_type,str(r.target_id))
    if u in G and v in G: G.add_edge(u,v, evidence_class=r.evidence_class, relationship=r.relationship, species_context=r.species_context)
core_nodes={("Chemical","PCP"),("Chemical","THC9")}
keep=set(core_nodes)
for n in list(core_nodes):
    if n in G: keep.update(nx.descendants(G,n))
Gv=G.subgraph(keep).copy()
layers={"Chemical":0,"CTD chemical":0,"ChEMBL target":1,"Protein":2,"Gene":3,"Pathway":4,"Disease":4}
by_layer={i:[] for i in range(5)}
for node,d in Gv.nodes(data=True): by_layer[layers.get(d["node_type"],4)].append(node)
pos={}
for x,nodes in by_layer.items():
    nodes=sorted(nodes,key=lambda n:(Gv.nodes[n]["node_type"],Gv.nodes[n]["label"]))
    for i,node in enumerate(nodes): pos[node]=(x*7,-i*1.55+(len(nodes)-1)*.775)
node_colors={"Chemical":"#3269a8","CTD chemical":"#78a6d0","ChEMBL target":"#e39b36","Protein":"#8064a2","Gene":"#4c9a68","Pathway":"#85b878","Disease":"#c66b69"}
target_type_map=targets.set_index("target_chembl_id").target_type.astype(str).to_dict()
def node_caption(n):
    d=Gv.nodes[n]; typ=d["node_type"]; ident=d["identifier"]; label=d["label"]
    if typ=="Chemical": return f"{label}\n[{ident}]"
    if typ=="CTD chemical": return f"{textwrap.fill(label,width=22)}\n[{ident}]"
    if typ=="ChEMBL target":
        ttype=target_type_map.get(ident,"")
        marker=" [complex/family]" if "COMPLEX" in ttype or "FAMILY" in ttype or "GROUP" in ttype else ""
        return f"{textwrap.fill(label,width=22)}{marker}\n[{ident}]"
    if typ=="Protein":
        protein_label = "Protein name unavailable" if label.strip()==ident else textwrap.fill(label,width=22)
        return f"{protein_label}\nUniProt: {ident}"
    if typ=="Pathway": return f"{textwrap.fill(label,width=22)}\nReactome: {ident}"
    if typ=="Gene": return f"{label}\n[{ident}]"
    return f"{textwrap.fill(label,width=22)}\n[{ident}]"
labels={n:node_caption(n) for n in Gv.nodes}
fig,ax=plt.subplots(figsize=(34,max(18,len(max(by_layer.values(),key=len))*1.15)))
for typ,color in node_colors.items():
    ns=[n for n,d in Gv.nodes(data=True) if d["node_type"]==typ]
    if ns: nx.draw_networkx_nodes(Gv,pos,nodelist=ns,node_color=color,node_size=420,alpha=.96,ax=ax,edgecolors="#333333",linewidths=.45)
for u,v,key,d in Gv.edges(keys=True,data=True):
    ec=d["evidence_class"]
    context=str(d.get("species_context",""))
    if ec.startswith("Direct assay"):
        color="#3269a8" if "Homo sapiens" in context else ("#d17a00" if "Mus musculus" in context or "Rattus norvegicus" in context else "#6d6d6d"); style="solid"
    elif "pathway" in ec.lower(): color="#4c9a68"; style="dashed"
    elif "association" in ec.lower() or "curated relation" in ec.lower(): color="#9b59a2"; style="dashdot"
    else: color="#777777"; style="dotted"
    nx.draw_networkx_edges(Gv,pos,edgelist=[(u,v)],edge_color=color,style=style,arrows=True,arrowsize=8,width=.65,connectionstyle=f"arc3,rad={0.035*(key+1):.3f}",min_source_margin=8,min_target_margin=8,ax=ax)
nx.draw_networkx_labels(Gv,pos,labels=labels,font_size=5.6,ax=ax,
                        bbox={"facecolor":"white","edgecolor":"none","alpha":.83,"pad":1.5})
ax.set_title("Identifier-resolved evidence network for the PCP-to-THC case",pad=18)
ax.text(.5,-.035,"Chemical-to-target edges are assay records; downstream links are cross-references, pathway membership or curated associations. No AOP edge or causal chain is inferred.",ha="center",transform=ax.transAxes,fontsize=8)
ax.axis("off")
handles=[plt.Line2D([0],[0],marker="o",color="w",markerfacecolor=c,label=t,markersize=9) for t,c in node_colors.items() if any(d["node_type"]==t for _,d in Gv.nodes(data=True))]
node_legend=ax.legend(handles=handles,loc="upper left",bbox_to_anchor=(0,1),ncol=2,frameon=True,fontsize=8,title="Node type")
ax.add_artist(node_legend)
edge_handles=[plt.Line2D([0,1],[0,0],color="#3269a8",lw=1.8,label="Human ChEMBL assay"),
              plt.Line2D([0,1],[0,0],color="#d17a00",lw=1.8,label="Rodent ChEMBL assay"),
              plt.Line2D([0,1],[0,0],color="#777777",lw=1.8,ls=":",label="Identifier cross-reference"),
              plt.Line2D([0,1],[0,0],color="#4c9a68",lw=1.8,ls="--",label="Reactome pathway membership"),
              plt.Line2D([0,1],[0,0],color="#9b59a2",lw=1.8,ls="-.",label="Curated disease/gene association")]
ax.legend(handles=edge_handles,loc="lower left",bbox_to_anchor=(0,-.10),frameon=True,fontsize=8,title="Evidence class / species")
fig.subplots_adjust(left=.03,right=.98,top=.94,bottom=.12)
ax.set_aspect("auto")
save_figure(fig,"step05_integrated_identifier_network")

# Figure 7: AOP scope versus the observed case; no direct Event/KER match inferred.
aop_plot=aop_fit.sort_values("aop_id").copy()
aop_display={12:"Developmental; chronic NMDAR antagonism; aging outcome", 13:"Developmental; chronic NMDAR antagonism; synaptogenesis window", 48:"Adult; sustained glutamate-receptor/NMDAR overactivation"}
aop_plot["exposure_and_stage_note"]=aop_plot.aop_id.map(aop_display)
fig,ax=plt.subplots(figsize=(14,6.5)); ax.axis("off")
display=aop_plot[["aop_id","exposure_and_stage_note","reason","chemical_link_status","event_level_match"]].copy()
display.columns=["AOP","Applicability conditions","Observed case context / mismatch","Case link","Event/KER evidence"]
display["Observed case context / mismatch"]="Single neonatal PCP exposure followed by sub-acute early-adult THC; not chronic co-exposure."
display["Applicability conditions"]=display["Applicability conditions"].map(lambda x:textwrap.fill(str(x),width=30))
display["Observed case context / mismatch"]=display["Observed case context / mismatch"].map(lambda x:textwrap.fill(str(x),width=38))
display["Event/KER evidence"]="No official event/KER assigned"
write(display,"step05_aop_report_table.csv")
fig,ax=plt.subplots(figsize=(14,6.5)); ax.axis("off")
tbl=ax.table(cellText=display.values,colLabels=display.columns,loc="center",cellLoc="left",colWidths=[.06,.27,.36,.11,.20])
tbl.auto_set_font_size(False); tbl.set_fontsize(7); tbl.scale(1,4.2)
for cell in tbl.get_celld().values(): cell.get_text().set_wrap(True)
for (r,c),cell in tbl.get_celld().items():
    if r==0: cell.set_facecolor("#dce8f4"); cell.set_text_props(weight="bold")
    elif r%2: cell.set_facecolor("#f5f7fa")
ax.set_title("Applicability of AOP 12, 13 and 48 to the PCP-to-THC study context",pad=20)
save_figure(fig,"step05_aop_context_fit")

# Machine-readable run manifest for traceability.
manifest = {
    "analysis": "STEP 05 integrated biological data analysis",
    "api_calls": 0,
    "input_files": ["chemical_master.csv", "target_selection_audit.csv", "chembl_activities.csv", "chembl_target_metadata.csv", "chembl_assays.csv", "chembl_molecules.csv",
                    "chemical_entities.csv", "uniprot_proteins.csv", "ctd_chemical_gene_interactions.csv", "ctd_chemical_disease.csv",
                    "reactome_pathways.csv", "database_linkage_edges.csv", "literature_case_appraisal.csv", "pubmed_records.csv",
                    "aop_case_applicability.csv", "aop_scope_notes.csv", "pharmacogenomics_evidence.csv", "opentargets_target_disease_associations.csv"],
    "activity_rows": int(len(activities)), "target_ids": int(activities.target_chembl_id.nunique()),
    "detailed_assay_ids": int(assays.assay_chembl_id.nunique()),
    "activity_rows_with_joined_assay_organism": int(act.assay_organism.notna().sum()),
    "core_species_activity_rows": int(len(core)),
    "integrated_network_node_count": int(len(gnodes)), "integrated_network_edge_count": int(len(gedges)),
    "cas_and_full_inchikey_ctd_bridges": int(gedges.relationship.eq("CAS + full InChIKey crosswalk").sum()),
    "psychiatric_evidence_summary_rows": int(len(psy_table)),
    "clinpgx_normalized_annotations": 0,
    "aop_case_rows_without_asserted_chemical_chain": int(aop_fit.chemical_link_status.eq("NOT_ASSERTED").sum()),
    "core_report_figure_count": 6, "supplementary_ctd_screen_figure_count": 1,
    "note": "Counts are source coverage only. No toxicity ranking, mixture-risk score, synergy inference, or causal AOP join."
}
(PROC_OUT / "analysis_summary.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
print(json.dumps(manifest, indent=2))
