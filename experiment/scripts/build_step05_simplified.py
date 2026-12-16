from pathlib import Path
import pandas as pd, textwrap, json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/'data'/'processed'
STEP=ROOT/'experiment'/'tables'/'step05_final'
OUT=ROOT/'experiment'/'figures'/'step05_simplified'
TAB=ROOT/'experiment'/'tables'/'step05_simplified'
OUT.mkdir(parents=True,exist_ok=True); TAB.mkdir(parents=True,exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':8.5,'pdf.fonttype':42,'ps.fonttype':42,'figure.facecolor':'white'})
NAVY='#24364B'; BLUE='#DCEAF5'; TEAL='#DDEFE7'; AMBER='#F8E8BE'; ROSE='#F4DEDE'; GRAY='#EEF1F3'; EDGE='#536273'; MUTED='#536273'; PURPLE='#E7E1F1'

def read(rel): return pd.read_csv(ROOT/rel,encoding='utf-8-sig',low_memory=False)
def wrap(s,n=24): return '\n'.join(textwrap.wrap(str(s),n,break_long_words=False))
def node(ax,xy,w,h,title,sub='',fc=BLUE,edge=EDGE,fs=9):
 x,y=xy
 patch=FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.02,rounding_size=0.08',fc=fc,ec=edge,lw=1.0)
 ax.add_patch(patch)
 ax.text(x+w/2,y+h*0.61,wrap(title,26),ha='center',va='center',fontsize=fs,fontweight='bold',color=NAVY,linespacing=1.1)
 if sub: ax.text(x+w/2,y+h*0.23,wrap(sub,24),ha='center',va='center',fontsize=fs-0.8,color=MUTED,linespacing=1.08)
 return patch

def conn(ax,p1,p2,label='',style='solid',arrow=False,color=EDGE,rad=0):
 a=FancyArrowPatch(p1,p2,arrowstyle='-|>' if arrow else '-',mutation_scale=10,lw=1.25,linestyle=style,color=color,connectionstyle=f'arc3,rad={rad}',shrinkA=2,shrinkB=2)
 ax.add_patch(a)
 # Connector labels are kept in the trace tables/caption to avoid overlap at report scale.
 return a

# ---- Figure 1: source/identifier framework, not a biological causal path ----
# Counts from the stored project tables; edges below are relationship classes already present in those tables.
master=read('data/processed/chemical_master.csv')
link=read('data/processed/step04_3/database_linkage_edges.csv')
evidence=read('data/processed/step04_3/evidence_table.csv')
network_edges=read('data/processed/step05/integrated_network_edges.csv')
chem_gene=int((evidence.source_database=='CTD').sum())
# Aggregate counts by source relationship category, not as independent experiments.
counts={
 'incb_pubchem':len(master),
 'chembl_activity':int((evidence.source_database=='ChEMBL').sum()),
 'reactome':int((evidence.source_database=='Reactome').sum()),
 'ctd':int((evidence.source_database=='CTD').sum()),
 'opentargets':int((evidence.source_database=='Open Targets').sum()),
 'pubmed':int(evidence.source_database.astype(str).str.contains('PubMed').sum()),
}
# 9 conceptual source/data nodes, arranged as two independent evidence lanes.
fig,ax=plt.subplots(figsize=(10.2,6.3)); ax.set_xlim(0,10.2); ax.set_ylim(0,6.3); ax.axis('off')
ax.text(.25,6.02,'A  CHEMICAL IDENTITY, TARGET AND PATHWAY RECORDS',fontsize=10.8,fontweight='bold',color=NAVY,va='center')
xs=[.25,1.68,3.11,4.54,5.97,7.40,8.83]; w=1.12; h=.92; y=4.45
main=[('INCB list entry','list + schedule',BLUE),('PubChem','CID / InChIKey',BLUE),('ChEMBL molecule','structure crosswalk',BLUE),('ChEMBL target','assay activity record',AMBER),('UniProt','protein accession',TEAL),('NCBI Gene','Gene ID',TEAL),('Reactome','pathway membership',PURPLE)]
for x,(a,b,c) in zip(xs,main): node(ax,(x,y),w,h,a,b,c,fs=8.0)
labels=['CAS/CID/structure\nidentity','exact InChIKey\nmatch (row-validated)','measured assay\nrecord','target component\ncross-reference','accession ??nGene ID','pathway membership']
for i,l in enumerate(labels): conn(ax,(xs[i]+w,y+h/2),(xs[i+1],y+h/2),l,style='solid',arrow=True)
ax.text(.3,3.93,'Solid arrows in this lane show database mappings or recorded assay/pathway relationships; they are not a biological event sequence.',fontsize=8.7,color=MUTED,va='center')
ax.text(.25,3.40,'B  LITERATURE-CURATED DISEASE ASSOCIATIONS (SEPARATE FROM ASSAY/PATHWAY EVIDENCE)',fontsize=10.8,fontweight='bold',color=NAVY,va='center')
# Bottom lane: curated cross-database association network. Undirected connectors avoid causal implication.
xb=[.75,4.0,7.25]; yb=2.02; wb=1.85; hb=.82
bottom=[('CTD chemical','chemical identifier',BLUE),('NCBI Gene','shared official Gene ID',TEAL),('Disease term','CTD / Open Targets',ROSE)]
for x,(a,b,c) in zip(xb,bottom): node(ax,(x,yb),wb,hb,a,b,c,fs=8.5)
node(ax,(.75,.72),1.85,.72,'PubMed','cited literature record',GRAY,fs=8.5)
conn(ax,(xb[0]+wb,yb+hb*.56),(xb[1],yb+hb*.56),'curated chemical-gene association',style='dashed',arrow=False)
conn(ax,(xb[1]+wb,yb+hb*.56),(xb[2],yb+hb*.56),'gene-disease association',style='dashed',arrow=False)
conn(ax,(1.675,yb),(1.675,1.44),'PMID citation link',style='dotted',arrow=False)
ax.text(.3,.37,'Dashed = curated association; dotted = PMID citation. Direct CTD chemical-disease links are retained in the source graph, omitted here to avoid visual clutter.',fontsize=8.4,color=MUTED,va='center')
ax.text(.3,.08,'Counts are database records, not independent experiments or effect magnitude. Source IDs and mappings remain in project tables.',fontsize=8.2,color=MUTED,va='center')
fig.tight_layout(pad=.7)
fig.savefig(OUT/'figure1_database_linking_framework.png',dpi=320,bbox_inches='tight')
fig.savefig(OUT/'figure1_database_linking_framework.pdf',bbox_inches='tight')

# Figure 1 source trace table: every displayed edge uses a relation category present in the stored linkage/evidence/network data.
framework_rows=[
 ['INCB list entry','PubChem','CAS/CID/full InChIKey identity crosswalk','chemical_master.csv; mapping_validation.csv','Validated identity mapping; unresolved forms remain flagged','Identity only'],
 ['PubChem','ChEMBL molecule','Exact full InChIKey crosswalk','database_linkage_edges.csv','Exact-key links retained with row-level validation status','Identity only'],
 ['ChEMBL molecule','ChEMBL assay/target','Activity record links molecule to assay target','chembl_activities.csv; evidence_table.csv','Endpoint and assay conditions remain stratified','Direct assay record, not adverse outcome'],
 ['ChEMBL target','UniProt','Target component/accession cross-reference','integrated_network_edges.csv; uniprot_proteins.csv','A complex target is not a single-protein measurement','Identifier cross-reference'],
 ['UniProt','NCBI Gene','Accession-to-gene cross-reference','uniprot_proteins.csv','Exact accession mapping in stored records','Identifier cross-reference'],
 ['UniProt','Reactome','Pathway membership','reactome_pathways.csv','Membership does not show chemical perturbation of the pathway','Pathway annotation'],
 ['CTD chemical','NCBI Gene','Literature-curated chemical-gene association','evidence_table.csv; integrated_network_edges.csv','Association is not causal evidence; PMIDs can be shared across records','Curated association'],
 ['CTD chemical','Disease term','Literature-curated chemical-disease association','evidence_table.csv; integrated_network_edges.csv','Not drawn in the figure to avoid clutter; retained in source graph','Curated association'],
 ['NCBI Gene','Disease term','Open Targets gene-disease association','evidence_table.csv; integrated_network_edges.csv','Gene-disease association does not prove chemical-caused disease','Curated association'],
 ['CTD record','PubMed','PMID citation attached to curated CTD record','ctd_data_quality_audit.csv; evidence_table.csv','Same PMID across DBs is not independent replication','Literature citation'],
]
framework_df=pd.DataFrame(framework_rows,columns=['from_node','to_node','displayed_relationship','source_files','validation_or_limitation','evidence_class'])
framework_df['displayed_in_figure']=[True,True,True,True,True,True,True,False,True,True]
framework_df.to_csv(TAB/'figure1_framework_edges.csv',index=False,encoding='utf-8-sig')

# ---- Figure 2: independent evidence cases, no cross-case edges ----
# Source content is selected from the existing literature validation table and shared-target summary.
lit=read('experiment/tables/literature_validation.csv')
shared=read('experiment/tables/step05_final/shared_target_evidence_summary.csv')
primary=lit[lit.PMID.astype(str)=='28648819'].iloc[0]
pk=lit[lit.PMID.astype(str)=='14636972'].iloc[0]
pgx=lit[lit.PMID.astype(str)=='38863207'].iloc[0]
rat=lit[lit.PMID.astype(str)=='32163506'].iloc[0]
fig,axs=plt.subplots(3,1,figsize=(10.2,9.2),gridspec_kw={'height_ratios':[1.65,1,1]})
for ax in axs: ax.set_xlim(0,10.2); ax.set_ylim(0,2.1); ax.axis('off')
# A focal sequential animal study
ax=axs[0]; ax.text(.18,1.93,'A  FOCAL LEARNING / MEMORY CASE - SEQUENTIAL MOUSE STUDY (PMID 28648819)',fontsize=9.7,fontweight='bold',color=NAVY,va='center')
coords=[(.25,1.0),(2.38,1.0),(4.51,1.0),(6.64,1.0)]; ww=1.72; hh=.72
node(ax,coords[0],ww,hh,'PCP once at P7','neonatal exposure',BLUE,fs=8.8)
node(ax,coords[1],ww,hh,'Delta-9-THC at P55-80','subacute; later exposure',BLUE,fs=8.8)
node(ax,coords[2],ww,hh,'Behavioral potentiation','NOR / MWM, locomotion; NR1/CB1 changes',TEAL,fs=7.8)
node(ax,coords[3],ww,hh,'Evidence limits','AO 341 relevance; synergy unclassified; no full AOP',ROSE,fs=7.7)
conn(ax,(coords[0][0]+ww,1.36),(coords[1][0],1.36),'sequence in study',arrow=True)
conn(ax,(coords[1][0]+ww,1.36),(coords[2][0],1.36),'reported observation',arrow=True)
conn(ax,(coords[2][0]+ww,1.36),(coords[3][0],1.36),'interpretation',style='dashed',arrow=False)
# Detached context note: do not connect distinct model as replication.
ax.text(.3,.63,'Separate adult-rat PCP study (PMID 32163506): subchronic model; THC effects varied by dose/endpoint. Not a direct replication.',fontsize=8.7,color=MUTED,va='center')
ax.text(.3,.25,'Database context, not a mixture test: both compounds have CHEMBL218/CB1 records, but assay endpoints and conditions differ.',fontsize=8.7,color=MUTED,va='center')
# B PK comparator
ax=axs[1]; ax.text(.18,1.92,'B  INDEPENDENT PK COMPARATOR - ACUTE HUMAN COCAINE-ETHANOL STUDY (PMID 14636972)',fontsize=9.7,fontweight='bold',color=NAVY,va='center')
bcoords=[(.25,.75),(3.0,.75),(5.75,.75)]; bw=2.25; bh=.86
node(ax,bcoords[0],bw,bh,'Ethanol before IV cocaine','10 healthy adults; acute crossover',BLUE,fs=8.8)
node(ax,bcoords[1],bw,bh,'Cocaethylene formed','Mean conversion 17 +/- 6%; benzoylecgonine decreased',TEAL,fs=8.5)
node(ax,bcoords[2],bw,bh,'PK interaction observed','Not AO 341; no formal synergy/additivity test',ROSE,fs=8.8)
conn(ax,(bcoords[0][0]+bw,bcoords[0][1]+bh/2),(bcoords[1][0],bcoords[1][1]+bh/2),'direct measurement',arrow=True)
conn(ax,(bcoords[1][0]+bw,bcoords[1][1]+bh/2),(bcoords[2][0],bcoords[2][1]+bh/2),'study interpretation',style='dashed')
# C PGx
ax=axs[2]; ax.text(.18,1.92,'C  INDEPENDENT PHARMACOGENOMIC EVIDENCE - METHADONE / CYP2B6 (CPIC; PMID 38863207)',fontsize=9.7,fontweight='bold',color=NAVY,va='center')
ccoords=[(.25,.72),(3.0,.72),(5.75,.72)];
bw=2.2; bh=.88
node(ax,ccoords[0],bw,bh,'CYP2B6 variation','clinical pharmacogenetic evidence',BLUE,fs=8.8)
node(ax,ccoords[1],bw,bh,'Methadone PK differs','particularly S-methadone exposure',TEAL,fs=8.8)
node(ax,ccoords[2],bw,bh,'Clinical boundary','No routine genotype-based dose change; risk not estimated',ROSE,fs=8.5)
conn(ax,(ccoords[0][0]+bw,ccoords[0][1]+bh/2),(ccoords[1][0],ccoords[1][1]+bh/2),'guideline-supported PK association',arrow=True)
conn(ax,(ccoords[1][0]+bw,ccoords[1][1]+bh/2),(ccoords[2][0],ccoords[2][1]+bh/2),'clinical guidance',style='dashed')
fig.text(.5,.02,'Separate panels are separate studies. Solid arrows indicate reported exposure sequence or measured relationship; dashed links indicate interpretation/guidance. Stored AOP-Wiki snapshot (2026-12-11) lists AOP 12/13/48 as OECD/WPHA Endorsed; 12/13 describe chronic developmental NMDAR antagonism, while 48 describes adult agonist-driven overactivation. Endorsement is not validation of a chemical-specific PCP/THC chain.',ha='center',va='bottom',fontsize=8.3,color=MUTED,wrap=True)
fig.tight_layout(rect=(0,.075,1,1),h_pad=.8)
fig.savefig(OUT/'figure2_biological_process_evidence_map.png',dpi=320,bbox_inches='tight')
fig.savefig(OUT/'figure2_biological_process_evidence_map.pdf',bbox_inches='tight')

# Figure 2 node/edge manifest; counts are the displayed nodes/links, each traceable to stored appraisal records.
fig2_nodes=[
 ['A','PCP once at P7','study design','PMID 28648819','mouse'],['A','Delta-9-THC P55-80','study design','PMID 28648819','mouse'],['A','Selected behavior potentiation; NR1/CB1 expression changes','direct reported outcome','PMID 28648819','mouse'],['A','AO 341 relevance / synergy unclassified / no full AOP','interpretive boundary','literature_validation.csv; aop_case_applicability.csv','context note'],['A-context','Adult-rat subchronic PCP model; dose/endpoint-variable THC effects','separate contextual study','PMID 32163506','rat'],['A-context','Shared CHEMBL218 target records; heterogeneous endpoints','database context only','shared_target_evidence_summary.csv','Homo sapiens target annotation'],['B','Ethanol before IV cocaine','study design','PMID 14636972','human'],['B','Cocaethylene 17짹6%; urinary benzoylecgonine decreased','direct PK observation','PMID 14636972','human'],['B','PK interaction; not AO341 or formal synergy','interpretive boundary','literature_validation.csv','human acute'],['C','CYP2B6 variation','guideline evidence','PMID 38863207','human clinical evidence'],['C','Methadone PK difference, especially S-methadone','PK finding','PMID 38863207','human clinical evidence'],['C','No routine genotype-based standard dose change; no individual probability','clinical boundary','PMID 38863207','guideline']]
fig2_edges=[
 ['A','PCP once at P7','Delta-9-THC P55-80','solid arrow','within-study sequential exposure order','PMID 28648819'],
 ['A','Delta-9-THC P55-80','Selected behavior potentiation; NR1/CB1 expression changes','solid arrow','reported observation in focal study; not formal synergy','PMID 28648819'],
 ['A','Selected behavior potentiation; NR1/CB1 expression changes','AO 341 relevance / synergy unclassified / no full AOP','dashed line','analyst interpretation / evidence boundary','literature_validation.csv'],
 ['B','Ethanol before IV cocaine','Cocaethylene 17짹6%; urinary benzoylecgonine decreased','solid arrow','direct PK observations','PMID 14636972'],
 ['B','Cocaethylene 17짹6%; urinary benzoylecgonine decreased','PK interaction; not AO341 or formal synergy','dashed line','study interpretation / scope boundary','literature_validation.csv'],
 ['C','CYP2B6 variation','Methadone PK difference, especially S-methadone','solid arrow','guideline-supported PK association','PMID 38863207'],
 ['C','Methadone PK difference, especially S-methadone','No routine genotype-based standard dose change; no individual probability','dashed line','clinical guidance and boundary','PMID 38863207']]
fig2_node_df=pd.DataFrame(fig2_nodes,columns=['panel','node_label','role','source_file_or_record','context'])
fig2_node_df['visual_type']=['box' if p in ['A','B','C'] else 'unconnected callout' for p in fig2_node_df.panel]
fig2_node_df.to_csv(TAB/'figure2_evidence_nodes.csv',index=False,encoding='utf-8-sig')
pd.DataFrame(fig2_edges,columns=['panel','from_node','to_node','visual_style','relationship_meaning','source']).to_csv(TAB/'figure2_evidence_edges.csv',index=False,encoding='utf-8-sig')

# Report table 1: exact saved file counts; count source records, not independent experiments.
clinpgx_path=ROOT/'data/processed/step04_3/clinpgx_annotations.csv'
try:
 clinpgx_count=len(pd.read_csv(clinpgx_path,encoding='utf-8-sig'))
except pd.errors.EmptyDataError:
 clinpgx_count=0
source_rows=[
 ['INCB','Chemical list scope and identity provenance',len(master),'List records and schedule','data/processed/chemical_master.csv','373 are list entries; not unique chemical structures.'],
 ['PubChem','Chemical identifiers and structure crosswalk',len(master),'CID/CAS/SMILES/InChIKey where available','data/processed/chemical_master.csv; data/processed/mapping_validation.csv','Mapping validation status is preserved; unresolved forms remain queued.'],
 ['ChEMBL','Assay activity and target records',int((evidence.source_database=='ChEMBL').sum()),'Activity, endpoint, target and species annotation','data/processed/step04_3/chembl_activities.csv','Records are not independent experiments; endpoints are not pooled.'],
 ['UniProt','Protein accession to gene mapping',len(pd.read_csv(ROOT/'data/processed/step04_3/uniprot_proteins.csv')),'Protein/accession/gene cross-reference','data/processed/step04_3/uniprot_proteins.csv','Selected mapped proteins do not represent all ChEMBL targets.'],
 ['Reactome','Protein pathway membership',len(pd.read_csv(ROOT/'data/processed/step04_3/reactome_pathways.csv')),'Stable pathway ID and name','data/processed/step04_3/reactome_pathways.csv','Membership is not chemical perturbation of a pathway.'],
 ['CTD','Curated chemical-gene-disease evidence',int((evidence.source_database=='CTD').sum()),'Curated associations and cited PMIDs','data/processed/step04_3/evidence_table.csv','Large, uneven counts are not effect size or causal evidence.'],
 ['AOP-Wiki','Official AOP Event/KER context',int((evidence.source_database=='AOP-Wiki').sum()),'AOP/Event/KER and evidence context','data/processed/aops.csv; data/processed/aop_events.csv; data/processed/aop_kers.csv','Official AOP structures are contextual; no chemical-specific full AOP asserted.'],
 ['PubMed / CPIC','Published case and guideline evidence',int(evidence.source_database.astype(str).str.contains('PubMed').sum()),'PMID, case appraisal, guideline evidence','experiment/tables/literature_validation.csv','Some key papers remain abstract-level in this project.'],
 ['Open Targets','Gene-disease associations',int((evidence.source_database=='Open Targets').sum()),'Selected target-disease associations','data/processed/step04_3/opentargets_target_disease_associations.csv','Association does not establish chemical-caused disease.'],
 ['ClinPGx','Supplementary PGx annotation search',clinpgx_count,'Normalized candidate annotation rows','data/processed/step04_3/clinpgx_annotations.csv','No normalized candidate annotation rows; CPIC guideline evidence is reported separately.'],
]
pd.DataFrame(source_rows,columns=['database','research_question_role','stored_record_count','data_type','source_file','limitation']).to_csv(TAB/'table1_database_extraction_summary.csv',index=False,encoding='utf-8-sig')

# Table 2: 5 bounded claims with traceability and limitations.
findings=[
 ['F1','In one mouse study, neonatal PCP followed by early-adult subacute Delta-9-THC was reported to potentiate selected behavioral endpoints; this is sequential exposure evidence.','ChEMBL target records (context only); PubMed study appraisal','PMID 28648819; experiment/tables/literature_validation.csv; experiment/tables/step05_final/biological_process_interaction_evidence_map_data.csv','Primary study; project review abstract-level','Mouse; PCP P7 then Delta-9-THC P55-80','No formal additivity reference/model; not simultaneous or chronic co-exposure; not a clinical psychiatric diagnosis; paper Delta-9-THC scope not equated with broad INCB THC entry.'],
 ['F2','PCP and Delta-9-THC share a ChEMBL CB1 target identifier (CHEMBL218), but their saved assay records are heterogeneous and do not establish a mixture effect.','ChEMBL','experiment/tables/step05_final/shared_target_assay_detail.csv; experiment/tables/step05_final/shared_target_evidence_summary.csv','Direct assay records; identifier overlap','Human target annotation; detailed assay organism sparse','PCP has 2 AC50 records reported >30,000 nM; THC has 34 records across endpoint types; no direct comparison or synergy/additivity inference.'],
 ['F3','A separate acute human cocaine?밻thanol study reported cocaethylene formation and altered metabolite measures, supporting a PK interaction comparator rather than AO341 evidence.','PubMed','experiment/tables/literature_validation.csv; PMID 14636972','Controlled human PK study; project appraisal abstract-level','10 healthy adults; ethanol before IV cocaine','Small acute study; not long-term cognition and no formal synergy/additivity test.'],
 ['F4','CPIC evidence links CYP2B6 variation to methadone pharmacokinetics, especially S-methadone, without supporting routine genotype-based standard prescribing changes.','CPIC / PubMed','experiment/tables/literature_validation.csv; PMID 38863207','Guideline evidence; full text reviewed','Human pharmacogenetic evidence','Not a drug-combination study; no patient-level adverse-event probability.'],
 ['F5','CTD/Open Targets provide curated neuropsychiatric disease associations, while the focal animal behavior and current records do not establish chemical-caused psychiatric diagnoses or a complete chemical-specific AOP.','CTD; Open Targets; AOP-Wiki; PubMed','data/processed/step04_3/evidence_table.csv; data/processed/step04_3/aop_case_applicability.csv; data/processed/aop_scope_notes.csv; experiment/tables/literature_validation.csv','Curated association and official AOP context; contextual adult-rat paper full-text reviewed','Association records plus distinct adult-rat and developmental-mouse studies','Disease associations are not causal; adult-rat PCP results vary by endpoint/dose and are not a direct replication; AOP 12/13/48 retain distinct exposure and receptor contexts.'],
]
pd.DataFrame(findings,columns=['finding_id','key_finding','database_sources','evidence_file_and_record','evidence_level','species_or_study_context','limitation']).to_csv(TAB/'table2_key_findings.csv',index=False,encoding='utf-8-sig')

# Table 3: only actual attempts that affected interpretation or presentation.
attempts=[
 ['ChEMBL target organism was initially at risk of being read as assay species','Only 3 activity rows join detailed assay-organism metadata','Target taxonomy is not experimental system confirmation','Label target-organism counts and keep assay-organism unknown where missing','Resolved in analysis/figures'],
 ['Full integrated network used as a report figure','80 nodes / 123 edges were too dense and mixed relation semantics at A4 size','Identifier links, assay records, pathway membership and curated associations are different evidence classes','Retained full graph; created compact database framework and separate evidence map','Resolved for report layout; full graph retained'],
 ['PCP and Delta-9-THC share target records','CHEMBL218 overlaps, but PCP and THC endpoint profiles are not comparable','Shared identifier is a screening clue, not mixture evidence','Show the overlap as database context and state synergy/additivity are unclassified','Resolved with limitation'],
 ['AOP application to the focal study was considered','Study exposure timing/species and receptor-action chain do not establish a complete AOP','Official AOP structure is not chemical-specific validation','Keep AOP 12/13/48 as distinct contextual frameworks with fit limitations','Resolved; no full AOP claim'],
 ['Reproduction used a fresh isolated environment','Saved-data analysis and figure generation completed without API requests','Offline analysis should not depend on transient query availability','Retain relative-path scripts and pinned requirements; Linux run remains untested','Windows fresh-venv verified'],
]
pd.DataFrame(attempts,columns=['attempt','result','lesson','improvement','status']).to_csv(TAB/'table3_attempts_mistakes_improvements.csv',index=False,encoding='utf-8-sig')

# Display/source trace review entries
reviews=[
 ['experiment/figures/step05_simplified/figure1_database_linking_framework.png','REPORT BODY REQUIRED','Database identifier and evidence-source linking framework; distinguishes mapping, assay, pathway and curated association links.','Main text; paired PNG/PDF.','Identifier flow across the two evidence lanes.','11','9','Generated from chemical_master.csv, database_linkage_edges.csv, evidence_table.csv and saved UniProt/Reactome/network tables.','experiment/tables/step05_simplified/figure1_framework_edges.csv','Individual identifiers and large record volumes omitted; data-type boxes retain the linking logic.','No causal path is implied; database mapping and association types are stated separately.'],
 ['experiment/figures/step05_simplified/figure2_biological_process_evidence_map.png','REPORT BODY REQUIRED','Separates focal sequential animal evidence, acute human PK comparator and pharmacogenomic guideline evidence.','Main text; paired PNG/PDF.','Observed evidence and interpretation limits across three independent cases.','10 boxes + 2 contextual callouts','7','literature_validation.csv, shared_target_evidence_summary.csv, aop_case_applicability.csv, aop_scope_notes.csv.','experiment/tables/step05_simplified/figure2_evidence_nodes.csv; experiment/tables/step05_simplified/figure2_evidence_edges.csv','Detailed assay rows and citations remain in linked tables; independent studies are not connected.','Solid links show reported sequence/observation or guideline-supported relation; dashed links show interpretation/boundary; no chemical-specific full AOP asserted.'],
]
review_path=ROOT/'experiment/tables/final_figure_review.csv'
old=pd.read_csv(review_path,encoding='utf-8-sig')
# Retain historical review rows, append current body figures with explicit trace fields.
newcols=['figure_path','recommendation','review_finding','placement','purpose','displayed_nodes','displayed_edges','source_data','source_trace_table','omitted_information_and_reason','causal_interpretation_check']
for c in newcols:
 if c not in old: old[c]=''
old=old[~old.figure_path.astype(str).str.contains('step05_simplified/figure[12]_')]
for row in reviews:
 d=dict(zip(newcols,row)); old=pd.concat([old,pd.DataFrame([d])],ignore_index=True)
old.to_csv(review_path,index=False,encoding='utf-8-sig')

# Update report manifest: include new report tables and figure-source tables; no duplicate paths.
manifest_path=ROOT/'experiment/tables/report_input_manifest.csv'
manifest=pd.read_csv(manifest_path,encoding='utf-8-sig')
manifest_cols=manifest.columns.tolist()
items=[
 ('experiment/figures/step05_simplified/figure1_database_linking_framework.png','Report figure','Required','Database integration','Identifier linking methods across chemical, assay, target, gene, pathway and disease evidence','Derived visualization','Figure edges mapped to stored linkage/evidence files','Edges indicate mapping/association classes, not a single causal chain','Generated from project data; source licensing restrictions still apply'),
 ('experiment/figures/step05_simplified/figure2_biological_process_evidence_map.png','Report figure','Required','Results and evidence appraisal','Observed sequential mouse result plus separate PK comparator and PGx evidence','Literature synthesis and direct observations','PMIDs in literature_validation.csv; source edge table included','Cases are separate; no formal synergy/additivity conclusion','Contains no abstract text; source-specific terms still apply'),
 ('experiment/tables/step05_simplified/table1_database_extraction_summary.csv','Report table','Required','Data sources','Database purpose and actual stored record rows','Derived summary','Source paths included in table','Record counts are not independent studies or effect size','Depends on source dataset licenses'),
 ('experiment/tables/step05_simplified/table2_key_findings.csv','Report table','Required','Results','Five bounded, traceable research findings','Evidence synthesis','Files and PMIDs listed per finding','Explicit species and inference limits','Derived project summary'),
 ('experiment/tables/step05_simplified/table3_attempts_mistakes_improvements.csv','Report table','Required','Attempts and limitations','Selected project decisions that affected interpretation or reproducibility','Project process record','Attempt log cross-check','Only material attempts selected; not a complete chronology','Project-authored'),
 ('experiment/tables/step05_simplified/figure1_framework_edges.csv','Figure source table','Required','Methods / database integration','Displayed framework edge meanings and source files','Derived trace table','Row-level source file references','Conceptual source categories aggregate many records','Derived project summary'),
 ('experiment/tables/step05_simplified/figure2_evidence_nodes.csv','Figure source table','Required','Results','Displayed evidence-map nodes','Derived trace table','PMID and project table references','Separate panels are not linked causally','Derived project summary'),
 ('experiment/tables/step05_simplified/figure2_evidence_edges.csv','Figure source table','Required','Results','Displayed connectors and semantics','Derived trace table','PMIDs/source table references','Only within-study/guideline relations shown','Derived project summary'),
]
for vals in items:
 d=dict(zip(manifest_cols,vals));
 if d['File path'] not in set(manifest['File path']): manifest=pd.concat([manifest,pd.DataFrame([d])],ignore_index=True)
 else:
  manifest.loc[manifest['File path']==d['File path'],manifest_cols]=pd.Series(d)
manifest.to_csv(manifest_path,index=False,encoding='utf-8-sig')
print(json.dumps({'figures':str(OUT),'tables':str(TAB),'framework_nodes':11,'framework_connectors':9,'evidence_map_nodes':len(fig2_nodes),'evidence_map_connectors':len(fig2_edges),'source_rows':len(source_rows)},ensure_ascii=False))




