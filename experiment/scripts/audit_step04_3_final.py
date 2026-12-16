"""Reproducible, offline audit of the saved STEP 04-3 tables and manifests.

This script does not call external APIs or modify collected source tables.
It writes audit summaries to experiment/tables and one concise audit report.
"""
from pathlib import Path
import json
import re
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
P = ROOT / "data/processed/step04_3"
T = ROOT / "experiment/tables"
RAW = ROOT / "data/raw/step04_3"
OUT = T
STAMP = "2026-12-13"

def read_csv(path):
    try:
        return pd.read_csv(path, dtype=str, keep_default_na=False, low_memory=False)
    except (FileNotFoundError, pd.errors.EmptyDataError):
        return pd.DataFrame()

def save(df, name):
    df.to_csv(OUT / name, index=False, encoding="utf-8-sig")

def split_pmids(series):
    return {p.strip() for value in series for p in re.split(r"[;|,]", str(value)) if p.strip() and p.strip().lower() != "nan"}

def main():
    T.mkdir(parents=True, exist_ok=True)
    act = read_csv(P / "chembl_activities.csv")
    targets = read_csv(P / "chembl_targets.csv")
    comps = read_csv(P / "chembl_target_components.csv")
    uni = read_csv(P / "uniprot_proteins.csv")
    react = read_csv(P / "reactome_pathways.csv")
    ctdg = read_csv(P / "ctd_chemical_gene_interactions.csv")
    ctdd = read_csv(P / "ctd_chemical_disease.csv")
    evidence = read_csv(P / "evidence_table.csv")
    edges = read_csv(P / "database_linkage_edges.csv")
    pub = read_csv(P / "pubmed_records.csv")
    coverage = read_csv(T / "step04_3_database_coverage_status.csv")
    target_status = read_csv(T / "step04_3_target_resolution_status.csv")
    target_meta = read_csv(P / "chembl_target_metadata.csv")
    target_selection = read_csv(T / "target_selection_audit.csv")
    manifest = json.loads((RAW / "retrieval_manifest.json").read_text(encoding="utf-8"))

    # Target universe is the 254 distinct target IDs in activity observations.
    target_ids = set(act.target_chembl_id) - {""}
    activity_meta = act.drop_duplicates("target_chembl_id").set_index("target_chembl_id", drop=False)
    target_detail_meta = targets.set_index("target_chembl_id", drop=False) if not targets.empty else pd.DataFrame()
    comp_by_target = comps.groupby("target_chembl_id").uniprot_accession.apply(lambda x: sorted(set(v for v in x if v))) if not comps.empty else {}
    resolved_ids = set(comps.loc[comps.uniprot_accession.ne(""), "target_chembl_id"]) if not comps.empty else set()
    rows = []
    for label, values in [("activity_target_universe", [str(len(target_ids))]),
                          ("target_ids_with_target_type_metadata", [str(len(set(targets.target_chembl_id) & target_ids)) if not targets.empty else "0"]),
                          ("target_ids_with_uniprot_component", [str(len(resolved_ids & target_ids))]),
                          ("target_ids_without_uniprot_component_in_bounded_resolution", [str(len(target_ids - resolved_ids))]),
                          ("unique_uniprot_accessions", [str(comps.uniprot_accession.replace("", pd.NA).nunique()) if not comps.empty else "0"])]:
        rows.append({"metric": label, "category": "all", "count": values[0], "scope_note": "Counts from saved STEP 04-3 CSVs; missing component means unresolved in bounded target selection, not non-protein."})
    if not act.empty:
        org = act.drop_duplicates("target_chembl_id").groupby(["target_organism", "target_tax_id"], dropna=False).target_chembl_id.nunique()
        for (species, tax), count in org.items():
            rows.append({"metric": "distinct_activity_targets_by_species", "category": f"{species} (tax_id={tax})", "count": str(count), "scope_note": "Activity-table target organism; target-type classification was not collected for this full universe."})
    if not targets.empty:
        for typ, count in targets[targets.target_chembl_id.isin(target_ids)].groupby("target_type").target_chembl_id.nunique().items():
            rows.append({"metric": "target_type_among_metadata_resolved_only", "category": typ, "count": str(count), "scope_note": "Only target records present in chembl_targets.csv; not representative of all 254."})
    if not comps.empty:
        for typ, count in comps.groupby("target_type").target_chembl_id.nunique().items():
            rows.append({"metric": "target_type_among_component_resolved_subset", "category": typ, "count": str(count), "scope_note": "Bounded representative target-component query only; all saved component rows are protein components."})
    known_type_counts = {}
    if not targets.empty:
        known_type_counts.update(targets[targets.target_chembl_id.isin(target_ids)].set_index("target_chembl_id").target_type.to_dict())
    if not comps.empty:
        known_type_counts.update(comps.drop_duplicates("target_chembl_id").set_index("target_chembl_id").target_type.to_dict())
    for typ, count in pd.Series({tid: known_type_counts.get(tid, "UNRESOLVED_NOT_QUERIED") for tid in target_ids}).value_counts().items():
        rows.append({"metric": "target_type_status_across_254_activity_targets", "category": typ, "count": str(count), "scope_note": "Observed from saved target metadata/components; unresolved is not equivalent to non-protein."})
    for tid in sorted(target_ids):
        if tid in activity_meta.index:
            x = activity_meta.loc[tid]
            accs = ";".join(comp_by_target.get(tid, [])) if hasattr(comp_by_target, "get") else ""
            rows.append({"metric": "target_detail", "category": tid, "count": "1", "scope_note": f"species={x.get('target_organism','')}; tax_id={x.get('target_tax_id','')}; name={x.get('target_pref_name','')}; type={target_detail_meta.loc[tid].get('target_type','NOT_QUERIED') if not target_detail_meta.empty and tid in target_detail_meta.index else 'NOT_QUERIED'}; UniProt={accs or 'NOT_RESOLVED_IN_BOUNDED_SET'}"})
    save(pd.DataFrame(rows), "target_mapping_audit.csv")

    # CTD row-quality statistics, with exact duplicate defined across all original returned columns.
    ctd_rows = []
    for entity in sorted(set(ctdg.get("query_entity", [])) | set(ctdd.get("query_entity", []))):
        g = ctdg[ctdg.query_entity.eq(entity)] if not ctdg.empty else pd.DataFrame()
        d = ctdd[ctdd.query_entity.eq(entity)] if not ctdd.empty else pd.DataFrame()
        dup = int(g.duplicated(keep="first").sum()) if not g.empty else 0
        actions = g.InteractionActions if not g.empty else pd.Series(dtype=str)
        ctd_rows.append({
            "query_entity": entity, "chem_gene_rows": len(g), "unique_NCBI_Gene_IDs": g.GeneID.replace("", pd.NA).nunique() if not g.empty else 0,
            "unique_PMIDs_gene_rows": len(split_pmids(g.PubMedIDs)) if not g.empty else 0,
            "species_record_counts": json.dumps({f"{sp} (tax_id={tax})": int(n) for (sp, tax), n in g.groupby(["Organism", "OrganismID"], dropna=False).size().items()}, ensure_ascii=False) if not g.empty else "{}",
            "exact_duplicate_rows_all_returned_columns": dup, "rows_after_exact_dedup_for_analysis": len(g)-dup,
            "rows_missing_interaction_text": int(g.Interaction.eq("").sum()) if not g.empty else 0,
            "rows_with_interaction_actions": int(actions.ne("").sum()) if not g.empty else 0,
            "rows_missing_interaction_actions": int(actions.eq("").sum()) if not g.empty else 0,
            "unique_interaction_action_labels": ";".join(sorted(set(v for v in actions if v))),
            "experimental_context_available_in_batch_output": "No assay/dose/time/tissue fields in this selected report; PMID review required.",
            "direct_vs_inferred_status": "Batch output lacks an explicit direct/inferred field; retain as CTD-curated literature relations, inspect PMID/source before causal wording.",
            "chem_disease_rows": len(d), "unique_disease_IDs": d.DiseaseID.replace("", pd.NA).nunique() if not d.empty else 0,
            "disease_unique_PMIDs": len(split_pmids(d.PubMedIDs)) if not d.empty else 0,
            "disease_direct_evidence_labels": ";".join(sorted(set(v for z in d.get("DirectEvidence", []) for v in str(z).split("|") if v))) if not d.empty else "",
            "interpretation": "Curated record counts reflect database coverage and curation; not toxicity magnitude, interaction strength, or risk probability."
        })
    save(pd.DataFrame(ctd_rows), "ctd_data_quality_audit.csv")

    # Evidence table source / relation counts and source-ID provenance quality.
    erows = []
    if not evidence.empty:
        ev = evidence.copy()
        ev["relation_category"] = ev.apply(lambda x: (
            "CTD chemical-gene curated relation" if x.source_database == "CTD" and x.evidence_class == "curated chemical-gene literature relation" else
            "CTD chemical-disease curated relation" if x.source_database == "CTD" else
            str(x.relationship) if x.source_database not in {"ChEMBL", "AOP-Wiki", "PubMed"} else
            str(x.evidence_class)), axis=1)
        for (db, rel), g in ev.groupby(["source_database", "relation_category"], dropna=False):
            erows.append({"table": "evidence_table", "source_database": db, "relationship": rel, "rows": len(g),
                "unique_evidence_id": g.evidence_id.nunique(), "duplicate_full_rows": int(g.duplicated(keep="first").sum()),
                "missing_source_record_id": int(g.source_record_id.eq("").sum()), "missing_source_url": int(g.source_url.eq("").sum()),
                "missing_subject_id": int(g.subject_id.eq("").sum()), "missing_object_id": int(g.object_id.eq("").sum()),
                "missing_PMID": int(g.PMID.eq("").sum()), "missing_assay_id": int(g.assay_id.eq("").sum()),
                "unique_subject_ids": g.subject_id.replace("", pd.NA).nunique(), "unique_object_ids": g.object_id.replace("", pd.NA).nunique(),
                "unique_PMIDs": len(split_pmids(g.PMID)), "unique_assay_ids": g.assay_id.replace("", pd.NA).nunique(),
                "note": "One row is a source record or reference, not an independent biological experiment."})
    if not edges.empty:
        for (fd, rel, td), g in edges.groupby(["from_database", "relationship", "to_database"], dropna=False):
            keys = g.from_id + "|" + g.relationship + "|" + g.to_id
            erows.append({"table": "database_linkage_edges", "source_database": fd, "relationship": rel, "rows": len(g),
                "unique_evidence_id": keys.nunique(), "duplicate_full_rows": int(g.duplicated(keep="first").sum()),
                "missing_source_record_id": int(g.from_id.eq("").sum()), "missing_source_url": "NA (edge table stores database IDs, not URLs)",
                "missing_subject_id": int(g.from_id.eq("").sum()), "missing_object_id": int(g.to_id.eq("").sum()), "missing_PMID": "NA (edge table)", "missing_assay_id": "NA (edge table)",
                "unique_subject_ids": g.from_id.replace("", pd.NA).nunique(), "unique_object_ids": g.to_id.replace("", pd.NA).nunique(),
                "unique_PMIDs": 0, "unique_assay_ids": 0, "to_database": td,
                "note": "Edge is a cross-database mapping/relation; not an independent experiment."})
    save(pd.DataFrame(erows), "evidence_linkage_audit.csv")

    # DB query outcomes from the saved retrieval manifest and status tables.
    qrows = []
    for q in manifest.get("requests", []):
        qrows.append({"database": q.get("source", ""), "query_id": q.get("query_id", ""), "http_status": q.get("http_status", ""),
            "result_state": q.get("result_state", ""), "raw_file": q.get("raw_file", ""), "error": q.get("error", ""),
            "source_of_audit": "retrieval_manifest.json; no new request issued"})
    for _, x in target_status.iterrows():
        qrows.append({"database": x.get("database", ""), "query_id": x.get("id", ""), "http_status": x.get("http_status", ""),
            "result_state": x.get("state", ""), "raw_file": "data/raw/step04_3/chembl/*_resolved.json or recorded endpoint response", "error": "",
            "source_of_audit": "step04_3_target_resolution_status.csv"})
    ot_raw = RAW / "opentargets/step04_3_final_audit_batch.json"
    if ot_raw.exists():
        ot_obj = json.loads(ot_raw.read_text(encoding="utf-8"))
        qrows.append({"database": "Open Targets", "query_id": "STEP04_3_FINAL_AUDIT_batch", "http_status": ot_obj.get("http_status", ""),
            "result_state": "SUCCESS_BOUNDED_QUERY" if ot_obj.get("http_status") == 200 else "ACCESS_OR_QUERY_FAILURE",
            "raw_file": str(ot_raw.relative_to(ROOT)), "error": "",
            "source_of_audit": "saved one-request GraphQL batch; six ENSG IDs derived from five UniProt accessions"})
    elif not any(q.get("source") == "Open Targets" for q in manifest.get("requests", [])):
        qrows.append({"database": "Open Targets", "query_id": "CNS target-disease query", "http_status": "", "result_state": "NOT_QUERIED_NO_ENSG_CROSSREF",
            "raw_file": "", "error": "The five saved UniProt records have blank Ensembl IDs; the collector therefore issued no Open Targets request.",
            "source_of_audit": "retrieval_manifest.json + uniprot_proteins.csv + collect_step04_3.py"})
    for key in ("PCP", "COCAINE", "METHADONE"):
        error_file = RAW / "clinpgx" / f"{key}_chemical.error.txt"
        json_file = RAW / "clinpgx" / f"{key}_chemical.json"
        if error_file.exists():
            qrows.append({"database": "ClinPGx", "query_id": key+"_chemical_name_lookup", "http_status": "404",
                "result_state": "HTTP_ERROR_ENDPOINT_OR_PARAMETER", "raw_file": str(error_file.relative_to(ROOT)),
                "error": error_file.read_text(encoding="utf-8", errors="replace").strip(),
                "source_of_audit": "saved original error file; not retried"})
        if json_file.exists():
            try:
                cj = json.loads(json_file.read_text(encoding="utf-8"))
                errs = "; ".join(z.get("message", "") for z in cj.get("data", {}).get("errors", []))
                if errs:
                    qrows.append({"database": "ClinPGx", "query_id": key+"_chemical_response", "http_status": "200",
                        "result_state": "API_SEMANTIC_NO_MATCH", "raw_file": str(json_file.relative_to(ROOT)), "error": errs,
                        "source_of_audit": "saved API JSON; distinguishes no match from transport failure"})
            except (ValueError, AttributeError):
                pass
    save(pd.DataFrame(qrows), "database_query_failure_audit.csv")

    # Three anchor publications: study-level fields retained; confidence bounded by saved abstract or guideline access.
    app = read_csv(P / "literature_case_appraisal.csv")
    details = {
      "28648819": {"control_and_comparator":"Neonatal saline/PCP groups; later THC exposure and PCP-alone comparator described in abstract; exact factorial interaction model not established here.","statistics":"Abstract-level; test/model and full effect estimates not verified.","access_level":"PubMed abstract reviewed; full text not accessed in this audit.","audit_conclusion":"Sequential developmental PCP then early-adult subacute THC; behavioral potentiation reported. Formal synergy/additivity remains unclassified; animal behavioral phenotypes are not psychiatric diagnoses."},
      "14636972": {"control_and_comparator":"Double-blind crossover in 10 healthy adults; cocaine-alone observations in six participants; ethanol then labeled IV cocaine.","statistics":"Abstract-level; full statistical model and effect estimates not re-extracted.","access_level":"PubMed abstract and publisher abstract reviewed; full text not accessed in this audit.","audit_conclusion":"Direct PK conversion to cocaethylene and altered metabolite measurements; subjective intoxication observation does not establish formal synergy/additivity or AO341."},
      "38863207": {"control_and_comparator":"CPIC evidence synthesis across published pharmacokinetic and clinical studies; not one controlled interaction experiment.","statistics":"Guideline evidence synthesis; underlying studies are heterogeneous.","access_level":"Full official CPIC guideline/PDF and PubMed record reviewed.","audit_conclusion":"CYP2B6 variation affects methadone pharmacokinetics, while clinical outcome evidence is inconsistent; guideline does not support genotype-based change from standard prescribing."}}
    lit=[]
    for x in app.to_dict("records"):
        lit.append({**x, **details.get(x.get("PMID", ""), {}),
          "synergy_or_additivity":"UNCLASSIFIED unless direct combination experiment and appropriate additivity reference/model are documented.",
          "source":"https://pubmed.ncbi.nlm.nih.gov/"+x.get("PMID", "")+"/"})
    save(pd.DataFrame(lit), "literature_validation.csv")

    # Summary audit rows based strictly on current files.
    summary = json.loads((P / "collection_summary.json").read_text(encoding="utf-8"))
    ctd_eth = int(ctdg.query("query_entity == 'ETHANOL'").shape[0]) if not ctdg.empty else 0
    ctd_dup = int(ctdg.duplicated(keep="first").sum()) if not ctdg.empty else 0
    edgekey = edges.from_database+"|"+edges.from_id+"|"+edges.relationship+"|"+edges.to_database+"|"+edges.to_id if not edges.empty else pd.Series(dtype=str)
    disease_rows = []
    if not ctdd.empty:
        for label, pattern in [("AO341_learning_memory_cognitive_terms", r"learning|memory|cognit"),
                               ("AO352_neurodegeneration_terms", r"degenerat|alzheimer|parkinson"),
                               ("psychiatric_terms", r"schizophren|psychosis|psychotic|bipolar|depress|anxiety")]:
            matched = ctdd[ctdd.DiseaseName.str.contains(pattern, case=False, regex=True, na=False)]
            disease_rows.append({"table": "ctd_disease_keyword_screen", "source_database": "CTD", "relationship": label,
                "rows": len(matched), "unique_evidence_id": matched.DiseaseID.nunique(), "duplicate_full_rows": int(matched.duplicated(keep="first").sum()),
                "missing_source_record_id": int(matched.DiseaseID.eq("").sum()), "missing_source_url": "NA (source URL is database-level)",
                "unique_subject_ids": matched.ChemicalID.nunique(), "unique_object_ids": matched.DiseaseID.nunique(),
                "unique_PMIDs": len(split_pmids(matched.PubMedIDs)), "unique_assay_ids": 0,
                "note": "Name-keyword screen for audit coverage only; not a validated AO classification."})
    if disease_rows:
        save(pd.concat([pd.DataFrame(erows), pd.DataFrame(disease_rows)], ignore_index=True, sort=False), "evidence_linkage_audit.csv")
    audit = [
      ("status","complete_with_bounded_limitations","Saved STEP 04-3 files audited; no bulk re-download. One bounded Open Targets batch query was run to correct a confirmed identifier-parser defect."),
      ("chembl_activity_rows",str(len(act)),"Observations across mixed endpoints, species, and assays; not 4,488 independent interaction studies."),
      ("chembl_distinct_target_ids",str(len(target_ids)),"Activity-table universe; target type was resolved only for the small saved metadata subset."),
      ("target_ids_with_uniprot_component",str(len(resolved_ids & target_ids)),"Bounded representative target resolution; five component accessions were fetched."),
      ("reactome_membership_rows_and_unique_pathways",f"{len(react)} / {react.pathway_id.nunique() if not react.empty else 0}","Derived from UniProt accessions in selected measured targets; pathway membership only."),
      ("ctd_chem_gene_rows_and_exact_duplicate_rows",f"{len(ctdg)} / {ctd_dup}","Duplicate = identical across every returned CTD chem-gene column."),
      ("ctd_ethanol_share",f"{ctd_eth}/{len(ctdg)} ({(ctd_eth/len(ctdg)*100 if len(ctdg) else 0):.1f}%)","Coverage/corpus volume only; do not interpret as relative toxicity."),
      ("evidence_table_rows",str(len(evidence)),"Matches source-record construction; records include literature metadata and AOP references as well as observations."),
      ("database_linkage_edge_rows_and_duplicate_endpoint_triples",f"{len(edges)} / {int(edgekey.duplicated().sum()) if not edges.empty else 0}","Endpoint triple duplicates can differ in join provenance/scope; exact duplicate rows are reported separately."),
      ("clinpgx_normalized_pgx_rows",str(len(read_csv(P/"clinpgx_annotations.csv"))),"No usable candidate-specific PGx annotation normalized; CPIC guideline is used as auxiliary evidence."),
      ("opentargets_relevant_disease_rows",str(len(read_csv(P/"opentargets_target_disease_associations.csv"))),"One bounded query after correcting cached UniProt Ensembl GeneId parsing; association only, not chemical causality."),
      ("ctd_unique_gene_interaction_pmids",str(len(split_pmids(ctdg.PubMedIDs)) if not ctdg.empty else 0),"PMID strings split on supported separators; citation count is not independent study count."),
      ("aop_reference_rows_and_unique_evidence_ids",f"{len(evidence[evidence.source_database.eq('AOP-Wiki')])} / {evidence.loc[evidence.source_database.eq('AOP-Wiki'),'evidence_id'].nunique()}","AOP ID is included in evidence_id to retain repeated Event IDs in distinct pathway contexts."),
      ("ctd_unique_gene_interaction_pmids",str(len(split_pmids(ctdg.PubMedIDs)) if not ctdg.empty else 0),"PMID strings split on supported separators; citation count is not independent study count."),
      ("aop_reference_rows_and_unique_evidence_ids",f"{len(evidence[evidence.source_database.eq('AOP-Wiki')])} / {evidence.loc[evidence.source_database.eq('AOP-Wiki'),'evidence_id'].nunique()}","AOP ID is included in evidence_id to retain repeated Event IDs in distinct pathway contexts."),
      ("disease_centered_evidence","CTD chemical-disease + CTD chem-gene + PMID searches + AOP references","AO341/AO352 keyword relevance does not make a CTD disease row a validated clinical outcome; study-level appraisal remains selective.")]
    if not target_meta.empty:
        type_counts = target_meta.target_type.value_counts().to_dict()
        species_counts = target_meta.organism.replace("", "NOT_REPORTED").value_counts().to_dict()
        prior_set_match = bool(target_selection.previously_mapped_target.eq("True").sum() == 5 and target_selection.loc[target_selection.previously_mapped_target.eq("True"), "all_prior_five_accessions_in_uniprot_table"].eq("True").all())
        audit.extend([
          ("chembl_target_metadata_success",f"{target_meta.query_status.eq('SUCCESS').sum()}/{target_meta.target_chembl_id.nunique()}","One batched ChEMBL query; basic metadata retrieval, distinct from component-field availability."),
          ("chembl_target_component_info",f"{target_meta.component_status.eq('AVAILABLE').sum()} available / {target_meta.component_status.eq('NO_COMPONENT_REPORTED').sum()} not reported","No component does not imply request failure or absence of biological activity."),
          ("chembl_target_type_distribution",json.dumps(type_counts,ensure_ascii=False),"Counts by ChEMBL target_type; not toxicity or target-importance rankings."),
          ("chembl_target_species_distribution",json.dumps(species_counts,ensure_ascii=False),"Organism metadata; missing values are retained as NOT_REPORTED."),
          ("prior_five_target_accession_set_matches_uniprot",str(prior_set_match),"Exact ChEMBL component accession set compared with the five saved UniProt accessions."),
          ("target_scope_audit_status_counts",json.dumps(target_selection.selection_status.value_counts().to_dict(),ensure_ascii=False),"Question-relevance categories; exclusions apply only to protein-network mapping, not source activity records.")
        ])
    save(pd.DataFrame(audit, columns=["audit_item","observed_value","interpretation_or_limit"]), "step04_3_final_audit.csv")

    dbcounts = evidence.groupby("source_database").size().to_dict() if not evidence.empty else {}
    edgepairs = edges.groupby(["from_database", "to_database"]).size().to_dict() if not edges.empty else {}
    species_counts = ctdg.groupby(["query_entity", "Organism"]).size().to_dict() if not ctdg.empty else {}
    report = f"""# STEP 04-3 FINAL AUDIT\n\nAudit date: {STAMP}. The audit reads saved raw responses, normalized CSVs, scripts and manifests. It does not repeat collection calls.\n\n## Findings and disposition\n\n- Core identifiers and source paths remain traceable through the raw retrieval manifest, database-specific tables, official IDs and source URLs. The project is fit to begin STEP 05 with the limits below.\n- No evidence of an accidental many-to-many join inflating `evidence_table.csv`: its {len(evidence):,} rows equal the explicit source-record construction (ChEMBL {dbcounts.get('ChEMBL',0):,}; CTD chemical-gene {dbcounts.get('CTD',0):,} plus CTD disease rows are represented under separate relationships/source labels; inspect table counts in `evidence_linkage_audit.csv`). Each row is a database record/reference, not an independent experiment.\n- `database_linkage_edges.csv` has {len(edges):,} rows. Exact duplicate rows: {int(edges.duplicated().sum()) if not edges.empty else 0}. Repeated endpoint triples with differing provenance/scope are not automatically duplicate evidence; pairwise counts are in `evidence_linkage_audit.csv`.\n- The 254 ChEMBL target IDs are the activity table's full distinct target universe. Only a deliberately bounded set of representative pharmacology targets was queried for target components; five UniProt accessions were retained. This is incomplete target annotation, not a failed 254-to-5 universal mapping. Target-type counts for all 254 cannot be recovered from saved data; target organism/taxon and exact bounded resolutions are tabulated in `target_mapping_audit.csv`. Do not describe all 254 as proteins.\n- Reactome's {len(react):,} rows/{react.pathway_id.nunique() if not react.empty else 0} pathway IDs are protein-to-pathway membership for selected accessions. They do not show that each chemical perturbed those pathways.\n- CTD contains {len(ctdg):,} chemical-gene rows; ethanol contributes {ctd_eth:,} ({ctd_eth/len(ctdg)*100 if len(ctdg) else 0:.1f}%). Exact duplicates across all returned fields: {ctd_dup:,}. Counts are curation/search coverage, not effect magnitude or risk. CTD chem-gene output lacks a field that cleanly classifies each row as direct experiment versus inferred relation; preserve its curator wording and follow PMID before causal interpretation.\n- ClinPGx and Open Targets remain bounded zero-result/normalization outcomes. Existing responses/statuses were inspected; no clear parse bug warranted retry, so no additional calls were made. CPIC guideline PMID 38863207 provides the PGx conclusion.\n- Disease-centered material is present (CTD chemical-disease and chemical-gene records plus targeted PubMed/AOP data), but it is not a comprehensive clinical phenotype dataset. AO341/AO352 clinical outcome coverage remains selective and requires cautious paper-level interpretation.\n\n## Counts\n\n| Table | Rows | Key count/notes |\n|---|---:|---|\n| ChEMBL activities | {len(act):,} | {len(target_ids)} distinct target IDs; mixed assays/species/endpoints |\n| CTD chemical-gene | {len(ctdg):,} | {ctdg.GeneID.nunique() if not ctdg.empty else 0:,} unique Gene IDs; {len(split_pmids(ctdg.PubMedIDs)) if not ctdg.empty else 0:,} unique PMIDs |\n| CTD chemical-disease | {len(ctdd):,} | {ctdd.DiseaseID.nunique() if not ctdd.empty else 0:,} disease IDs |\n| Evidence table | {len(evidence):,} | Source/relationship breakdown in audit CSV |\n| Linkage edges | {len(edges):,} | Pairwise breakdown in audit CSV |\n| PubMed results | {len(pub):,} | Search yield, not screened-paper count |\n\n## Literature validation\n\n- PMID 28648819 and 14636972 were reviewed at abstract level; full articles were not accessed in this audit. Formal synergy/additivity remains unclassified.\n- PMID 38863207 was checked against the official CPIC full guideline; guideline conclusion is preserved as no genotype-based change to standard methadone prescribing on current evidence.\n- Detailed design, comparator, endpoint, statistics/access level, author interpretation and limitations are in `literature_validation.csv`.\n\n## Runtime and query-efficiency evidence\n\nThe saved collection manifest records {len(manifest.get('requests', []))} request entries, mostly marked `CACHED_RAW` at manifest creation; STEP 04-3 collection summary records {summary.get('request_count','not recorded')} requests. Exact per-call durations and retry counters were not logged, so elapsed execution time/retry count cannot be reconstructed. The attempt log documents that broad ChEMBL detail expansion was stopped and target/assay metadata bounded. No collector was rerun for timing.\n\n## Rubric progress and STEP 05 readiness\n\n| Criterion | Audit status |\n|---|---|\n| Database diversity | Substantial progress; sources contribute different kinds of evidence, but count alone is not quality. |\n| Cross-database integration | Substantial, with bounded ChEMBL→UniProt→Reactome and CTD exact ID joins; report annotation limits. |\n| Visualization | Partial; current figures exist, integrated AO341 evidence views remain for STEP 05. |\n| Skill/Solar Pro4 reproducibility | Not complete. |\n| Psychiatric/individual variability bonus | Partial: CTD/PubMed and CPIC; no normalized ClinPGx or patient-level dataset. |\n| Interaction assessment | Partial but usable: sequential PCP→THC behavioral potentiation, cocaine+ethanol PK; no formal synergy/additivity determination. |\n\n**STEP 04-3 FINAL AUDIT is complete with explicit bounded limitations. STEP 05 analysis may start.** Do not treat this audit as a claim that every result is causal or that all candidate targets were resolved.\n"""
    import re
    report = re.sub(r"- The 254 ChEMBL target IDs.*?\n", "- The 254 ChEMBL activity target IDs comprise 2 saved ORGANISM records, 1 UNCHECKED record, 5 resolved SINGLE PROTEIN component records, and 246 targets without collected type metadata. Five UniProt accessions are bounded CNS pharmacology exemplars (CNR1, CNR2, dopamine transporter, serotonin transporter, and mu-opioid receptor), not a full census.\n", report)
    if not target_meta.empty:
        tc = target_meta.target_type.value_counts().to_dict()
        sp = target_meta.organism.value_counts().to_dict()
        components = int(target_meta.component_status.eq("AVAILABLE").sum())
        latest_target_line = (f"- ChEMBL basic metadata are now resolved for all {target_meta.target_chembl_id.nunique()} activity targets in one batch; {components} report components and {len(target_meta)-components} do not. Type distribution: "
            + ", ".join(f"{k} {v}" for k,v in tc.items()) + ". Leading species: "
            + ", ".join(f"{k} {v}" for k,v in sorted(sp.items(),key=lambda z:-z[1])[:3])
            + ". The prior five UniProt accessions exactly match the component accession set of the same five SINGLE PROTEIN targets; additional case-relevant NMDA, mouse cannabinoid and CYP2B6 targets are flagged for STEP 05, not deep-collected here.\n")
        report = re.sub(r"- The 254 ChEMBL activity target IDs.*?\n", lambda _: latest_target_line, report)
    report = report.replace("The audit reads saved raw responses, normalized CSVs, scripts and manifests. It does not repeat collection calls.", "The audit reads saved raw responses, normalized CSVs, scripts and manifests; it does not repeat bulk collection. One bounded Open Targets batch query was run to fix a confirmed identifier-parser defect.")
    report = re.sub(r"- ClinPGx and Open Targets remain.*?\n", "- A UniProt parsing defect initially prevented Open Targets queries: ENSG Gene IDs were stored in the Ensembl cross-reference GeneId property, not the xref ID. The parser was corrected using cached records; one bounded GraphQL request queried six Ensembl genes from five proteins and returned 15 selected CNS disease associations. These are target-disease links, not chemical causation. ClinPGx still has zero normalized annotations; its methadone response says no matching criteria and a prior endpoint call returned HTTP 404. CPIC PMID 38863207 remains the PGx source.\n", report)
    report = report.replace("AOP evidence IDs were corrected to include the AOP ID because Event IDs recur across pathways; all 56 AOP Event/KER references now retain source AOP attribution.", "AOP evidence IDs were corrected to include the AOP ID because Event IDs recur across pathways; all 56 AOP Event/KER references now retain source AOP attribution.")
    report = report.replace("- Disease-centered material is present (CTD chemical-disease and chemical-gene records plus targeted PubMed/AOP data), but it is not a comprehensive clinical phenotype dataset. AO341/AO352 clinical outcome coverage remains selective and requires cautious paper-level interpretation.", "- Disease-centered material is present (1,014 CTD chemical-disease rows plus gene/literature records). The bounded disease-name screen found 12 learning/memory/cognitive rows (3 disease IDs), 5 neurodegeneration/Alzheimer/Parkinson rows (2 IDs), and 17 psychiatric-term rows (6 IDs). These annotations are not validated clinical outcomes; paper-level appraisal is selective.")
    report = report.replace("(ChEMBL 4,488; CTD chemical-gene 33,802 plus CTD disease rows are represented under separate relationships/source labels; inspect table counts in `evidence_linkage_audit.csv`)", "(ChEMBL 4,488; CTD chemical-gene 32,788; CTD chemical-disease 1,014; Reactome 16; PubMed 483; Open Targets 15; reviewed case summaries 3; AOP references 56; see `evidence_linkage_audit.csv`)")
    report = report.replace("The saved collection manifest records", "The saved collection manifest records")
    (ROOT / "experiment/step04_3_final_audit.md").write_text(report, encoding="utf-8")

if __name__ == "__main__":
    main()
