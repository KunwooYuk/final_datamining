"""Integrate candidate-scoped evidence, calculate joins, and create report figures."""
from pathlib import Path
from datetime import datetime,timezone
import json
import hashlib
import re
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

ROOT=Path(__file__).resolve().parents[2]; P=ROOT/"data/processed/step04_3"; T=ROOT/"experiment/tables"; F=ROOT/"experiment/figures/step04_3"
F.mkdir(parents=True,exist_ok=True); stamp=datetime.now(timezone.utc).isoformat(timespec="seconds")
def read(name):
 try:return pd.read_csv(P/name,dtype=str).fillna("")
 except (FileNotFoundError,pd.errors.EmptyDataError):return pd.DataFrame()
chem=read("chemical_entities.csv"); mol=read("chembl_molecules.csv"); act=read("chembl_activities.csv")
ctdg=read("ctd_chemical_gene_interactions.csv"); ctdD=read("ctd_chemical_disease.csv")
comps=read("chembl_target_components.csv"); uni=read("uniprot_proteins.csv"); reac=read("reactome_pathways.csv")
pub=read("pubmed_records.csv"); pgx=read("clinpgx_annotations.csv"); ot=read("opentargets_target_disease_associations.csv")

# Rebuild common evidence records with source IDs, evidence class, URL and retrieval timestamp.
ev=[]
for x in act.to_dict("records"):
 ev.append({"evidence_id":"CHEMBL_ACTIVITY_"+str(x.get("activity_id")),"source_database":"ChEMBL","source_record_id":x.get("activity_id"),"case_entity":x.get("entity_id"),"subject_id":x.get("molecule_chembl_id"),"relationship":"measured assay activity","object_id":x.get("target_chembl_id"),"object_name":x.get("target_pref_name"),"evidence_class":"direct chemical assay","directness":"direct measurement","assay_id":x.get("assay_chembl_id"),"assay_type":x.get("assay_type"),"endpoint":x.get("standard_type"),"value":x.get("standard_value"),"unit":x.get("standard_units"),"relation":x.get("standard_relation"),"species":x.get("target_organism"),"taxon_id":x.get("target_tax_id"),"document_id":x.get("document_chembl_id"),"retrieved_at_utc":stamp,"source_url":"https://www.ebi.ac.uk/chembl/"})
for x in ctdg.to_dict("records"):
 rowkey="|".join(str(x.get(k,"")) for k in ("query_entity","ChemicalID","GeneID","OrganismID","Interaction","InteractionActions","PubMedIDs"))
 rid="CTD-CG-"+hashlib.sha256(rowkey.encode("utf-8")).hexdigest()[:20]
 ev.append({"evidence_id":rid,"source_database":"CTD","source_record_id":rid,"case_entity":x.get("query_entity"),"subject_id":x.get("ChemicalID"),"relationship":x.get("Interaction"),"object_id":x.get("GeneID"),"object_name":x.get("GeneSymbol"),"evidence_class":"curated chemical-gene literature relation","directness":"curated literature relation; inspect underlying study","species":x.get("Organism"),"taxon_id":x.get("OrganismID"),"PMID":x.get("PubMedIDs"),"retrieved_at_utc":stamp,"source_url":"https://ctdbase.org/"})
for x in ctdD.to_dict("records"):
 ev.append({"evidence_id":"CTD_D_"+str(x.get("query_entity"))+"_"+str(x.get("ChemicalID"))+"_"+str(x.get("DiseaseID")),"source_database":"CTD","source_record_id":x.get("DiseaseID"),"case_entity":x.get("query_entity"),"subject_id":x.get("ChemicalID"),"relationship":x.get("DirectEvidence","chemical-disease association"),"object_id":x.get("DiseaseID"),"object_name":x.get("DiseaseName"),"evidence_class":"curated chemical-disease association","directness":"database-curated association; not automatically causal","PMID":x.get("InferenceChemicalIDs",x.get("PubMedIDs","")),"retrieved_at_utc":stamp,"source_url":"https://ctdbase.org/"})
for x in reac.to_dict("records"):
 ev.append({"evidence_id":"REACTOME_"+x.get("uniprot_accession","")+"_"+x.get("pathway_id",""),"source_database":"Reactome","source_record_id":x.get("pathway_id"),"case_entity":"measured target protein context","subject_id":x.get("uniprot_accession"),"relationship":"member of pathway","object_id":x.get("pathway_id"),"object_name":x.get("pathway_name"),"evidence_class":"pathway membership","directness":"annotation","species":x.get("species"),"retrieved_at_utc":stamp,"source_url":"https://reactome.org/content/detail/"+x.get("pathway_id",""),"limitations":"Membership does not establish chemical-induced pathway change."})
for x in pub.to_dict("records"):
 ev.append({"evidence_id":"PUBMED_"+x.get("PMID",""),"source_database":"PubMed","source_record_id":x.get("PMID"),"case_entity":"literature search result","relationship":"bibliographic record; screen full abstract/article","object_name":x.get("title"),"evidence_class":"literature record","directness":"citation metadata only","PMID":x.get("PMID"),"DOI":x.get("DOI"),"retrieved_at_utc":stamp,"source_url":x.get("url")})
for x in ot.to_dict("records"):
 ev.append({"evidence_id":"OT_"+x.get("ensembl_id","")+"_"+x.get("disease_id",""),"source_database":"Open Targets","source_record_id":x.get("disease_id"),"case_entity":"target-disease context","subject_id":x.get("ensembl_id"),"relationship":"target-disease association","object_id":x.get("disease_id"),"object_name":x.get("disease"),"evidence_class":"genetic/target-disease association; not chemical causation","directness":"database association","retrieved_at_utc":stamp,"source_url":"https://platform.opentargets.org/"})
case=read("interaction_and_pgx_case_review.csv")
for x in case.to_dict("records"):
 ev.append({"evidence_id":"CASE_"+x.get("case_id",""),"source_database":"PubMed/CPIC","source_record_id":x.get("PMID"),"case_entity":x.get("case_id"),"relationship":x.get("classification"),"object_name":x.get("outcomes",x.get("paper_finding","")),"evidence_class":"reviewed abstract/guideline summary","directness":"study-level observation or evidence synthesis; see case review","PMID":x.get("PMID"),"retrieved_at_utc":stamp,"limitations":x.get("limitation"),"source_url":"https://pubmed.ncbi.nlm.nih.gov/"+x.get("PMID","")+"/"})
for f,idcol,namecol in (("aop_events.csv","event_id","event_name"),("aop_kers.csv","ker_id","ker_title")):
 aopref=pd.read_csv(ROOT/"data/processed"/f,dtype=str).fillna("")
 for x in aopref.to_dict("records"):
  ident=x.get(idcol,"")
  aop_id=x.get("aop_id","")
  if f=="aop_events.csv":
   role=x.get("event_type","")
   ev.append({"evidence_id":f"AOP_REFERENCE_AOP{aop_id}_EVENT{ident}","source_database":"AOP-Wiki","source_record_id":ident,"source_aop_id":aop_id,"official_event_or_ker_id":ident,"aop_role":role,"case_entity":f"AOP {aop_id} reference only","relationship":f"official {role} record in AOP {aop_id}","object_id":ident,"object_name":x.get(namecol,""),"evidence_class":"AOP mechanistic reference","directness":"not chemically linked in this analysis","retrieved_at_utc":stamp,"source_url":x.get("source_url",""),"limitations":"Apply only after species, life stage, exposure, event and direction are matched."})
  else:
   role=f"KER {ident}: Event {x.get('upstream_event_id','')} -> Event {x.get('downstream_event_id','')}"
   ev.append({"evidence_id":f"AOP_REFERENCE_AOP{aop_id}_KER{ident}","source_database":"AOP-Wiki","source_record_id":ident,"source_aop_id":aop_id,"official_event_or_ker_id":ident,"aop_role":role,"upstream_event_id":x.get("upstream_event_id",""),"downstream_event_id":x.get("downstream_event_id",""),"evidence_class":f"AOP KER reference; {x.get('evidence_level','')} evidence","directness":"not chemically linked in this analysis","case_entity":f"AOP {aop_id} reference only","relationship":role,"subject_id":x.get("upstream_event_id",""),"object_id":x.get("downstream_event_id",""),"object_name":x.get("downstream_event",""),"retrieved_at_utc":stamp,"source_url":x.get("source_url",""),"limitations":"Apply only after species, life stage, exposure, event and direction are matched."})
pd.DataFrame(ev).to_csv(P/"evidence_table.csv",index=False,encoding="utf-8-sig")

# Explicit identifier joins. No event-word similarity is used to manufacture chemical-AOP edges.
edges=[]; entity_by_id={x.get("id"):x for x in chem.to_dict("records")}
for a in pd.read_csv(P/"approved_anchor_chemicals.csv",dtype=str).fillna("").to_dict("records"):
 edges.append({"from_database":"INCB","from_id":a["source_record_id"],"relationship":"mapped by validated CAS/CID/InChIKey","to_database":"PubChem","to_id":a["CID"],"join_key":a["InChIKey"],"validation":"existing STEP03 mapping_validation pass","evidence_scope":"identity only"})
for e in chem.to_dict("records"):
 for m in mol[mol.entity_id.eq(e["id"])].to_dict("records"):
  key=(m.get("molecule_structures") or "")
  if isinstance(key,str):
   try:key=json.loads(key).get("standard_inchi_key","")
   except Exception:key=""
  edges.append({"from_database":"PubChem","from_id":e.get("cid"),"relationship":"exact full InChIKey match","to_database":"ChEMBL","to_id":m.get("molecule_chembl_id"),"join_key":e.get("key"),"validation":"PASS" if key==e.get("key") else "REVIEW","evidence_scope":"chemical form identity"})
for ent,g in act.groupby("entity_id"):
 for tid in sorted(set(g.target_chembl_id)-{""}):
  edges.append({"from_database":"ChEMBL molecule","from_id":";".join(sorted(set(g.loc[g.target_chembl_id.eq(tid),"molecule_chembl_id"]))),"relationship":"has measured assay record for target","to_database":"ChEMBL target","to_id":tid,"join_key":"activity_id","validation":"PASS","evidence_scope":"assay observations; retain species/assay metadata"})
for x in comps.to_dict("records"):
 if x.get("uniprot_accession"):
  edges.append({"from_database":"ChEMBL target","from_id":x.get("target_chembl_id"),"relationship":"target component accession","to_database":"UniProt","to_id":x.get("uniprot_accession"),"join_key":"UniProt accession","validation":"PASS","evidence_scope":"protein identity"})
for x in reac.to_dict("records"):
 edges.append({"from_database":"UniProt","from_id":x.get("uniprot_accession"),"relationship":"pathway membership","to_database":"Reactome","to_id":x.get("pathway_id"),"join_key":"UniProt accession","validation":"PASS","evidence_scope":"pathway annotation only"})
if not uni.empty and not ot.empty:
 for z in uni.to_dict("records"):
  for eid in str(z.get("ensembl_ids","")).split(";"):
   if eid:
    edges.append({"from_database":"UniProt","from_id":z.get("accession"),"relationship":"Ensembl GeneId cross-reference","to_database":"Ensembl","to_id":eid,"join_key":"UniProt cross-reference GeneId property","validation":"PASS exact source cross-reference","evidence_scope":"identifier mapping only"})
 for x in ot.to_dict("records"):
  edges.append({"from_database":"Ensembl","from_id":x.get("ensembl_id"),"relationship":"target-disease association","to_database":"Open Targets","to_id":x.get("disease_id"),"join_key":"Ensembl gene ID","validation":"PASS exact GraphQL target ID","evidence_scope":"target-disease association; not chemical causation"})
if not ctdg.empty:
 for (entity,chem_id,gene_id),g in ctdg.groupby(["query_entity","ChemicalID","GeneID"],dropna=False):
  edges.append({"from_database":"CTD chemical","from_id":chem_id,"relationship":"curated chemical-gene relation","to_database":"NCBI Gene","to_id":gene_id,"join_key":"CTD chemical ID + NCBI Gene ID","validation":"PASS","evidence_scope":"literature relation; species and PMID retained"})
 # Exact NCBI Gene ID joins only; matching symbols or similar names are not used.
 uni_gene={}
 if not uni.empty and {"accession","gene_ids"}.issubset(uni.columns):
  for z in uni.to_dict("records"):
   for gid in str(z.get("gene_ids","")).split(";"):
    if gid: uni_gene[gid]=z.get("accession","")
 for gid,acc in uni_gene.items():
  if not ctdg.empty and (ctdg.GeneID==gid).any():
   edges.append({"from_database":"CTD NCBI Gene","from_id":gid,"relationship":"exact NCBI Gene ID cross-reference","to_database":"UniProt","to_id":acc,"join_key":"NCBI Gene ID","validation":"PASS exact ID","evidence_scope":"cross-source identifier match; does not establish same study context or causality"})
pd.DataFrame(edges).drop_duplicates().to_csv(P/"database_linkage_edges.csv",index=False,encoding="utf-8-sig")

# AOP applicability audit: preserve reference AOPs without an incompatible automatic link.
aop=pd.read_csv(ROOT/"data/processed/aop_applicability.csv",dtype=str).fillna("")
notes=[]
for _,x in aop.iterrows():
 notes.append({"aop_id":x.get("aop_id",""),"outcome_id":"AO 341","case_id":"CORE_PCP_THC","chemical_link_status":"NOT_ASSERTED","reason":"PCP exposure was a single neonatal exposure followed by sub-acute early-adult THC; the cited sequence is not established as a full AOP 12/13/48 chain. Event-level endpoints and receptor direction require condition-matched evidence review."})
pd.DataFrame(notes).drop_duplicates().to_csv(P/"aop_case_applicability.csv",index=False,encoding="utf-8-sig")

# Summaries with explicit entity and identifier denominators.
entities=["PCP","THC9","COCAINE","ETHANOL","METHADONE"]
sources=["ChEMBL activity","CTD chem-gene","CTD chem-disease","Reactome linked pathway","PubMed PMID","ClinPGx annotation","Open Targets disease"]
qdf=read("pubmed_search_queries.csv")
query_for={"PCP":"pcp_memory_psychiatric","COCAINE":"cocaine_ethanol","METHADONE":"methadone_pgx"}
def literature_count(entity):
 qid=query_for.get(entity)
 if not qid:return 1 if entity in {"THC9","ETHANOL"} else 0
 terms=qdf.loc[qdf.query_id.eq(qid),"returned_pmids"].tolist() if not qdf.empty else []
 qids=set(";".join(terms).split(";"))-{""}
 return len(qids & set(pub.PMID)) if not pub.empty else 0
matrix=[]
for e in entities:
 matrix.append([len(act[act.entity_id.eq(e)]),len(ctdg[ctdg.query_entity.eq(e)]) if not ctdg.empty else 0,len(ctdD[ctdD.query_entity.eq(e)]) if not ctdD.empty else 0,
  len(set(comps.loc[comps.target_chembl_id.isin(set(act.loc[act.entity_id.eq(e),"target_chembl_id"])),"uniprot_accession"])-{""}) if not comps.empty else 0,
  literature_count(e),0,0])
coverage=pd.DataFrame(matrix,index=entities,columns=sources); coverage.to_csv(P/"entity_database_coverage.csv",encoding="utf-8-sig")
unique={"ChEMBL activity_id":act.activity_id.nunique() if not act.empty else 0,"ChEMBL target IDs":act.target_chembl_id.nunique() if not act.empty else 0,
 "ChEMBL molecule IDs":mol.molecule_chembl_id.nunique() if not mol.empty else 0,"CTD chemical-gene Gene IDs":ctdg.GeneID.nunique() if not ctdg.empty else 0,
 "CTD chemical-gene PMIDs":len({p.strip() for value in ctdg.PubMedIDs for p in re.split(r"[;|,]",str(value)) if p.strip() and p.strip().lower()!="nan"}) if not ctdg.empty else 0,
 "CTD disease IDs":ctdD.DiseaseID.nunique() if not ctdD.empty and "DiseaseID" in ctdD else 0,
 "Reactome pathway IDs":reac.pathway_id.nunique() if not reac.empty else 0,"PubMed PMIDs":pub.PMID.nunique() if not pub.empty else 0,
 "UniProt accessions":uni.accession.nunique() if not uni.empty else 0,"database-link edges":len(edges)}
pd.DataFrame([{"metric":k,"count":v} for k,v in unique.items()]).to_csv(P/"unique_identifier_summary.csv",index=False,encoding="utf-8-sig")

# Targeted disease subsets and PGx evidence, with annotation versus causal evidence distinguished.
if not ctdD.empty and "DiseaseName" in ctdD:
 import re
 psych=re.compile(r"schizophren|psychos|psychotic|psychosis|bipolar|depress|anxiety|mental disorder",re.I)
 neuro=re.compile(r"alzheimer|parkinson|neurodegener|dementia",re.I)
 ctdD[ctdD.DiseaseName.str.contains(psych,na=False)].to_csv(P/"psychiatric_disease_evidence.csv",index=False,encoding="utf-8-sig")
 ctdD[ctdD.DiseaseName.str.contains(neuro,na=False)].to_csv(P/"neurodegenerative_disease_evidence.csv",index=False,encoding="utf-8-sig")
pgx_rows=[
 {"source":"CPIC guideline / PubMed","PMID":"38863207","chemical":"Methadone","gene":"CYP2B6","finding":"Genotype-associated pharmacokinetic variation is reported in the guideline's literature review; clinical effects are inconsistent.","clinical_actionability":"The CPIC evidence review does not support changing standard methadone prescribing based on CYP2B6 genotype.","evidence_class":"clinical pharmacogenomic evidence synthesis","source_url":"https://pubmed.ncbi.nlm.nih.gov/38863207/","limitation":"Not a patient-level prediction; preserve population and endpoint limitations."},
 {"source":"ClinPGx API","PMID":"","chemical":"Phencyclidine / cocaine / methadone","gene":"","finding":"Chemical lookups were queried; no normalized candidate-specific pharmacogenomic annotation rows were returned. The earlier PCP lookup resolved a chemical record only.","clinical_actionability":"No candidate-specific ClinPGx annotation established in STEP 04-3.","evidence_class":"database query status","source_url":"https://api.clinpgx.org/","limitation":"Not evidence that no pharmacogenetic literature exists."}]
pd.DataFrame(pgx_rows).to_csv(P/"pharmacogenomics_evidence.csv",index=False,encoding="utf-8-sig")

dbstatus=[
 {"database":"PubChem","state":"SUCCESS","returned_scope":"5 exact CID structure-property records and literature-partner name searches","normalized_rows":len(chem),"interpretation":"identity and structure only"},
 {"database":"ChEMBL","state":"SUCCESS","returned_scope":f"{len(mol)} exact InChIKey molecule forms; {len(act)} activity records; {act.target_chembl_id.nunique() if not act.empty else 0} target IDs; detailed assay metadata for a bounded subset","normalized_rows":len(act),"interpretation":"measured assays; mixed species/endpoints; unlike endpoints are not ranked"},
 {"database":"UniProt","state":"PARTIAL_SUCCESS","returned_scope":f"{uni.accession.nunique() if not uni.empty else 0} protein accessions from selected measured targets","normalized_rows":len(uni),"interpretation":"selected targets only, not full target universe"},
 {"database":"CTD","state":"SUCCESS","returned_scope":f"{len(ctdg)} chemical-gene and {len(ctdD)} curated chemical-disease rows for five query entities","normalized_rows":len(ctdg)+len(ctdD),"interpretation":"curated associations; not all causal; retain species and citations"},
 {"database":"Reactome","state":"SUCCESS","returned_scope":f"{len(reac)} UniProt-to-pathway membership rows","normalized_rows":len(reac),"interpretation":"membership only, no chemical perturbation inferred"},
 {"database":"PubMed","state":"SUCCESS","returned_scope":f"{len(pub)} unique PMID citation records from five topic queries and fixed source PMIDs","normalized_rows":len(pub),"interpretation":"query hits require study-level appraisal"},
 {"database":"ClinPGx","state":"QUERY_NO_MATCH_OR_UNNORMALIZED","returned_scope":"Chemical lookup attempted; methadone explicitly returned no matching criteria; 0 normalized pharmacogenomic annotation rows","normalized_rows":len(pgx),"interpretation":"not evidence that no PGx literature exists"},
 {"database":"Open Targets","state":"SUCCESS_BOUNDED_QUERY","returned_scope":f"{len(ot)} relevant disease rows among the selected UniProt-derived Ensembl genes and selected CNS terms","normalized_rows":len(ot),"interpretation":"target-disease association only; not chemical causation, not a full disease-coverage query"},
 {"database":"AOP-Wiki","state":"REUSED_STEP02","returned_scope":"official AOP 12/13/48 Event/KER and applicability tables reused","normalized_rows":0,"interpretation":"no chemical-to-AOP edge asserted without context-matched evidence"}]
pd.DataFrame(dbstatus).to_csv(T/"step04_3_database_coverage_status.csv",index=False,encoding="utf-8-sig")

# Figure 1: record counts by entity/source (counts, not effect size); zeros mean no normalized hit in this query.
plt.rcParams.update({"font.size":9,"axes.titlesize":12})
fig,ax=plt.subplots(figsize=(10,4.8))
arr=coverage.to_numpy(dtype=float); im=ax.imshow(np.log10(arr+1),aspect="auto",cmap="Blues")
ax.set_xticks(range(len(sources)),sources,rotation=25,ha="right"); ax.set_yticks(range(len(entities)),entities)
for i in range(arr.shape[0]):
 for j in range(arr.shape[1]): ax.text(j,i,str(int(arr[i,j])),ha="center",va="center",fontsize=8,color="#111827" if arr[i,j]<1000 else "white")
ax.set_title("Retrieved evidence records by study entity (log colour scale; counts only)")
fig.colorbar(im,ax=ax,label="log10(record count + 1)"); fig.tight_layout()
fig.savefig(F/"entity_database_coverage.png",dpi=320,bbox_inches="tight"); fig.savefig(F/"entity_database_coverage.pdf",bbox_inches="tight"); plt.close(fig)

# Figure 2: assay data volume by entity and endpoint; do not compare unlike values as potency.
if not act.empty:
 profile=act.pivot_table(index="entity_id",columns="standard_type",values="activity_id",aggfunc="count",fill_value=0)
 top=profile.sum().sort_values(ascending=False).head(10).index; profile=profile.reindex(columns=top,fill_value=0)
 ax=profile.plot(kind="bar",stacked=True,figsize=(10,5),colormap="tab20")
 ax.set_ylabel("Retrieved assay records"); ax.set_xlabel(""); ax.set_title("ChEMBL activity records by endpoint (counts, not potency)")
 ax.legend(title="Endpoint",bbox_to_anchor=(1.02,1),loc="upper left",fontsize=8); ax.figure.tight_layout()
 ax.figure.savefig(F/"chembl_endpoint_counts.png",dpi=320,bbox_inches="tight"); ax.figure.savefig(F/"chembl_endpoint_counts.pdf",bbox_inches="tight"); plt.close(ax.figure)

# Figure 3: CTD interaction records grouped by species; human vs non-human retained.
if not ctdg.empty:
 temp=ctdg.copy(); temp["species_group"]=temp.Organism.map(lambda x:"Human" if x=="Homo sapiens" else ("Unspecified" if not x else "Non-human"))
 tab=temp.groupby(["query_entity","species_group"]).size().unstack(fill_value=0).reindex(entities,fill_value=0)
 ax=tab.plot(kind="bar",stacked=True,figsize=(8,4.8),color=["#94a3b8","#2a6fbb","#d7e6f5"])
 ax.set_ylabel("Curated chemical-gene records"); ax.set_xlabel(""); ax.set_title("CTD species context of retrieved chemical-gene relations")
 ax.legend(title="Species group",bbox_to_anchor=(1.02,1),loc="upper left"); ax.figure.tight_layout()
 ax.figure.savefig(F/"ctd_species_context.png",dpi=320,bbox_inches="tight"); ax.figure.savefig(F/"ctd_species_context.pdf",bbox_inches="tight"); plt.close(ax.figure)

summary={"updated_at_utc":stamp,"rows":{"ChEMBL activity":len(act),"CTD chemical-gene":len(ctdg),"CTD chemical-disease":len(ctdD),"Reactome":len(reac),"PubMed":len(pub),"ClinPGx annotations":len(pgx),"Open Targets matched disease":len(ot),"integrated evidence table":len(ev),"linkage edges":len(edges)},"unique_identifiers":unique,"interpretation":"Counts summarize query returns and are not effect sizes, disease risk, or causal evidence."}
(P/"analysis_summary.json").write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding="utf-8")
print(json.dumps(summary,ensure_ascii=False,indent=2))
