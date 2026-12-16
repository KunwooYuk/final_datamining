"""Resolve Ensembl Gene IDs from cached UniProt records and query a bounded set.

One GraphQL request is issued for the five previously selected protein records.
It does not query chemicals or infer chemical causality.
"""
from pathlib import Path
import json
import pandas as pd
import requests

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data/raw/step04_3"
PROC = ROOT / "data/processed/step04_3"

def main():
    proteins = pd.read_csv(PROC / "uniprot_proteins.csv", dtype=str).fillna("")
    ids_by_accession = {}
    for accession in proteins.accession:
        data = json.loads((RAW / "uniprot" / f"{accession}.json").read_text(encoding="utf-8"))
        ids = set()
        for xref in data.get("uniProtKBCrossReferences", []):
            if xref.get("database") != "Ensembl":
                continue
            for prop in xref.get("properties", []):
                if prop.get("key") == "GeneId" and prop.get("value", "").startswith("ENSG"):
                    ids.add(prop["value"].split(".")[0])
        ids_by_accession[accession] = sorted(ids)
    proteins["ensembl_ids"] = proteins.accession.map(lambda x: ";".join(ids_by_accession.get(x, [])))
    proteins.to_csv(PROC / "uniprot_proteins.csv", index=False, encoding="utf-8-sig")
    id_owner = {}
    for accession, ids in ids_by_accession.items():
        for eid in ids:
            id_owner.setdefault(eid, []).append(accession)
    ids = sorted(id_owner)
    fields = " ".join(
        f't{i}: target(ensemblId:"{eid}"){{id approvedSymbol associatedDiseases(page:{{index:0,size:100}}){{rows{{score disease{{id name}}}}}}}}'
        for i, eid in enumerate(ids)
    )
    query = "query { " + fields + " }"
    response = requests.post(
        "https://api.platform.opentargets.org/api/v4/graphql",
        json={"query": query}, headers={"Content-Type": "application/json"}, timeout=20,
    )
    raw_dir = RAW / "opentargets"
    raw_dir.mkdir(parents=True, exist_ok=True)
    obj = response.json() if response.headers.get("content-type", "").startswith("application/json") else {"body": response.text}
    (raw_dir / "step04_3_final_audit_batch.json").write_text(json.dumps({
        "http_status": response.status_code, "ensembl_ids": ids, "query": query, "response": obj,
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    response.raise_for_status()
    rows = []
    for i, eid in enumerate(ids):
        target = ((obj.get("data") or {}).get(f"t{i}") or {})
        for item in ((target.get("associatedDiseases") or {}).get("rows") or []):
            disease = item.get("disease") or {}
            if any(term in disease.get("name", "").casefold() for term in
                   ("schizophrenia", "alzheimer", "cognitive", "memory", "neurodegener")):
                rows.append({"ensembl_id": eid, "gene": target.get("approvedSymbol", ""),
                    "disease_id": disease.get("id", ""), "disease": disease.get("name", ""),
                    "association_score": item.get("score", ""),
                    "evidence_class": "Open Targets target-disease association; not chemical causation"})
    pd.DataFrame(rows, columns=["ensembl_id", "gene", "disease_id", "disease", "association_score", "evidence_class"]).to_csv(
        PROC / "opentargets_target_disease_associations.csv", index=False, encoding="utf-8-sig")
    print(f"HTTP {response.status_code}; {len(ids_by_accession)} UniProt accessions; {len(ids)} Ensembl Gene IDs; {len(rows)} selected CNS disease rows")

if __name__ == "__main__":
    main()
