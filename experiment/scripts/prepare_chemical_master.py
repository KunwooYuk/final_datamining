"""Reproducible audit of the supplied INCB-PubChem crosswalk.

Run: python experiment/scripts/prepare_chemical_master.py
Source workbook is read-only. Candidate lookups never auto-fill a missing CID.
"""
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote
import argparse, json, re, time

import matplotlib.pyplot as plt
import pandas as pd
import requests

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data/raw/incb"
PUBRAW = ROOT / "data/raw/pubchem"
OUT = ROOT / "data/processed"
TABLES = ROOT / "experiment/tables"
FIGS = ROOT / "experiment/figures"
XLSX = RAW / "INCB_PubChem_대조표.xlsx"
BASE = "https://pubchem.ncbi.nlm.nih.gov/rest/pug"
PROPS = "Title,IUPACName,MolecularFormula,SMILES,ConnectivitySMILES,InChIKey,InChI"

# Workbook layout is stable; position-based access avoids locale/Excel header issues.
IDX = {"code":0,"schedule":1,"name":2,"other_names":3,"cas":4,"chemical_name":5,
       "pdf_page":6,"source_iupac":7,"formula":8,"mw":9,"smiles":10,
       "inchikey":11,"inchi":12,"cid":13,"pubchem_url":14,"mapping_method":15,
       "query_key":16,"review_note":17}

def save_csv(df, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False, encoding="utf-8-sig")

def load_source():
    blocks=[]
    for list_name, sheet_idx in [("Yellow",0),("Green",1)]:
        d=pd.read_excel(XLSX, sheet_name=sheet_idx, dtype=object)
        if d.shape[1] < 18: raise ValueError(f"Expected 18 crosswalk columns; found {d.shape[1]}")
        d["source_list"]=list_name
        d["source_file"]=XLSX.relative_to(ROOT).as_posix()
        d["source_sheet_index"]=sheet_idx
        d["source_excel_row"]=range(2,len(d)+2)
        d["source_record_id"]=[f"{list_name}:{d.iloc[i,IDX['code']]}:{d.iloc[i,IDX['schedule']]}:{i+2}" for i in range(len(d))]
        for k in ("code","schedule","name","other_names","cas","chemical_name","source_iupac","formula","smiles","inchikey","inchi","pubchem_url","mapping_method","query_key","review_note"):
            c=d.columns[IDX[k]]
            d[c]=d[c].map(lambda x: pd.NA if pd.isna(x) or str(x).strip()=="" else str(x).strip())
        d["source_cid_numeric"]=pd.to_numeric(d.iloc[:,IDX["cid"]],errors="coerce").astype("Int64")
        blocks.append(d)
    return pd.concat(blocks,ignore_index=True)

def get_json(session,url):
    last={"url":url,"status":None,"json":None,"error":None}
    for attempt in range(3):
        try:
            r=session.get(url,timeout=45); last["status"]=r.status_code
            try: last["json"]=r.json()
            except ValueError: last["error"]=r.text[:500]
            if r.status_code in (429,500,502,503,504): time.sleep(2**attempt); continue
            time.sleep(.27); return last
        except requests.RequestException as e:
            last["error"]=repr(e); time.sleep(2**attempt)
    time.sleep(.27); return last

def retrieve(src, stamp):
    PUBRAW.mkdir(parents=True,exist_ok=True)
    s=requests.Session(); s.headers["User-Agent"]="INCB-course-project/1.0 (reproducible crosswalk audit)"
    cids=sorted(int(x) for x in src["source_cid_numeric"].dropna().unique())
    props={}; rns={}; prop_raw=[]; xref_raw=[]; failures=[]
    for j in range(0,len(cids),40):
        ids=",".join(map(str,cids[j:j+40]))
        p=get_json(s,f"{BASE}/compound/cid/{ids}/property/{PROPS}/JSON"); prop_raw.append(p)
        if p["status"]==200 and p["json"]:
            for x in p["json"].get("PropertyTable",{}).get("Properties",[]): props[int(x["CID"])]=x
        else: failures.append({"kind":"properties","status":p["status"],"url":p["url"]})
        x=get_json(s,f"{BASE}/compound/cid/{ids}/xrefs/RN/JSON"); xref_raw.append(x)
        if x["status"]==200 and x["json"]:
            for item in x["json"].get("InformationList",{}).get("Information",[]): rns[int(item["CID"])]=item.get("RN",[])
        elif x["status"] not in (400,404): failures.append({"kind":"RN_xrefs","status":x["status"],"url":x["url"]})
    candidates=[]
    missing=src[src["source_cid_numeric"].isna()]
    for _,row in missing.iterrows():
        cas=row.iloc[IDX["cas"]]; chem=row.iloc[IDX["chemical_name"]]; name=row.iloc[IDX["name"]]
        query=str(cas).strip() if pd.notna(cas) and str(cas).strip() else str(chem if pd.notna(chem) else name).strip()
        qtype="CAS" if pd.notna(cas) and str(cas).strip() else "full_name"
        ans=get_json(s,f"{BASE}/compound/name/{quote(query,safe='')}/cids/JSON") if query else {"status":None,"json":{},"url":None,"error":"no query"}
        candidates.append({"source_record_id":row["source_record_id"],"query_type":qtype,"query":query,"status":ans["status"],"url":ans["url"],"cids":(ans["json"] or {}).get("IdentifierList",{}).get("CID",[]),"response":ans["json"],"error":ans["error"]})
    for name,obj in [(f"properties_{stamp}.json",prop_raw),(f"cas_xrefs_{stamp}.json",xref_raw),(f"candidate_lookups_{stamp}.json",candidates)]:
        (PUBRAW/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding="utf-8")
    manifest={"retrieved_utc":stamp,"service":BASE,"unique_source_cids":len(cids),"candidate_searches_for_missing_CID_rows":len(candidates),"resolved_property_records":len(props),"failures":failures,"rate":"Sequential requests, >=0.27 sec apart; exponential retry on 429/5xx","properties":PROPS.split(",")}
    (PUBRAW/f"retrieval_manifest_{stamp}.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding="utf-8")
    return props,rns,{x["source_record_id"]:x for x in candidates},manifest

def reuse_latest_api():
    """Rebuild tables/figures from the latest archived PUG REST responses."""
    manifests=sorted(PUBRAW.glob("retrieval_manifest_*.json"))
    if not manifests: raise FileNotFoundError("No archived PubChem manifest exists")
    manifest_path=manifests[-1]; stamp=manifest_path.stem.removeprefix("retrieval_manifest_")
    def read(stem): return json.loads((PUBRAW/f"{stem}_{stamp}.json").read_text(encoding="utf-8"))
    props={}; rns={}
    for response in read("properties"):
        for x in (response.get("json") or {}).get("PropertyTable",{}).get("Properties",[]): props[int(x["CID"])]=x
    for response in read("cas_xrefs"):
        for x in (response.get("json") or {}).get("InformationList",{}).get("Information",[]): rns[int(x["CID"])]=x.get("RN",[])
    candidates={x["source_record_id"]:x for x in read("candidate_lookups")}
    return props,rns,candidates,json.loads(manifest_path.read_text(encoding="utf-8")),stamp

def flags_for(row):
    txt=" ".join(str(row.iloc[IDX[k]]) for k in ("name","other_names","chemical_name","review_note") if pd.notna(row.iloc[IDX[k]])).lower()
    f=[]
    if re.search(r"poppy straw|poppy|opium|concentrate|\bcps\b|extract|tincture|mixture|preparation|plant|cannabis resin",txt): f.append("plant_mixture_or_reporting_scope")
    if re.search(r"isomer|stereochemical|cis[- ]|trans[- ]|racemic|variants",txt): f.append("isomer_or_stereochemistry_scope")
    if re.search(r"hydrochloride|hydrobromide|sulfate|sulphate|tartrate|maleate|fumarate|citrate|phosphate|besylate|mesylate|oxalate",txt): f.append("salt_form_review")
    note=row.iloc[IDX["review_note"]]
    if pd.notna(note) and str(note).strip(): f.append("source_review_note_present")
    return f or ["named_entity_candidate"]

def enrich(src,props,rns,candidates,stamp):
    out=[]; val=[]; cids=src["source_cid_numeric"].dropna().astype(int).tolist(); counts=Counter(cids)
    for _,row in src.iterrows():
        cid=int(row["source_cid_numeric"]) if pd.notna(row["source_cid_numeric"]) else None
        p=props.get(cid,{}) if cid else {}; rn=rns.get(cid,[]) if cid else []
        cas=row.iloc[IDX["cas"]]; cas=str(cas).strip() if pd.notna(cas) else ""
        ik=row.iloc[IDX["inchikey"]]; ik=str(ik).strip().upper() if pd.notna(ik) else ""
        apiik=str(p.get("InChIKey","")).upper(); casmatch=(cas in rn) if cas and p else None; ikmatch=(ik==apiik) if ik and apiik else None
        f=flags_for(row); cand=candidates.get(row["source_record_id"],{}); candids=cand.get("cids",[])
        status="CID_not_supplied" if cid is None else "CID_not_returned_by_PUG_REST" if not p else "structure_identifier_conflict" if ikmatch is False else "CID_and_CAS_RN_match" if casmatch else "CID_CAS_not_in_RN_xrefs" if cas and not casmatch else "CID_and_InChIKey_match" if ikmatch else "CID_resolved_not_fully_crosschecked"
        reasons=[]
        if cid is None: reasons.append("No source CID; exploratory candidates are not auto-assigned")
        if ikmatch is False: reasons.append("Source InChIKey differs from live PubChem InChIKey")
        if cas and casmatch is False: reasons.append("CAS absent from this CID RN xref response; absence alone is not proof of mismatch")
        if f[0]!="named_entity_candidate": reasons.append("Entry scope may not represent one single structure")
        if cid and counts[cid]>1: reasons.append("CID occurs in multiple INCB rows; preserve schedules and inspect scope")
        note=row.iloc[IDX["review_note"]]
        if pd.notna(note) and str(note).strip(): reasons.append(str(note))
        if f[0]!="named_entity_candidate": f.append("manual_scope_review")
        if cid and counts[cid]>1: f.append("CID_shared_across_INCB_rows")
        enriched=row.to_dict(); enriched.update({"source_record_id":row["source_record_id"],"source_list":row["source_list"],"source_file":row["source_file"],"source_excel_row":row["source_excel_row"],"record_type_flags":";".join(f),"pubchem_retrieved_cid":p.get("CID"),"pubchem_title":p.get("Title"),"pubchem_iupac_name":p.get("IUPACName"),"pubchem_formula":p.get("MolecularFormula"),"pubchem_connectivity_smiles":p.get("ConnectivitySMILES"),"pubchem_smiles":p.get("SMILES"),"pubchem_inchikey":p.get("InChIKey"),"pubchem_inchi":p.get("InChI"),"pubchem_CAS_RN_xrefs":";".join(rn),"candidate_CIDs_not_auto_assigned":";".join(map(str,candids)),"pug_retrieved_utc":stamp})
        out.append(enriched)
        val.append({"source_record_id":row["source_record_id"],"source_list":row["source_list"],"source_excel_row":row["source_excel_row"],"ids_code":row.iloc[IDX["code"]],"schedule":row.iloc[IDX["schedule"]],"source_name":row.iloc[IDX["name"]],"source_chemical_name":row.iloc[IDX["chemical_name"]],"source_CAS":cas or None,"source_CID":cid,"source_mapping_method":row.iloc[IDX["mapping_method"]],"source_query_key":row.iloc[IDX["query_key"]],"source_review_note":note,"PubChem_CID_returned":p.get("CID"),"CAS_in_PubChem_RN_xrefs":casmatch,"source_vs_PubChem_InChIKey_match":ikmatch,"PubChem_IUPACName":p.get("IUPACName"),"PubChem_InChIKey":p.get("InChIKey"),"mapping_validation_status":status,"record_type_flags":";".join(f),"candidate_CIDs_not_assigned":";".join(map(str,candids)),"review_required":bool(reasons),"review_reasons":" | ".join(reasons),"source_url":f"https://pubchem.ncbi.nlm.nih.gov/compound/{cid}" if cid else None})
    return pd.DataFrame(out),pd.DataFrame(val)

def create_outputs(master,val,src,manifest):
    OUT.mkdir(parents=True,exist_ok=True); TABLES.mkdir(parents=True,exist_ok=True); FIGS.mkdir(parents=True,exist_ok=True)
    save_csv(master,OUT/"chemical_master.csv"); save_csv(val,OUT/"mapping_validation.csv")
    queue=val[val.review_required].copy()
    def primary_category(row):
        flags=str(row.record_type_flags); status=str(row.mapping_validation_status)
        if status=="CID_not_supplied": return "CID missing; candidate search returned none"
        if status=="CID_CAS_not_in_RN_xrefs": return "CAS absent from PubChem RN xrefs"
        if "plant_mixture_or_reporting_scope" in flags: return "Plant/material/reporting scope"
        if "isomer_or_stereochemistry_scope" in flags: return "Isomer/stereochemistry scope"
        if "salt_form_review" in flags: return "Salt form"
        if "CID_shared_across_INCB_rows" in flags: return "CID reused across INCB rows"
        if "source_review_note_present" in flags: return "Source review note"
        return "Other manual review"
    queue["primary_review_category"]=queue.apply(primary_category,axis=1)
    queue["record_disposition"]="manual_review_pending_not_excluded"; queue["queue_note"]="Review queue only; source row retained in chemical_master.csv; not an exclusion from the dataset"
    save_csv(queue,OUT/"manual_review_queue.csv")
    rows=[]
    for group,d in [(n,master[master.source_list==n]) for n in ["Yellow","Green"]]+[("Overall",master)]:
        for metric,count in [("source_INCB_records",len(d)),("records_with_source_CID",int(d.iloc[:,IDX["cid"]].notna().sum())),("records_missing_source_CID",int(d.iloc[:,IDX["cid"]].isna().sum())),("unique_source_CIDs",int(d["source_cid_numeric"].nunique())),("records_with_CAS",int(d.iloc[:,IDX["cas"]].notna().sum())),("unique_INCB_ID_codes",int(d.iloc[:,IDX["code"]].nunique())),("rows_retained_in_master",len(d)),("rows_needing_review",int(val[val.source_list==group].review_required.sum()) if group!="Overall" else int(val.review_required.sum()))]: rows.append({"list":group,"metric":metric,"count":count})
    # Exact source label totals, kept separate from independent PUG REST checks.
    for label,count in master.iloc[:,IDX["mapping_method"]].fillna("Unspecified").value_counts().items():
        rows.append({"list":"Overall","metric":f"source_mapping_method::{label}","count":int(count)})
    for metric,count in [("source_CAS_present",int(master.iloc[:,IDX["cas"]].notna().sum())),("unique_source_CAS",int(master.iloc[:,IDX["cas"]].dropna().nunique())),("rows_with_PUG_CAS_RN_match",int((val.mapping_validation_status=="CID_and_CAS_RN_match").sum())),("rows_with_PUG_InChIKey_match_and_CAS_unavailable",int((val.mapping_validation_status=="CID_and_InChIKey_match").sum())),("rows_with_CAS_not_in_PUG_RN_xrefs",int((val.mapping_validation_status=="CID_CAS_not_in_RN_xrefs").sum())),("records_in_repeated_CID_groups",int(val.source_CID.dropna().map(val.source_CID.value_counts()).gt(1).sum())),("unique_CIDs",int(master.source_cid_numeric.nunique())),("rows_requiring_manual_review",int(val.review_required.sum())),("full_row_duplicates",int(master.duplicated().sum()))]:
        rows.append({"list":"Overall","metric":metric,"count":count})
    for category,count in queue.primary_review_category.value_counts().items():
        rows.append({"list":"Overall","metric":f"primary_review_category::{category}","count":int(count)})
    for flag,count in queue.record_type_flags.fillna("").str.get_dummies(";").sum().items():
        if flag and flag!="named_entity_candidate": rows.append({"list":"Overall","metric":f"overlapping_review_flag::{flag}","count":int(count)})
    save_csv(pd.DataFrame(rows),TABLES/"data_quality_summary.csv")
    criteria=[
      ("Identity confidence","Source identifiers agree across CAS RN, CID-returned structure and InChIKey; review salt, stereochemistry, mixture and scope","Hold if source/PubChem InChIKey conflicts; do not accept CID existence alone"),
      ("Public data coverage","At least one relevant target/activity or mechanistic record can be retrieved from a documented public database","Record database, identifier, query date and absent coverage; do not infer no biology from no result"),
      ("Literature verification","Relevant primary study or authoritative source supports the proposed chemical-biology relationship","Hold claims lacking a traceable paper/record; distinguish direct experiment from inference"),
      ("Cross-database linkage","Stable identifiers allow traceable chemical-target-gene-pathway-AOP mapping","Prefer CID/InChIKey, UniProt and official Event/KER IDs; document ambiguous mappings"),
      ("AOP context fit","Evidence fits AOP-specific life stage, exposure duration and receptor direction","AOP12/13: developmental context; AOP48: adult context; chronic vs transient and agonist/antagonist direction must match source; one target alone is insufficient"),
      ("Reproducibility","Raw source, API snapshot, code, retrieval time and review decision are retained","Exclude from final candidate shortlist if identity/evidence cannot be independently checked; keep row in master and review queue"),
      ("Explicit scope exclusion","Not used to rank toxicity, choose harmful mixtures, or predict synergy","Plant/mixed/reporting scope, unresolved isomer/salt and unresolved identifier conflicts remain manual review; no auto-delete")]
    save_csv(pd.DataFrame(criteria,columns=["criterion","include_or_assess","hold_or_exclude_rule"]),TABLES/"selection_criteria.csv")
    # Non-exclusive review categories are deliberately counted by flag.
    fig,axs=plt.subplots(2,3,figsize=(15,8.5)); fig.suptitle("INCB–PubChem Crosswalk: Data Quality Audit",fontsize=16,fontweight="bold")
    colors=["#3B82F6","#22A06B"]
    ax=axs[0,0]; groups=["Yellow","Green"]
    yes=[int((master.source_list==g).mul(master.iloc[:,IDX["cid"]].notna()).sum()) for g in groups]
    no=[int((master.source_list==g).mul(master.iloc[:,IDX["cid"]].isna()).sum()) for g in groups]
    ax.bar(groups,yes,color=colors); ax.bar(groups,no,bottom=yes,color="#D1D5DB"); ax.set_title("Source CID availability"); ax.set_ylabel("INCB list rows"); ax.legend(["CID supplied","CID missing"],fontsize=8)
    ax=axs[0,1]; identifiers=[("CAS",IDX["cas"]),("CID",IDX["cid"]),("SMILES",IDX["smiles"]),("InChIKey",IDX["inchikey"]),("InChI",IDX["inchi"]),("IUPAC",IDX["source_iupac"])]
    rates=[100*master.iloc[:,i].isna().mean() for _,i in identifiers]; ax.bar([x[0] for x in identifiers],rates,color="#64748B"); ax.set_ylim(0,100); ax.set_title("Missing identifier fields"); ax.set_ylabel("Missing rows (%)"); ax.tick_params(axis="x",labelsize=9); plt.setp(ax.get_xticklabels(),rotation=40,ha="right")
    ax=axs[0,2]; raw_methods=master.iloc[:,IDX["mapping_method"]].fillna("Unspecified"); method_groups={"High (CAS)":int(raw_methods.astype(str).str.startswith("High").sum()),"Medium (name/synonym)":int(raw_methods.astype(str).str.startswith("Medium").sum()),"No match":int(raw_methods.astype(str).eq("No match").sum()),"Other/blank":int((~(raw_methods.astype(str).str.startswith(("High","Medium"))|raw_methods.astype(str).eq("No match"))).sum())}; ax.barh(list(method_groups),list(method_groups.values()),color="#8B5CF6"); ax.invert_yaxis(); ax.set_title("Source mapping confidence labels"); ax.set_xlabel("Rows")
    ax=axs[1,0]; labels=["Source records","Unique INCB codes","Master rows retained"]; nums=[len(master),int(master.iloc[:,IDX["code"]].nunique()),len(master)]; ax.bar(labels,nums,color=["#64748B","#F59E0B","#22A06B"]); ax.set_title("Records retained vs code count"); ax.tick_params(axis="x",labelsize=9); plt.setp(ax.get_xticklabels(),rotation=25,ha="right"); ax.set_ylabel("Count")
    ax=axs[1,1]; flag_counts=Counter()
    for s in val.record_type_flags.fillna(""):
        for f in s.split(";"):
            if f and f!="named_entity_candidate": flag_counts[f]+=1
    top=flag_counts.most_common(7); ax.barh([x[0].replace("_"," ") for x in top],[x[1] for x in top],color="#EF8354"); ax.invert_yaxis(); ax.set_title("Review flag counts (non-exclusive)"); ax.set_xlabel("INCB rows")
    axs[1,2].axis("off"); axs[1,2].text(0,1,"Interpretation\n\nRows are list/schedule records, not unique compounds.\n\nRepeated CID, schedule rows, or absent CAS xrefs require review; they are not automatically errors.\n\nNo toxicity ranking or compound selection was performed.\n\nSource mapping labels are not independent validation.",va="top",fontsize=11,linespacing=1.5)
    fig.tight_layout(rect=[0,0,1,.95])
    fig.savefig(FIGS/"chemical_data_quality_dashboard.png",dpi=360,bbox_inches="tight"); fig.savefig(FIGS/"chemical_data_quality_dashboard.svg",bbox_inches="tight"); fig.savefig(FIGS/"chemical_data_quality_dashboard.pdf",bbox_inches="tight"); plt.close(fig)

def main():
    parser=argparse.ArgumentParser(); parser.add_argument("--reuse-latest-api",action="store_true",help="Use archived PubChem JSON without making network requests"); args=parser.parse_args()
    src=load_source()
    if args.reuse_latest_api: props,rns,cands,manifest,stamp=reuse_latest_api()
    else:
        stamp=datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ"); props,rns,cands,manifest=retrieve(src,stamp)
    master,val=enrich(src,props,rns,cands,stamp); create_outputs(master,val,src,manifest)
    print(f"source_rows={len(src)}; yellow={(src.source_list=='Yellow').sum()}; green={(src.source_list=='Green').sum()}; source_CID={src.source_cid_numeric.notna().sum()}; unique_source_CIDs={src.source_cid_numeric.nunique()}; master={len(master)}; review_queue={val.review_required.sum()}; resolved_PUG={manifest['resolved_property_records']}; candidate_lookups={manifest['candidate_searches_for_missing_CID_rows']}; API_failures={len(manifest['failures'])}")

if __name__=="__main__": main()
