"""Fetch basic ChEMBL target metadata for all Target IDs in saved activities.
One batched ChEMBL REST request; saves the raw response and status log.
"""
from datetime import datetime, timezone
from pathlib import Path
import json
import pandas as pd
import requests

ROOT = Path(__file__).resolve().parents[2]
PROC = ROOT / "data/processed/step04_3"
RAW = ROOT / "data/raw/step04_3/chembl"
TABLES = ROOT / "experiment/tables"
RAW.mkdir(parents=True, exist_ok=True)
STAMP = datetime.now(timezone.utc).isoformat(timespec="seconds")

activities = pd.read_csv(PROC / "chembl_activities.csv", dtype=str).fillna("")
target_ids = sorted(set(activities.target_chembl_id) - {""})
raw_path = RAW / "all_activity_target_metadata_batch.json"
if raw_path.exists():
    payload = json.loads(raw_path.read_text(encoding="utf-8"))
    status = payload.get("http_status", "")
    request_url = payload.get("request_url", "")
    results = payload.get("response", {}).get("targets", [])
    state = "SUCCESS_CACHED_RAW" if status == 200 else "CACHED_RAW_ERROR"
else:
    response = requests.get(
        "https://www.ebi.ac.uk/chembl/api/data/target.json",
        params={"target_chembl_id__in": ",".join(target_ids), "limit": 1000, "offset": 0},
        headers={"User-Agent": "INCB-AO341 educational research/1.0"}, timeout=45)
    status, request_url = response.status_code, response.url
    body = response.json() if response.headers.get("content-type", "").lower().startswith("application/json") else {"body": response.text}
    payload = {"retrieved_at_utc": STAMP, "http_status": status, "requested_target_count": len(target_ids),
               "request_url": request_url, "response": body}
    raw_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    results = body.get("targets", []) if response.ok else []
    state = "SUCCESS" if response.ok else "HTTP_ERROR"
by_id = {x.get("target_chembl_id"): x for x in results if x.get("target_chembl_id")}
rows = []
for tid in target_ids:
    obj = by_id.get(tid)
    if obj is None:
        rows.append({"target_chembl_id": tid, "target_name": "", "target_type": "", "organism": "",
            "taxonomy_id": "", "target_components": "", "uniprot_accessions": "",
            "query_status": "NOT_RETURNED_BY_BATCH", "component_status": "NOT_AVAILABLE"})
        continue
    components = obj.get("target_components") or []
    accessions = sorted({c.get("accession", "") for c in components if c.get("accession")})
    rows.append({"target_chembl_id": tid, "target_name": obj.get("pref_name", ""), "target_type": obj.get("target_type", ""),
        "organism": obj.get("organism", ""), "taxonomy_id": obj.get("tax_id", ""),
        "target_components": ";".join(f"{c.get('component_id','')}:{c.get('component_type','')}:{c.get('accession','')}:{c.get('component_description','')}" for c in components),
        "uniprot_accessions": ";".join(accessions), "query_status": "SUCCESS",
        "component_status": "AVAILABLE" if components else "NO_COMPONENT_REPORTED"})
out = pd.DataFrame(rows)
out.to_csv(PROC / "chembl_target_metadata.csv", index=False, encoding="utf-8-sig")
out["target_type_group"] = out.target_type.where(out.target_type.ne(""), "TYPE_NOT_RETURNED")
out["organism_group"] = out.organism.where(out.organism.ne(""), "ORGANISM_NOT_RETURNED")
out["taxonomy_group"] = out.taxonomy_id.where(out.taxonomy_id.ne(""), "TAXONOMY_NOT_RETURNED")
summary = (out.groupby(["target_type_group", "organism_group", "taxonomy_group", "query_status", "component_status"], dropna=False)
    .agg(target_count=("target_chembl_id", "nunique"), target_ids=("target_chembl_id", lambda s: ";".join(sorted(s))))
    .reset_index())
summary.to_csv(TABLES / "chembl_target_type_summary.csv", index=False, encoding="utf-8-sig")
log = [{"database": "ChEMBL", "query_id": "all_activity_target_metadata_batch", "query_date_utc": payload.get("retrieved_at_utc", STAMP),
    "http_status": status, "result_state": state, "requested_ids": len(target_ids), "returned_ids": len(by_id),
    "missing_ids": len(set(target_ids)-set(by_id)), "request_url": request_url,
    "raw_file": str(raw_path.relative_to(ROOT)), "retry_count": 0,
    "notes": "One ID-batched request; target components/accessions are only those ChEMBL returned."}]
pd.DataFrame(log).to_csv(TABLES / "chembl_target_metadata_query_log.csv", index=False, encoding="utf-8-sig")
print(f"requested={len(target_ids)} returned={len(by_id)} status={status} component_targets={out.component_status.eq('AVAILABLE').sum()}")
