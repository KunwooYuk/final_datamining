"""Targeted, candidate-scoped STEP 04-3 collection; no full DB dumps."""
from __future__ import annotations
import csv, json, time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote
import pandas as pd
import requests

ROOT=Path(__file__).resolve().parents[2]
RAW=ROOT/"data/raw/step04_3"; PROC=ROOT/"data/processed/step04_3"; TABLES=ROOT/"experiment/tables"
for p in (RAW,PROC,TABLES): p.mkdir(parents=True,exist_ok=True)
STAMP=datetime.now(timezone.utc).isoformat(timespec="seconds")
s=requests.Session(); s.headers.update({"User-Agent":"INCB-AO341 educational research/1.0"})
manifest=[]
def get(source,key,url,params=None,method="GET",data=None,json_data=None,headers=None):
    folder=RAW/source.lower().replace(" ","_"); folder.mkdir(parents=True,exist_ok=True)
    cached=folder/(key+".json")
    cached_txt=folder/(key+".txt")
    if cached.exists():
        try:
            obj=json.loads(cached.read_text(encoding="utf-8"))
            manifest.append({"source":source,"query_id":key,"retrieved_at_utc":STAMP,"method":method,"url":url,
              "http_status":200,"bytes":cached.stat().st_size,"result_state":"CACHED_RAW","record_count":"",
              "raw_file":str(cached.relative_to(ROOT)),"error":""})
            return obj
        except Exception: pass
    if cached_txt.exists():
        text=cached_txt.read_text(encoding="utf-8",errors="replace")
        manifest.append({"source":source,"query_id":key,"retrieved_at_utc":STAMP,"method":method,"url":url,
          "http_status":200,"bytes":cached_txt.stat().st_size,"result_state":"CACHED_RAW","record_count":"",
          "raw_file":str(cached_txt.relative_to(ROOT)),"error":""})
        return text
    try:
        r=s.request(method,url,params=params,data=data,json=json_data,headers=headers,timeout=15)
        obj=None
        try: obj=r.json()
        except ValueError: pass
        folder=RAW/source.lower().replace(" ","_"); folder.mkdir(parents=True,exist_ok=True)
        path=folder/(key+(".json" if obj is not None else ".txt"))
        path.write_text(json.dumps(obj,ensure_ascii=False,indent=2) if obj is not None else r.text,encoding="utf-8")
        count=""
        if isinstance(obj,list): count=len(obj)
        elif isinstance(obj,dict):
            for k in ("activities","molecules","results","data","pathways","uids"):
                if isinstance(obj.get(k),list): count=len(obj[k]); break
        manifest.append({"source":source,"query_id":key,"retrieved_at_utc":STAMP,"method":method,"url":r.url,
          "http_status":r.status_code,"bytes":len(r.content),"result_state":"HTTP_SUCCESS" if r.ok else "HTTP_ERROR",
          "record_count":count,"raw_file":str(path.relative_to(ROOT)),"error":""})
        r.raise_for_status(); return obj if obj is not None else r.text
    except Exception as e:
        path=RAW/source.lower().replace(" ","_")/(key+".error.txt")
        path.write_text(f"{type(e).__name__}: {e}",encoding="utf-8")
        manifest.append({"source":source,"query_id":key,"retrieved_at_utc":STAMP,"method":method,"url":url,
          "http_status":"","bytes":"","result_state":"ACCESS_FAILURE","record_count":"","raw_file":str(path.relative_to(ROOT)),"error":str(e)})
        return None
def out(name,rows): pd.DataFrame(rows).to_csv(PROC/name,index=False,encoding="utf-8-sig")

# Load existing validated anchors and preserve source files unchanged.
master=pd.read_csv(ROOT/"data/processed/chemical_master.csv",dtype=str).fillna("")
valid=pd.read_csv(ROOT/"data/processed/mapping_validation.csv",dtype=str).fillna("")
queue=pd.read_csv(ROOT/"data/processed/manual_review_queue.csv",dtype=str).fillna("")
ids=["Green:PP 005:Schedule II:86","Yellow:NC 004:Schedule I:34","Yellow:NM 002:Schedule I:78"]
anchors=[]
for rid in ids:
 m=master.loc[master.source_record_id.eq(rid)].iloc[0]; v=valid.loc[valid.source_record_id.eq(rid)].iloc[0]
 anchors.append({"source_record_id":rid,"name":m["약물명(일반명/INN)"],"CAS":v["source_CAS"],"CID":str(v["PubChem_CID_returned"]).replace(".0",""),"InChIKey":v["PubChem_InChIKey"],"mapping_status":v["mapping_validation_status"],"manual_review":rid in set(queue.source_record_id)})
out("approved_anchor_chemicals.csv",anchors)
entities=[
 {"id":"PCP","name":"Phencyclidine","cid":"6468","key":"JTJMJGYZQZDUJJ-UHFFFAOYSA-N","role":"INCB core"},
 {"id":"COCAINE","name":"Cocaine","cid":"446220","key":"ZPUCINDJVBIVPJ-LJISPDSOSA-N","role":"INCB alternate"},
 {"id":"METHADONE","name":"Methadone","cid":"4095","key":"USSIQXCVUWKGNF-UHFFFAOYSA-N","role":"INCB PGx auxiliary"},
 {"id":"THC9","name":"Delta-9-tetrahydrocannabinol","cid":"","key":"","role":"paper-defined partner; not assumed identical to INCB PT002"},
 {"id":"ETHANOL","name":"Ethanol","cid":"","key":"","role":"paper-defined partner"}]

# PubChem partner identity retrieval + structures; ambiguous searches remain unresolved.
for e in entities:
 if not e["cid"]:
  j=get("PubChem",e["id"]+"_name","https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/"+quote(e["name"],safe="")+"/cids/JSON")
  cids=((j or {}).get("IdentifierList") or {}).get("CID",[])
  e["candidate_cids"]=";".join(map(str,cids))
  if len(cids)==1: e["cid"]=str(cids[0])
 else: e["candidate_cids"]=e["cid"]
 if e["cid"]:
  fields="Title,IUPACName,CanonicalSMILES,IsomericSMILES,InChI,InChIKey,MolecularFormula,MolecularWeight"
  j=get("PubChem",e["id"]+"_properties",f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/{e['cid']}/property/{fields}/JSON")
  x=((((j or {}).get("PropertyTable") or {}).get("Properties") or [{}])[0])
  e.update({"title":x.get("Title",""),"IUPAC":x.get("IUPACName",""),"PubChem_InChIKey":x.get("InChIKey",""),"InChI":x.get("InChI",""),"SMILES":x.get("SMILES",""),"formula":x.get("MolecularFormula",""),"PubChem_status":"SUCCESS" if x else "NO_RESULT_OR_ERROR"})
  if not e["key"]: e["key"]=x.get("InChIKey","")
 else: e["PubChem_status"]="AMBIGUOUS_OR_UNRESOLVED"
out("chemical_entities.csv",entities)

# ChEMBL exact full-InChIKey molecules and associated activities, assays and targets.
molecules=[]; activities=[]; assay_ids=set(); target_counts={}
for e in entities:
 if not e.get("key"): continue
 j=get("ChEMBL",e["id"]+"_molecule","https://www.ebi.ac.uk/chembl/api/data/molecule.json",{"molecule_structures__standard_inchi_key":e["key"],"limit":100})
 for m in (j or {}).get("molecules",[]):
  molecules.append({"entity_id":e["id"],**m}); mid=m.get("molecule_chembl_id"); offset=0
  while mid and offset<3000:
   a=get("ChEMBL",f"{e['id']}_activity_{mid}_{offset}","https://www.ebi.ac.uk/chembl/api/data/activity.json",{"molecule_chembl_id":mid,"limit":1000,"offset":offset})
   batch=(a or {}).get("activities",[])
   for z in batch:
    activities.append({"entity_id":e["id"],**z})
    if z.get("assay_chembl_id"): assay_ids.add(z["assay_chembl_id"])
    if z.get("target_chembl_id"): target_counts[z["target_chembl_id"]]=target_counts.get(z["target_chembl_id"],0)+1
   offset+=len(batch)
   if len(batch)<1000: break
   time.sleep(.2)
out("chembl_molecules.csv",molecules); out("chembl_activities.csv",activities)
assays=[]; targets=[]
for aid in sorted(assay_ids)[:3]:
 j=get("ChEMBL","assay_"+aid,f"https://www.ebi.ac.uk/chembl/api/data/assay/{aid}.json")
 if j: assays.append(j)
for tid in sorted(target_counts,key=target_counts.get,reverse=True)[:3]:
 j=get("ChEMBL","target_"+tid,f"https://www.ebi.ac.uk/chembl/api/data/target/{tid}.json")
 if j: targets.append(j)
out("chembl_assays.csv",assays); out("chembl_targets.csv",targets)

# UniProt exact accessions from ChEMBL target components plus GRIN1 PCP literature context.
accessions={"Q05586"}
for t in targets:
 for c in t.get("target_components") or []:
  if c.get("accession"): accessions.add(c["accession"])
accessions=set(sorted(accessions)[:12])
proteins=[]; uniprot={}
for acc in sorted(accessions):
 j=get("UniProt","entry_"+acc,f"https://rest.uniprot.org/uniprotkb/{acc}.json")
 if not j: continue
 uniprot[acc]=j
 proteins.append({"accession":j.get("primaryAccession"),"entry_name":j.get("uniProtkbId"),
  "protein_name":((j.get("proteinDescription") or {}).get("recommendedName") or {}).get("fullName",{}).get("value",""),
  "genes":";".join(g.get("geneName",{}).get("value","") for g in j.get("genes",[]) if g.get("geneName")),
  "organism":(j.get("organism") or {}).get("scientificName",""),"taxon_id":(j.get("organism") or {}).get("taxonId",""),
  "gene_ids":";".join(x.get("id","") for x in j.get("uniProtKBCrossReferences",[]) if x.get("database")=="GeneID"),
  "ensembl_ids":";".join(x.get("id","") for x in j.get("uniProtKBCrossReferences",[]) if x.get("database")=="Ensembl")})
out("uniprot_proteins.csv",proteins)

# Reactome memberships are not chemical-induced changes.
pathways=[]
for acc in sorted(accessions):
 j=get("Reactome","uniprot_"+acc,"https://reactome.org/ContentService/data/mapping/UniProt/"+acc+"/pathways")
 if isinstance(j,list):
  for p in j: pathways.append({"uniprot_accession":acc,"pathway_id":p.get("stId"),"pathway_name":p.get("displayName"),"species":p.get("speciesName"),"species_id":p.get("speciesId"),"evidence_class":"pathway membership only"})
out("reactome_pathways.csv",pathways)

# CTD candidate-scoped chemical-gene batch queries.
ctd=[]
for e in entities:
 r=get("CTD",e["id"]+"_chemical_gene","https://ctdbase.org/tools/batchQuery.go?q",method="POST",data={"inputType":"chem","inputTerms":e["name"],"report":"cgixns","outputOption":"outputToBrowserOption","format":"tsv","action":"submit"})
 if isinstance(r,str):
  try:
   for z in csv.DictReader([line for line in r.splitlines() if line.strip()],delimiter="\t"): ctd.append({"query_entity":e["id"],**z})
  except Exception: pass
out("ctd_chemical_gene_interactions.csv",ctd)

# ClinPGx exact chemical records and bounded annotation queries; errors retained.
clinchem=[]; clinann=[]
for e in entities[:3]:
 j=get("ClinPGx",e["id"]+"_chemical","https://api.clinpgx.org/v1/data/chemical",{"name":e["name"]})
 for z in (j or {}).get("data",[]):
  if not isinstance(z,dict): continue
  if z.get("name","").casefold()==e["name"].casefold():
   clinchem.append({"entity_id":e["id"],**z})
   for route in ("guidelineAnnotation","summaryAnnotation","variantAnnotation"):
    a=get("ClinPGx",e["id"]+"_"+route,"https://api.clinpgx.org/v1/data/"+route,{"relatedChemicals.id":z.get("id","")})
    for q in (a or {}).get("data",[]): clinann.append({"entity_id":e["id"],"annotation_type":route,**q})
out("clinpgx_chemicals.csv",clinchem); out("clinpgx_annotations.csv",clinann)

# PubMed topic searches plus known source PMIDs; searches discover candidates, not findings.
queries={"pcp_memory_psychiatric":"(phencyclidine OR PCP) AND (learning OR memory OR cognition OR schizophrenia OR neurotoxicity)",
 "cocaine_ethanol":"(cocaine AND ethanol) AND (interaction OR cocaethylene OR pharmacokinetics)",
 "methadone_pgx":"methadone AND (CYP2B6 OR pharmacogenetics OR pharmacogenomics)",
 "ao352":"(phencyclidine OR cocaine OR methadone) AND (neurodegeneration OR neurodegenerative)",
 "psychiatric":"(phencyclidine OR cocaine OR methadone) AND (schizophrenia OR psychiatric disorder OR psychosis)"}
pmids={"28648819","14636972","38863207","19721235","11720778"}; searches=[]
for k,term in queries.items():
 j=get("PubMed","esearch_"+k,"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi",{"db":"pubmed","term":term,"retmax":100,"retmode":"json","sort":"relevance"})
 sr=(j or {}).get("esearchresult",{}); found=sr.get("idlist",[]); pmids.update(found)
 searches.append({"query_id":k,"query":term,"total_hits":sr.get("count",""),"returned_pmids":";".join(found)})
out("pubmed_search_queries.csv",searches)
pubs=[]; allids=sorted(pmids)
for i in range(0,len(allids),100):
 j=get("PubMed","esummary_"+str(i),"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi",{"db":"pubmed","id":",".join(allids[i:i+100]),"retmode":"json"})
 for uid in (j or {}).get("result",{}).get("uids",[]):
  x=j["result"].get(uid,{})
  pubs.append({"PMID":uid,"title":x.get("title",""),"date":x.get("pubdate",""),"journal":x.get("source",""),"authors":"; ".join(a.get("name","") for a in x.get("authors",[])),"DOI":";".join(a.get("value","") for a in x.get("articleids",[]) if a.get("idtype")=="doi"),"url":"https://pubmed.ncbi.nlm.nih.gov/"+uid+"/"})
out("pubmed_records.csv",pubs)

# Open Targets disease associations via stable Ensembl cross-references; no causal interpretation.
ot=[]
for acc,j in uniprot.items():
 # UniProt typically stores ENST transcript IDs in the xref `id` field;
 # the ENSG gene ID is a separate GeneId property.
 ens={p.get("value","").split(".")[0] for x in j.get("uniProtKBCrossReferences",[]) if x.get("database")=="Ensembl" for p in x.get("properties",[]) if p.get("key")=="GeneId" and p.get("value","").startswith("ENSG")}
 for eid in sorted(ens):
  q="query($ensemblId:String!){target(ensemblId:$ensemblId){id approvedSymbol associatedDiseases(page:{index:0,size:100}){rows{score disease{id name}}}}}"
  obj=get("OpenTargets","target_"+eid,"https://api.platform.opentargets.org/api/v4/graphql",method="POST",json_data={"query":q,"variables":{"ensemblId":eid}},headers={"Content-Type":"application/json"})
  t=((obj or {}).get("data") or {}).get("target") or {}
  for row in ((t.get("associatedDiseases") or {}).get("rows") or []):
   d=row.get("disease") or {}
   if any(k in d.get("name","").casefold() for k in ("schizophrenia","alzheimer","cognitive")):
    ot.append({"uniprot_accession":acc,"ensembl_id":eid,"gene":t.get("approvedSymbol"),"disease_id":d.get("id"),"disease":d.get("name"),"association_score":row.get("score"),"evidence_class":"target-disease association; not chemical causation"})
out("opentargets_target_disease_associations.csv",ot)

# Literature case appraisal from abstract/source-level evidence; preserves uncertainty.
cases=[
 {"case_id":"CORE_PCP_THC","PMID":"28648819","exposure_order":"PCP once at P7; Δ9-THC sub-acute at P55–80","model":"mouse","outcomes":"NOR and Morris water maze changes; schizophrenia-related behavioral phenotypes","paper_wording":"potentiated","classification":"reported potentiation; formal synergy/additivity unclassified","limitation":"sequential developmental/adult exposure; no mixture benchmark established from abstract"},
 {"case_id":"ALT_COCAINE_ETHANOL","PMID":"14636972","exposure_order":"oral ethanol then IV cocaine, controlled crossover","model":"10 healthy adult volunteers","outcomes":"cocaethylene formation and subjective/physiological measures","paper_finding":"17±6% cocaine converted to cocaethylene; more total intoxication reported","classification":"measured PK interaction; not formal synergy/additivity","limitation":"not an AO341 endpoint; small controlled study"},
 {"case_id":"PGX_METHADONE","PMID":"38863207","exposure_order":"clinical methadone therapy; genotype evidence synthesis","model":"human clinical evidence review","outcomes":"CYP2B6-associated PK differences; clinical outcome evidence inconsistent","paper_finding":"CPIC does not support standard prescribing change based on genotype","classification":"PGx evidence, not combination interaction","limitation":"negative/uncertain clinical actionability retained"}]
out("interaction_and_pgx_case_review.csv",cases)

# Save PubMed abstracts for the fixed case set so methods/results can be reviewed from the repository.
abstracts=[]
for pmid in ("28648819","14636972","38863207"):
 x=get("PubMed","efetch_abstract_"+pmid,"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",{"db":"pubmed","id":pmid,"rettype":"abstract","retmode":"xml"})
 if isinstance(x,str): abstracts.append({"PMID":pmid,"abstract_xml":x})
out("literature_abstracts.csv",abstracts)

# Evidence table keeps assay, literature, pathway, PGx and AOP reference evidence classes separate.
evidence=[]
for x in activities:
 evidence.append({"evidence_id":"CHEMBL_ACTIVITY_"+str(x.get("activity_id")),"source_database":"ChEMBL","source_record_id":x.get("activity_id"),"case_entity":x.get("entity_id"),"subject_id":x.get("molecule_chembl_id"),"relationship":"measured assay activity","object_id":x.get("target_chembl_id"),"object_name":x.get("target_pref_name"),"evidence_class":"direct chemical assay","assay_id":x.get("assay_chembl_id"),"endpoint":x.get("standard_type"),"value":x.get("standard_value"),"unit":x.get("standard_units"),"relation":x.get("standard_relation"),"organism_tax_id":x.get("assay_tax_id"),"source_url":"https://www.ebi.ac.uk/chembl/"})
for x in ctd:
 evidence.append({"evidence_id":"CTD_"+str(x.get("query_entity"))+"_"+str(x.get("GeneID",""))+"_"+str(x.get("PubMedIDs","")),"source_database":"CTD","source_record_id":x.get("PubMedIDs",""),"case_entity":x.get("query_entity"),"subject_id":x.get("ChemicalID",""),"relationship":x.get("Interaction",""),"object_id":x.get("GeneID",""),"object_name":x.get("GeneSymbol",""),"evidence_class":"curated literature association","organism":x.get("Organism",""),"PMID":x.get("PubMedIDs",""),"source_url":"https://ctdbase.org/"})
for x in pathways:
 evidence.append({"evidence_id":"REACTOME_"+str(x["uniprot_accession"])+"_"+str(x["pathway_id"]),"source_database":"Reactome","source_record_id":x["pathway_id"],"case_entity":"target-linked protein context","subject_id":x["uniprot_accession"],"relationship":"member of pathway","object_id":x["pathway_id"],"object_name":x["pathway_name"],"evidence_class":"pathway membership","organism":x["species"],"source_url":"https://reactome.org/content/detail/"+str(x["pathway_id"]),"limitations":"Does not establish chemical perturbation or adverse outcome."})
for x in ot:
 evidence.append({"evidence_id":"OPENTARGETS_"+str(x["ensembl_id"])+"_"+str(x["disease_id"]),"source_database":"Open Targets","source_record_id":x["disease_id"],"case_entity":"gene-disease context","subject_id":x["ensembl_id"],"relationship":"target-disease association","object_id":x["disease_id"],"object_name":x["disease"],"evidence_class":x["evidence_class"],"source_url":"https://platform.opentargets.org/target/"+str(x["ensembl_id"])})
for x in pubs:
 evidence.append({"evidence_id":"PUBMED_"+x["PMID"],"source_database":"PubMed","source_record_id":x["PMID"],"case_entity":"literature record","relationship":"citation retrieved; article requires appraisal","object_name":x["title"],"evidence_class":"bibliographic record, not standalone result","PMID":x["PMID"],"DOI":x["DOI"],"source_url":x["url"]})
for x in cases:
 evidence.append({"evidence_id":"CASE_"+x["case_id"],"source_database":"PubMed / curated guideline","source_record_id":x["PMID"],"case_entity":x["case_id"],"relationship":x["classification"],"object_name":x["outcomes"],"evidence_class":"reviewed abstract/guideline summary","PMID":x["PMID"],"limitations":x["limitation"],"source_url":"https://pubmed.ncbi.nlm.nih.gov/"+x["PMID"]+"/"})
for frame,source in ((pd.read_csv(ROOT/"data/processed/aop_events.csv",dtype=str).fillna(""),"AOP-Wiki Event"),(pd.read_csv(ROOT/"data/processed/aop_kers.csv",dtype=str).fillna(""),"AOP-Wiki KER")):
 for _,x in frame.iterrows():
  evidence.append({"evidence_id":source.replace(" ","_")+"_"+str(x.get("event_id",x.get("ker_id",""))),"source_database":"AOP-Wiki","source_record_id":str(x.get("event_id",x.get("ker_id",""))),"case_entity":"AOP 12/13/48 reference; no chemical link asserted","relationship":"official AOP event/KER reference","object_name":str(x.get("event_title",x.get("ker_title",""))),"evidence_class":source,"limitations":"Use only when study species, life stage, exposure, event and direction match."})
out("evidence_table.csv",evidence)

# DB-by-DB state distinguishes zero records from access failures. Counts are local returned rows.
for row in manifest:
 if row.get("result_state")=="HTTP_SUCCESS" and row.get("record_count")==0: row["result_state"]="SUCCESS_ZERO_RECORDS"
pd.DataFrame(manifest).to_csv(TABLES/"step04_3_collection_status.csv",index=False,encoding="utf-8-sig")
counts={}
for f in PROC.glob("*.csv"):
 try:
  d=pd.read_csv(f,dtype=str).fillna("")
  counts[f.name]={"rows":len(d),"columns":len(d.columns)}
 except pd.errors.EmptyDataError:
  counts[f.name]={"rows":0,"columns":0}
summary={"retrieved_at_utc":STAMP,"case_scope":"PCP/Δ9-THC core; cocaine/ethanol alternative; methadone PGx auxiliary","request_count":len(manifest),"tables":counts,"note":"Targeted collection; API failure is not evidence that the source contains no relevant data."}
(PROC/"collection_summary.json").write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding="utf-8")
(RAW/"retrieval_manifest.json").write_text(json.dumps({"retrieved_at_utc":STAMP,"requests":manifest,"scope":"Candidate-scoped queries; no bulk source dumps"},ensure_ascii=False,indent=2),encoding="utf-8")
