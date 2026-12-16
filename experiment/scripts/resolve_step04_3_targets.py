"""Resolve representative measured ChEMBL pharmacology targets across UniProt,
Reactome and Open Targets using documented stable identifiers."""
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
import json, requests, pandas as pd

ROOT=Path(__file__).resolve().parents[2]; RAW=ROOT/"data/raw/step04_3"; PROC=ROOT/"data/processed/step04_3"
stamp=datetime.now(timezone.utc).isoformat(timespec="seconds")
ids=["CHEMBL238","CHEMBL228","CHEMBL222","CHEMBL4729","CHEMBL218","CHEMBL253","CHEMBL233","CHEMBL2094124"]
activities=pd.read_csv(PROC/"chembl_activities.csv",dtype=str).fillna("")
selected=activities[activities.target_chembl_id.isin(ids)][["entity_id","molecule_chembl_id","target_chembl_id","target_pref_name","target_organism","target_tax_id","assay_chembl_id","standard_type","standard_value","standard_units","standard_relation","pchembl_value","document_chembl_id","document_year"]]
selected.to_csv(PROC/"selected_measured_target_activities.csv",index=False,encoding="utf-8-sig")
s=requests.Session(); s.headers.update({"User-Agent":"INCB-AO341 educational project/1.0"})
def fetch_target(tid):
 try:
  r=s.get(f"https://www.ebi.ac.uk/chembl/api/data/target/{tid}.json",timeout=12)
  folder=RAW/"chembl"; folder.mkdir(parents=True,exist_ok=True); (folder/(tid+"_resolved.json")).write_bytes(r.content)
  return tid,r.status_code,r.json() if r.ok else None
 except Exception as e:return tid,"",None
targets=[]; status=[]
with ThreadPoolExecutor(max_workers=8) as pool:
 for f in as_completed([pool.submit(fetch_target,x) for x in ids]):
  tid,code,obj=f.result(); status.append({"database":"ChEMBL","id":tid,"http_status":code,"state":"SUCCESS" if obj else "ACCESS_OR_HTTP_FAILURE","retrieved_at_utc":stamp})
  if obj: targets.append(obj)
rows=[]; accessions=set()
for t in targets:
 for c in t.get("target_components") or []:
  a=c.get("accession")
  if a: accessions.add(a)
  rows.append({"target_chembl_id":t.get("target_chembl_id"),"target_name":t.get("pref_name"),"target_type":t.get("target_type"),"organism":t.get("organism"),"tax_id":t.get("tax_id"),"uniprot_accession":a,"component_id":c.get("component_id")})
pd.DataFrame(rows).to_csv(PROC/"chembl_target_components.csv",index=False,encoding="utf-8-sig")
unip=[]; genes={}; ensembl=set()
def fetch_u(acc):
 try:
  r=s.get(f"https://rest.uniprot.org/uniprotkb/{acc}.json",timeout=12)
  d=RAW/"uniprot"; d.mkdir(parents=True,exist_ok=True); (d/(acc+".json")).write_bytes(r.content)
  return acc,r.status_code,r.json() if r.ok else None
 except Exception:return acc,"",None
with ThreadPoolExecutor(max_workers=8) as pool:
 for f in as_completed([pool.submit(fetch_u,a) for a in sorted(accessions)]):
  acc,code,j=f.result(); status.append({"database":"UniProt","id":acc,"http_status":code,"state":"SUCCESS" if j else "ACCESS_OR_HTTP_FAILURE","retrieved_at_utc":stamp})
  if not j: continue
  genes[acc]=j
  # UniProt's Ensembl xref ID is usually an ENST transcript. The corresponding
  # ENSG gene identifier is carried in the xref's GeneId property.
  ens=sorted({p.get("value","").split(".")[0] for x in j.get("uniProtKBCrossReferences",[]) if x.get("database")=="Ensembl" for p in x.get("properties",[]) if p.get("key")=="GeneId" and p.get("value","").startswith("ENSG")})
  ensembl.update(ens)
  unip.append({"accession":acc,"entry_name":j.get("uniProtkbId"),"protein_name":((j.get("proteinDescription") or {}).get("recommendedName") or {}).get("fullName",{}).get("value",""),"gene":";".join(x.get("geneName",{}).get("value","") for x in j.get("genes",[]) if x.get("geneName")),"organism":(j.get("organism") or {}).get("scientificName",""),"tax_id":(j.get("organism") or {}).get("taxonId",""),"gene_ids":";".join(x.get("id","") for x in j.get("uniProtKBCrossReferences",[]) if x.get("database")=="GeneID"),"ensembl_ids":";".join(ens)})
pd.DataFrame(unip).drop_duplicates("accession").to_csv(PROC/"uniprot_proteins.csv",index=False,encoding="utf-8-sig")

pathways=[]
def fetch_r(acc):
 try:
  r=s.get(f"https://reactome.org/ContentService/data/mapping/UniProt/{acc}/pathways",timeout=12)
  d=RAW/"reactome"; d.mkdir(parents=True,exist_ok=True); (d/(acc+".json")).write_bytes(r.content)
  return acc,r.status_code,r.json() if r.ok else None
 except Exception:return acc,"",None
with ThreadPoolExecutor(max_workers=8) as pool:
 for f in as_completed([pool.submit(fetch_r,a) for a in sorted(accessions)]):
  acc,code,j=f.result(); status.append({"database":"Reactome","id":acc,"http_status":code,"state":"SUCCESS" if isinstance(j,list) else "ACCESS_OR_HTTP_FAILURE","retrieved_at_utc":stamp})
  if isinstance(j,list):
   pathways += [{"uniprot_accession":acc,"pathway_id":x.get("stId"),"pathway_name":x.get("displayName"),"species":x.get("speciesName"),"species_id":x.get("speciesId"),"evidence_class":"pathway membership only"} for x in j]
pd.DataFrame(pathways).drop_duplicates().to_csv(PROC/"reactome_pathways.csv",index=False,encoding="utf-8-sig")

ot=[]
query="query($ensemblId:String!){target(ensemblId:$ensemblId){id approvedSymbol associatedDiseases(page:{index:0,size:100}){rows{score disease{id name}}}}}"
def fetch_ot(eid):
 try:
  r=s.post("https://api.platform.opentargets.org/api/v4/graphql",json={"query":query,"variables":{"ensemblId":eid}},timeout=12)
  d=RAW/"opentargets"; d.mkdir(parents=True,exist_ok=True); (d/(eid+".json")).write_bytes(r.content)
  return eid,r.status_code,r.json() if r.ok else None
 except Exception:return eid,"",None
with ThreadPoolExecutor(max_workers=8) as pool:
 for f in as_completed([pool.submit(fetch_ot,e) for e in sorted(ensembl)]):
  eid,code,j=f.result(); status.append({"database":"Open Targets","id":eid,"http_status":code,"state":"SUCCESS" if j and not j.get("errors") else "ACCESS_OR_QUERY_FAILURE","retrieved_at_utc":stamp})
  t=((j or {}).get("data") or {}).get("target") or {}
  for a in ((t.get("associatedDiseases") or {}).get("rows") or []):
   d=a.get("disease") or {}
   if any(k in d.get("name","").casefold() for k in ("schizophrenia","alzheimer","cognitive","memory")):
    ot.append({"ensembl_id":eid,"gene":t.get("approvedSymbol"),"disease_id":d.get("id"),"disease":d.get("name"),"association_score":a.get("score"),"evidence_class":"genetic/target-disease association; not chemical causation"})
pd.DataFrame(ot).to_csv(PROC/"opentargets_target_disease_associations.csv",index=False,encoding="utf-8-sig")
pd.DataFrame(status).to_csv(ROOT/"experiment/tables/step04_3_target_resolution_status.csv",index=False,encoding="utf-8-sig")
print("target components",len(rows),"UniProt accessions",len(accessions),"Reactome memberships",len(pathways),"Open Targets disease associations",len(ot))
