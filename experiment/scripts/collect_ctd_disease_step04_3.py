"""Collect candidate-scoped CTD curated chemical-disease associations."""
import csv,json,requests
from pathlib import Path
from datetime import datetime,timezone
import pandas as pd
ROOT=Path(__file__).resolve().parents[2]; RAW=ROOT/"data/raw/step04_3/ctd_disease"; OUT=ROOT/"data/processed/step04_3/ctd_chemical_disease.csv"
RAW.mkdir(parents=True,exist_ok=True); s=requests.Session(); s.headers.update({"User-Agent":"INCB-AO341 educational project/1.0"})
entities=[("PCP","Phencyclidine"),("COCAINE","Cocaine"),("METHADONE","Methadone"),("THC9","Delta-9-tetrahydrocannabinol"),("ETHANOL","Ethanol")]
rows=[]; status=[]; stamp=datetime.now(timezone.utc).isoformat(timespec="seconds")
for key,name in entities:
 try:
  r=s.post("https://ctdbase.org/tools/batchQuery.go?q",data={"inputType":"chem","inputTerms":name,"report":"diseases_curated","outputOption":"outputToBrowserOption","format":"tsv","action":"submit"},timeout=25)
  (RAW/(key+".tsv")).write_bytes(r.content)
  if r.ok:
   parsed=list(csv.DictReader([x for x in r.text.splitlines() if x.strip()],delimiter="\t"))
   rows.extend({"query_entity":key,**x} for x in parsed)
   status.append({"source":"CTD","query_id":key+"_diseases_curated","http_status":r.status_code,"status":"SUCCESS" if parsed else "SUCCESS_ZERO_RECORDS","rows":len(parsed),"retrieved_at_utc":stamp})
  else: status.append({"source":"CTD","query_id":key+"_diseases_curated","http_status":r.status_code,"status":"HTTP_ERROR","rows":"","retrieved_at_utc":stamp})
 except Exception as e:
  (RAW/(key+".error.txt")).write_text(str(e),encoding="utf-8"); status.append({"source":"CTD","query_id":key+"_diseases_curated","http_status":"","status":"ACCESS_FAILURE","error":str(e),"retrieved_at_utc":stamp})
pd.DataFrame(rows).to_csv(OUT,index=False,encoding="utf-8-sig")
pd.DataFrame(status).to_csv(ROOT/"experiment/tables/step04_3_ctd_disease_status.csv",index=False,encoding="utf-8-sig")
print("CTD curated chemical-disease rows:",len(rows),"by entity:",pd.DataFrame(rows).groupby("query_entity").size().to_dict() if rows else {})
