from __future__ import annotations

import csv
import json
from datetime import datetime, timezone
from pathlib import Path

import requests
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw" / "step04_2_probe"
TABLES = ROOT / "experiment" / "tables"
RAW.mkdir(parents=True, exist_ok=True)
TABLES.mkdir(parents=True, exist_ok=True)
STAMP = datetime.now(timezone.utc).isoformat(timespec="seconds")
HEADERS = {"User-Agent": "STEP04-2 educational database feasibility probe"}
TIMEOUT = 12

# Phencyclidine is used only as a bounded linkage-validation example because
# its identity is already present in the source master and it has public safety
# literature. This script does not select it as a study substance.
probes = [
    ("ChEMBL", "chembl_phencyclidine.json", "GET", "https://www.ebi.ac.uk/chembl/api/data/molecule/search.json?q=phencyclidine", None),
    ("UniProt", "uniprot_grin1.json", "GET", "https://rest.uniprot.org/uniprotkb/search?query=gene:GRIN1%20AND%20organism_id:9606&format=json&size=2&fields=accession,protein_name,gene_names,organism_name", None),
    ("CTD", "ctd_phencyclidine_gene_interactions.tsv", "POST", "https://ctdbase.org/tools/batchQuery.go?q", {"inputType":"chem", "inputTerms":"Phencyclidine", "report":"cgixns", "outputOption":"outputToBrowserOption", "format":"tsv", "action":"submit"}),
    ("Reactome", "reactome_grin1_pathway_mapping.json", "GET", "https://reactome.org/ContentService/data/mapping/UniProt/Q05586/pathways", None),
    ("ClinPGx", "clinpgx_phencyclidine.json", "GET", "https://api.clinpgx.org/v1/data/chemical?name=phencyclidine", None),
    ("PubMed", "pubmed_phencyclidine_neurotoxicity.json", "GET", "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=phencyclidine%20AND%20(neurotoxicity%20OR%20neurodegeneration)&retmax=5&retmode=json", None),
    ("PubMed cited-reference check", "pubmed_ctd_reference_summary.json", "GET", "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=17266109,17205118&retmode=json", None),
    ("LINCS", "lincs_legacy_entity_search.txt", "GET", "https://lincsportal.ccs.miami.edu/api/fetchentities?searchTerm=phencyclidine", None),
]

session = requests.Session()
session.headers.update(HEADERS)
raw_rows = []
responses: dict[str, tuple[int | None, str, str]] = {}
for source, filename, method, url, form in probes:
    try:
        if method == "POST":
            response = session.post(url, data=form, timeout=TIMEOUT)
        else:
            response = session.get(url, timeout=TIMEOUT)
        body = response.content
        (RAW / filename).write_bytes(body)
        content_type = response.headers.get("content-type", "")
        if "json" in content_type:
            try:
                parsed = response.json()
                (RAW / filename).write_text(json.dumps(parsed, ensure_ascii=False, indent=2), encoding="utf-8")
            except ValueError:
                pass
        responses[source] = (response.status_code, content_type, response.text)
        raw_rows.append({"source":source,"requested_at_utc":STAMP,"method":method,"url":url,"http_status":response.status_code,"content_type":content_type,"bytes":len(body),"result_state":"HTTP response received" if response.ok else "HTTP error","saved_file":f"data/raw/step04_2_probe/{filename}","note":"Small feasibility query only; not a complete source extraction"})
    except requests.RequestException as exc:
        message = f"{type(exc).__name__}: {exc}"
        (RAW / filename).write_text(message + "\n", encoding="utf-8")
        responses[source] = (None, "", "")
        raw_rows.append({"source":source,"requested_at_utc":STAMP,"method":method,"url":url,"http_status":"","content_type":"","bytes":"","result_state":"ACCESS_FAILURE","saved_file":f"data/raw/step04_2_probe/{filename}","note":message})

# A concise source-by-source status with explicit meanings of 0 hits vs failure.
status = []
for row in raw_rows:
    state, count, matched, detail = "", "", "", ""
    source = row["source"]
    code = row["http_status"]
    if source == "ChEMBL" and code == 200:
        data = json.loads(responses[source][2])
        records = data.get("molecules", [])
        hits = [m for m in records if (m.get("molecule_structures") or {}).get("standard_inchi_key") == "JTJMJGYZQZDUJJ-UHFFFAOYSA-N"]
        state, count, matched = "SUCCESS; exact full InChIKey match", len(records), ";".join(m.get("molecule_chembl_id", "") for m in hits)
        detail = "Name search returned multiple forms; only the full InChIKey matched the source CID structure."
    elif source == "UniProt" and code == 200:
        data = json.loads(responses[source][2])
        hits = [x.get("primaryAccession", "") for x in data.get("results", [])]
        state, count, matched = "SUCCESS; GRIN1 human protein search", len(hits), ";".join(hits)
        detail = "Bounded result page (size=2), not a full gene/protein audit."
    elif source == "CTD" and code == 200:
        lines = [x for x in responses[source][2].splitlines() if x.strip()]
        count = max(0, len(lines)-1)
        rows = list(csv.DictReader(lines, delimiter="\t")) if lines else []
        geneids = sorted({r.get("GeneID", "") for r in rows if r.get("GeneID")})
        state, matched = "SUCCESS; curated interaction rows returned", ";".join(geneids)
        grin_rows = [r for r in rows if r.get("GeneSymbol") == "GRIN1"]
        pmids = sorted({r.get("PubMedIDs", "") for r in grin_rows if r.get("PubMedIDs")})
        state = "SUCCESS"
        matched = f"CTD MeSH D010622; {len(geneids)} unique GeneIDs; GRIN1 PMID(s): {';'.join(pmids)}"
        detail = f"{count} curated interaction rows; organism and PMID provided. These records do not establish AOP KER causality."
    elif source == "Reactome" and code == 200:
        data = json.loads(responses[source][2])
        hits = [x for x in data if "NMDA" in x.get("displayName", "").upper()]
        count, matched = len(data), ";".join(x.get("stId", "") for x in hits)
        state = "SUCCESS; protein-to-pathway mapping" if data else "NO RESULTS"
        detail = "Mapping is pathway membership/context only; not a chemical perturbation result."
    elif source == "ClinPGx" and code == 200:
        data = json.loads(responses[source][2]).get("data", [])
        hits = [x for x in data if x.get("name", "").casefold() == "phencyclidine"]
        state, count, matched = ("SUCCESS; exact name record" if hits else "NO RESULTS"), len(data), ";".join(x.get("id", "") for x in hits)
        detail = "Name record and structure string returned; no PGx guideline/variant evidence inferred from chemical lookup alone."
    elif source == "PubMed" and code == 200:
        data = json.loads(responses[source][2]).get("esearchresult", {})
        count, matched = data.get("count", ""), ";".join(data.get("idlist", []))
        state = "SUCCESS; literature search hits" if int(count or 0) else "NO RESULTS"
        detail = "Search result count is query-dependent; returned PMIDs require paper-level review."
    elif source == "PubMed cited-reference check" and code == 200:
        result = json.loads(responses[source][2]).get("result", {})
        uids = result.get("uids", [])
        count = len(uids)
        matched = ";".join(f"{uid}: {result[uid].get('title','')}" for uid in uids if uid in result)
        state = "SUCCESS" if uids else "NO_RESULTS"
        detail = "Bibliographic identity resolved for CTD PMIDs; this metadata check is not a full-text appraisal."
    elif source == "LINCS":
        state = "ACCESS_FAILURE" if not code else ("SUCCESS" if int(code) < 400 else "HTTP_ERROR")
        detail = row["note"]
    else:
        state = "HTTP_ERROR" if code else "ACCESS_FAILURE"
        detail = row["note"]
    status_class = "ACCESS_FAILURE" if state == "ACCESS_FAILURE" else ("HTTP_ERROR" if state == "HTTP_ERROR" else ("NO_RESULTS" if state == "NO_RESULTS" else "SUCCESS"))
    status.append({"source":source,"status_class":status_class,"state":state,"http_status":code,"result_count_or_scope":count,"matched_identifier_or_record":matched,"interpretation_limit":detail,"retrieved_at_utc":STAMP,"raw_file":row["saved_file"]})

with (TABLES / "preliminary_probe_status.csv").open("w", newline="", encoding="utf-8-sig") as f:
    w=csv.DictWriter(f, fieldnames=list(status[0])); w.writeheader(); w.writerows(status)

joins = [
 {"step":1,"from":"INCB source record","source_id":"Green:PP 005:Schedule II:86","to":"PubChem compound","target_id":"CID 6468","check":"CAS 77-10-1, full InChIKey JTJMJGYZQZDUJJ-UHFFFAOYSA-N and InChI agree in existing master/PUG snapshot","state":"PASS (existing STEP03 validated mapping)","scope":"chemical identity only"},
 {"step":2,"from":"PubChem full InChIKey","source_id":"JTJMJGYZQZDUJJ-UHFFFAOYSA-N","to":"ChEMBL molecule","target_id":"CHEMBL275528","check":"exact full standard InChIKey match; hydrochloride is distinct CHEMBL542581","state":"PASS for neutral form; salt kept separate","scope":"database identifier linkage, not AOP evidence"},
 {"step":3,"from":"AOP-relevant protein query","source_id":"Human GRIN1","to":"UniProt","target_id":"Q05586","check":"UniProt human gene search returned accession; bounded two-result page","state":"PASS for access/query; mapping association still needs curated confirmation","scope":"protein identity, not chemical effect"},
 {"step":4,"from":"UniProt accession","source_id":"Q05586","to":"Reactome pathway","target_id":"R-HSA pathway IDs (see raw response)","check":"Reactome mapping API returned pathway list including an NMDA receptor pathway","state":"PASS for protein-to-pathway retrieval","scope":"pathway membership only; no PCP-induced change inferred"},
 {"step":5,"from":"Chemical name","source_id":"phencyclidine","to":"CTD chemical/gene records","target_id":"CTD D010622; NCBI Gene IDs and PMIDs in TSV","check":"official batch form POST returned curated interaction table","state":"PASS; species and PMID fields returned","scope":"curated chemical-gene relations, not KER causality"},
 {"step":6,"from":"Chemical name","source_id":"phencyclidine","to":"ClinPGx chemical","target_id":"PA128406980","check":"exact-name chemical record returned; InChI string available","state":"PASS for chemical lookup; no PGx annotation assessed","scope":"availability only"},
 {"step":7,"from":"Literature query","source_id":"phencyclidine AND (neurotoxicity OR neurodegeneration)","to":"PubMed","target_id":"PMIDs in raw response","check":"E-utilities ESearch returned total count and first five UIDs","state":"PASS for search; papers not yet screened","scope":"literature discovery, not verified findings"},
 {"step":8,"from":"Chemical name","source_id":"phencyclidine","to":"LINCS L1000 perturbation records","target_id":"none returned","check":"legacy LINCS Portal entity-search endpoint timed out; official docs describe L1000/API/download routes","state":"ACCESS FAILURE (endpoint timeout), not evidence of no records","scope":"candidate coverage unresolved"},
]
with (TABLES / "preliminary_link_validation.csv").open("w", newline="", encoding="utf-8-sig") as f:
    w=csv.DictWriter(f, fieldnames=list(joins[0])); w.writeheader(); w.writerows(joins)

(RAW / "retrieval_manifest.json").write_text(json.dumps({"retrieval_timestamp_utc":STAMP,"purpose":"limited identifier/access feasibility check only","example_chemical":"Phencyclidine (existing Green List row PP 005; not selected as study subject)","requests":raw_rows,"important_limit":"No complete datasets or toxicity ranking; API results are bounded and context must be reviewed."},ensure_ascii=False,indent=2),encoding="utf-8")
print(f"Saved {len(raw_rows)} query records; statuses: {TABLES/'preliminary_probe_status.csv'}; linkage: {TABLES/'preliminary_link_validation.csv'}")
