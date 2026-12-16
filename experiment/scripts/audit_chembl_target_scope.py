"""Create target type/species summaries and a question-scoped audit for STEP 04-3."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
P = ROOT / "data/processed/step04_3"
T = ROOT / "experiment/tables"

meta = pd.read_csv(P / "chembl_target_metadata.csv", dtype=str).fillna("")
act = pd.read_csv(P / "chembl_activities.csv", dtype=str).fillna("")
prior = pd.read_csv(P / "chembl_target_components.csv", dtype=str).fillna("")
uni = pd.read_csv(P / "uniprot_proteins.csv", dtype=str).fillna("")
prior_targets = set(prior.target_chembl_id)
prior_accessions = set(prior.uniprot_accession) - {""}
uniprot_accessions = set(uni.accession) - {""}
assert len(meta) == 254 and meta.target_chembl_id.nunique() == 254

# Normalize tax IDs as integer strings, avoiding pandas float suffixes.
def taxid(value):
    try:
        return str(int(float(value))) if value else ""
    except (ValueError, TypeError):
        return str(value)
meta["taxonomy_id"] = meta.taxonomy_id.map(taxid)
meta.to_csv(P / "chembl_target_metadata.csv", index=False, encoding="utf-8-sig")

meta["target_type_group"] = meta.target_type.where(meta.target_type.ne(""), "TYPE_NOT_RETURNED")
meta["organism_group"] = meta.organism.where(meta.organism.ne(""), "ORGANISM_NOT_RETURNED")
meta["taxonomy_group"] = meta.taxonomy_id.where(meta.taxonomy_id.ne(""), "TAXONOMY_NOT_RETURNED")
cross = (meta.groupby(["target_type_group", "organism_group", "taxonomy_group", "query_status", "component_status"], dropna=False)
         .agg(target_count=("target_chembl_id", "nunique"), target_ids=("target_chembl_id", lambda s: ";".join(sorted(s)))).reset_index())
type_total = (meta.groupby("target_type_group", dropna=False)
              .agg(target_count=("target_chembl_id", "nunique"), target_ids=("target_chembl_id", lambda s: ";".join(sorted(s)))).reset_index())
type_total["organism_group"] = "ALL_SPECIES"
type_total["taxonomy_group"] = "ALL_TAXA"
type_total["query_status"] = "ALL"
type_total["component_status"] = "ALL"
species_total = (meta.groupby(["organism_group", "taxonomy_group"], dropna=False)
                .agg(target_count=("target_chembl_id", "nunique"), target_ids=("target_chembl_id", lambda s: ";".join(sorted(s)))).reset_index())
species_total["target_type_group"] = "ALL_TYPES"
species_total["query_status"] = "ALL"
species_total["component_status"] = "ALL"
pd.concat([type_total[cross.columns], species_total[cross.columns], cross], ignore_index=True).to_csv(
    T / "chembl_target_type_summary.csv", index=False, encoding="utf-8-sig")

activity_counts = act.groupby("target_chembl_id").size().to_dict()
entity_counts = act.groupby("target_chembl_id").entity_id.agg(lambda s: ";".join(sorted(set(s)))).to_dict()
pcp_nmda = meta.target_name.str.contains(r"NMDA|N-methyl-D-aspartate", case=False, regex=True, na=False)
thc_mouse_cannabinoid = (meta.organism.eq("Mus musculus") &
                         meta.target_name.str.contains(r"cannabinoid receptor [12]", case=False, regex=True, na=False))
rows=[]
for x in meta.to_dict("records"):
    tid=x["target_chembl_id"]
    accs=set(x["uniprot_accessions"].split(";"))-{""}
    is_prior=tid in prior_targets
    if is_prior:
        if tid in {"CHEMBL218", "CHEMBL253"}:
            status="INCLUDE_EXISTING_CONTEXT_ANCHOR"; role="Δ9-THC pharmacology context"
            reason="Human SINGLE PROTEIN with exact ChEMBL component accession matching the saved UniProt record; cannabinoid receptor target and direct ChEMBL activities for THC9."
        elif tid in {"CHEMBL228", "CHEMBL238"}:
            status="INCLUDE_EXISTING_COMPARATOR_ANCHOR"; role="Cocaine pharmacology context only"
            reason="Human SINGLE PROTEIN with exact ChEMBL-to-UniProt accession match and cocaine activity records; not evidence for the cocaine–ethanol PK interaction."
        else:
            status="INCLUDE_EXISTING_AUXILIARY_ANCHOR"; role="Methadone pharmacology context"
            reason="Human SINGLE PROTEIN with exact ChEMBL-to-UniProt accession match and methadone activity records; does not replace CYP2B6 as the PGx metabolism target."
    elif tid == "CHEMBL4729":
        status="PRIORITY_CANDIDATE_STEP05_PGX"; role="Methadone metabolism / PGx"
        reason="Human CYP2B6 SINGLE PROTEIN; has methadone assay records and accession P20813. Highly relevant to the approved auxiliary PGx question; UniProt/Reactome detail is deferred to STEP 05 scope review."
    elif bool(pcp_nmda.loc[meta.index[meta.target_chembl_id.eq(tid)][0]]) and "PCP" in entity_counts.get(tid, "").split(";"):
        status="PRIORITY_CANDIDATE_STEP05_CORE_MECHANISM"; role="PCP / NMDA antagonist mechanism"
        reason="ChEMBL target name identifies an NMDA receptor and PCP assay records are present. Keep target type, species, and multi-subunit status explicit; this supports target-level plausibility, not the full AOP."
    elif bool(thc_mouse_cannabinoid.loc[meta.index[meta.target_chembl_id.eq(tid)][0]]) and "THC9" in entity_counts.get(tid, "").split(";"):
        status="PRIORITY_CANDIDATE_STEP05_SPECIES_MATCH"; role="Mouse Δ9-THC pharmacology context"
        reason="Mouse cannabinoid SINGLE PROTEIN with THC9 activity records; species better matches the mouse PCP→THC paper, but assay conditions do not establish study-level causality."
    elif x["target_type"] in {"ORGANISM", "CELL-LINE", "TISSUE", "PHENOTYPE", "NO TARGET", "NON-MOLECULAR", "NUCLEIC-ACID", "ADMET", "MACROMOLECULE"}:
        status="EXCLUDE_FROM_PROTEIN_NETWORK_ONLY"; role="Retain as activity context"
        reason=f"ChEMBL target type {x['target_type']} is not a single, accession-resolved protein suitable for direct UniProt/Reactome protein-network mapping; retain the source activity record and context."
    elif x["target_type"] in {"PROTEIN COMPLEX", "PROTEIN COMPLEX GROUP", "PROTEIN FAMILY", "SELECTIVITY GROUP"}:
        status="HOLD_AMBIGUOUS_COMPONENT_SET"; role="Potential multi-protein mechanism"
        reason="Component set contains multiple proteins or a grouped target; do not treat every component as a direct chemical target without assay-level evidence and species-matched interpretation."
    elif x["target_type"] in {"UNKNOWN", "UNCHECKED"} or not accs:
        status="HOLD_INCOMPLETE_TARGET_IDENTITY"; role="Unresolved"
        reason="Target type/component identity is incomplete or no accession was provided; do not infer a protein mapping from the display name."
    else:
        status="HOLD_RELEVANCE_OR_SPECIES_REVIEW"; role="Unselected protein target"
        reason="A protein component is available, but it is not among the approved case-specific anchors and its relevance/species context has not been established for AO341/AO352."
    rows.append({"target_chembl_id":tid,"target_name":x["target_name"],"target_type":x["target_type"],
        "organism":x["organism"],"taxonomy_id":x["taxonomy_id"],"target_components":x["target_components"],
        "uniprot_accessions":x["uniprot_accessions"],"activity_record_count":activity_counts.get(tid,0),
        "chemical_entities_with_activity":entity_counts.get(tid,""),"previously_mapped_target":is_prior,
        "prior_component_accession_exact_match":bool(accs and accs.issubset(prior_accessions),),
        "all_prior_five_accessions_in_uniprot_table":bool(is_prior and accs.issubset(uniprot_accessions)),
        "selection_status":status,"research_role":role,"selection_reason":reason,
        "interpretation_limit":"Target selection is for traceable mechanism/context analysis, not toxicity ranking, hazard ranking, or mixture-risk prediction."})

audit=pd.DataFrame(rows)
audit.to_csv(T / "target_selection_audit.csv", index=False, encoding="utf-8-sig")
print("Target rows",len(audit),"types",meta.target_type.value_counts().to_dict())
print("Selection statuses",audit.selection_status.value_counts().to_dict())
print("Prior target/accession sets identical",prior_targets==set(audit.loc[audit.previously_mapped_target,"target_chembl_id"]),
      prior_accessions==uniprot_accessions)
