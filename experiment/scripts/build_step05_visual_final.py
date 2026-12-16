"""Create four report-body figures from saved project data only (no API access)."""
from pathlib import Path
import argparse
import textwrap
import json
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

ROOT=Path(__file__).resolve().parents[2]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--figures', nargs='+', choices=['1','2','3','4'], default=['1','2','3','4'])
FIGURES=set(parser.parse_args().figures)
OUT=ROOT/'experiment'/'figures'/'final'; TAB=ROOT/'experiment'/'tables'/'final'
OUT.mkdir(parents=True,exist_ok=True); TAB.mkdir(parents=True,exist_ok=True)
NAVY='#20364D'; TEXT='#263746'; MUTED='#566777'; LINE='#586B7A'
BLUE='#4C83B6'; TEAL='#178579'; AMBER='#D68A25'; PURPLE='#7766A8'; RED='#B65C56'
MIE='#D9EAF5'; KE='#E8EEF2'; AO='#E7E0F2'
LEVEL={'High':(TEAL,'-',1.9),'Moderate':(AMBER,'--',1.7),'Low':(PURPLE,':',1.8)}
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.titlesize':14,
 'pdf.fonttype':42,'ps.fonttype':42,'figure.facecolor':'white','axes.facecolor':'white'})

def read(rel,**kw): return pd.read_csv(ROOT/rel,encoding='utf-8-sig',low_memory=False,**kw)
def rounded(ax,x,y,w,h,title,sub='',fc='#F3F6F8',ec=LINE,fs=8.8,ss=7.3,ls='-'):
 p=FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.035,rounding_size=.08',fc=fc,ec=ec,lw=1.05,linestyle=ls,zorder=3);ax.add_patch(p)
 if sub:
  ax.text(x+w/2,y+h*.66,title,ha='center',va='center',fontsize=fs,fontweight='bold',color=NAVY,zorder=4)
  ax.text(x+w/2,y+h*.28,sub,ha='center',va='center',fontsize=ss,color=TEXT,linespacing=1.05,zorder=4)
 else: ax.text(x+w/2,y+h/2,title,ha='center',va='center',fontsize=fs,color=TEXT,zorder=4)
 return p
def conn(ax,p1,p2,arrow=False,style='-',color=LINE,label=None,label_xy=None,rad=0,lw=1.2):
 ax.add_patch(FancyArrowPatch(p1,p2,arrowstyle='-|>' if arrow else '-',mutation_scale=9,lw=lw,
  linestyle=style,color=color,connectionstyle=f'arc3,rad={rad}',shrinkA=2,shrinkB=2,zorder=2))
 if label and label_xy: ax.text(*label_xy,label,ha='center',va='center',fontsize=6.5,color=MUTED,
  bbox={'boxstyle':'round,pad=.08','fc':'white','ec':'none','alpha':.97},zorder=5)
def save(fig,name):
 fig.savefig(OUT/f'{name}.png',dpi=340,bbox_inches='tight',facecolor='white')
 fig.savefig(OUT/f'{name}.pdf',bbox_inches='tight',facecolor='white');plt.close(fig)

if '1' in FIGURES:
    # Figure 1: concise map of joins actually used; relation classes are not conflated.
    link=read('data/processed/step04_3/database_linkage_edges.csv')
    evidence=read('data/processed/step04_3/evidence_table.csv')
    master=read('data/processed/chemical_master.csv')
    edges=pd.DataFrame([
     ['INCB','PubChem','chemical identity crosswalk','CID / CAS / full InChIKey','Identifier mapping','data/processed/chemical_master.csv'],['PubChem','ChEMBL molecule','chemical cross-reference','CID / structure crosswalk','Identifier mapping','data/processed/step04_3/chemical_entities.csv'],['ChEMBL molecule','ChEMBL target','measured activity record','Molecule ID / Target ID / Assay ID','Assay observation','data/processed/step04_3/chembl_activities.csv'],['ChEMBL target','UniProt','target-component cross-reference','Target ID / accession','Protein identity','data/processed/step04_3/chembl_target_components.csv'],['UniProt','NCBI Gene','protein-to-gene cross-reference','Accession / Gene ID','Identifier mapping','data/processed/step04_3/uniprot_proteins.csv'],['UniProt','Reactome','pathway membership','Accession / Reactome pathway ID','Pathway annotation','data/processed/step04_3/reactome_pathways.csv'],['CTD','Gene / Disease','curated literature association','CTD chemical / Gene / disease IDs','Curated association','data/processed/step04_3/ctd_chemical_gene_interactions.csv; ctd_chemical_disease.csv'],],columns=['from_node','to_node','relationship','join_key','relationship_class','source_file'])
    edges.to_csv(TAB/'figure1_database_integration_edges.csv',index=False,encoding='utf-8-sig')
    nodes=pd.DataFrame([['INCB','List entry','substance / schedule'],['PubChem','Chemical record','CID / CAS / InChIKey'],['ChEMBL molecule','Chemical / assay','Molecule ID / Assay ID'],['ChEMBL target','Assay target','Target ID'],['UniProt','Protein','Accession'],['NCBI Gene','Gene','Gene ID'],['Reactome','Pathway','Pathway ID'],['CTD','Curated relation','Chemical / Gene / Disease IDs'],['Gene / Disease concepts','Curated concepts','Gene / disease identifiers'],['PubMed','Literature','PMID / DOI'],['AOP-Wiki','AOP structure','AOP / Event / KER IDs']],columns=['database','data_object','identifier_or_content'])
    nodes.to_csv(TAB/'figure1_database_integration_nodes.csv',index=False,encoding='utf-8-sig')
    fig,ax=plt.subplots(figsize=(7,3.65));ax.set_xlim(0,16.5);ax.set_ylim(0,8);ax.axis('off')
    ax.text(.2,7.62,'Database records were connected through explicit identifiers',fontsize=11.8,fontweight='bold',color=NAVY,va='center')
    ax.text(.2,7.25,'Identifier joins, assay observations and annotations are different relation types.',fontsize=7.2,color=MUTED,va='center')
    xs=[.25,2.95,5.65,8.35,11.05,13.75];w=2.25;h=.88;y=5.95
    top=[('INCB','list / schedule'),('PubChem','CID / CAS / InChIKey'),('Molecule','ChEMBL ID'),('Target','ChEMBL / Assay ID'),('UniProt','accession'),('NCBI Gene','Gene ID')]
    for x,(a,b) in zip(xs,top):rounded(ax,x,y,w,h,a,b,fc='#F0F5F9',fs=6.5,ss=5.3)
    labels=['identity','CID / structure','assay record','component link','protein-gene link']
    for i,label in enumerate(labels):conn(ax,(xs[i]+w,y+h/2),(xs[i+1],y+h/2),arrow=True)
    rounded(ax,11.05,4.48,w,.8,'Reactome','pathway ID',fc='#F2EFF8',fs=8.2,ss=7);conn(ax,(12.17,5.92),(12.17,5.31),style=':',color=PURPLE);ax.text(12.3,5.56,'pathway link',fontsize=5.8,color=MUTED,va='center')
    ax.plot([.25,16.25],[3.96,3.96],color='#D9E1E6',lw=.8);ax.text(.25,3.63,'DISEASE, LITERATURE AND TOXICITY-PATHWAY CONTEXT',fontsize=8,fontweight='bold',color=NAVY,va='center')
    rounded(ax,.45,2.25,3.1,.86,'CTD','chem-gene / disease',fc='#F7F1E8',fs=8.4,ss=7);rounded(ax,4.55,2.25,3.1,.86,'Gene / disease','curated relation',fc='#F4F6F7',fs=8.2,ss=7)
    conn(ax,(3.58,2.68),(4.5,2.68),style='--',color=AMBER)
    rounded(ax,8.65,2.25,3.1,.86,'PubMed','PMID / DOI',fc='#EAF4F1',fs=8.3,ss=7);rounded(ax,12.75,2.25,3.1,.86,'AOP-Wiki','AOP / Event / KER',fc='#F1EFF7',fs=8.3,ss=7)
    ax.text(.45,1.66,'PubMed supports literature appraisal. AOP-Wiki supplies official framework; the focal case has no assigned chemical-specific Event/KER.',fontsize=6.6,color=MUTED)
    for i,(c,sty,lab) in enumerate([(LINE,'-','identifier / assay record'),(AMBER,'--','curated association'),(PURPLE,':','pathway membership')]):
     x=.4+i*4.6;ax.plot([x,x+.45],[.72,.72],color=c,ls=sty,lw=1.8);ax.text(x+.55,.72,lab,va='center',fontsize=7,color=TEXT)
    ax.text(.25,.25,'Record counts represent staged data, not independent studies or effect magnitude.',fontsize=7,color=MUTED)
    save(fig,'figure1_database_integration')

if '2' in FIGURES:
    # Figure 2: recalculated target-organism activity coverage from all activity rows.
    activity=read('data/processed/step04_3/chembl_activities.csv',usecols=['target_organism','target_tax_id'])
    org=activity.target_organism.fillna('').astype(str).str.casefold();tax=pd.to_numeric(activity.target_tax_id,errors='coerce')
    grp=pd.Series('Other / unknown',index=activity.index,dtype='object')
    grp.loc[(tax==9606)|org.str.contains('homo sapiens')]='Human'
    grp.loc[(tax==10090)|org.str.contains('mus musculus')]='Mouse'
    grp.loc[(tax==10116)|org.str.contains('rattus norvegicus')]='Rat'
    order=['Human','Mouse','Rat','Other / unknown'];cnt=grp.value_counts().reindex(order,fill_value=0);n=len(activity)
    assert n==4488 and list(cnt)==[755,229,2931,573],cnt.to_dict()
    roles={'Human':'Primary analysis','Mouse':'Supporting evidence','Rat':'Supporting evidence','Other / unknown':'Outside primary scope'}
    cov=pd.DataFrame({'target_organism_group':order,'activity_records':[int(cnt[x]) for x in order],
     'share_percent':[float(cnt[x]/n*100) for x in order],'analysis_role':[roles[x] for x in order],
     'denominator':n,'count_basis':'Target organism; not assay organism'})
    cov.to_csv(TAB/'figure2_species_data_coverage.csv',index=False,encoding='utf-8-sig')
    fig,ax=plt.subplots(figsize=(6.8,3.45));ys=range(4)
    bars=ax.barh(list(ys),cov.activity_records,color=[BLUE,TEAL,TEAL,'#A4AFB8'],height=.58,edgecolor='white')
    ax.set_yticks(list(ys),[f'{a}  |  {b}' for a,b in zip(order,cov.analysis_role)]);ax.invert_yaxis();ax.set_xlim(0,3650)
    ax.set_xlabel('ChEMBL activity records by target organism',labelpad=8)
    ax.set_title('Staged ChEMBL activity records are rat-heavy',loc='left',color=NAVY,fontweight='bold',pad=14)
    ax.grid(axis='x',color='#DCE2E6',lw=.7);ax.set_axisbelow(True)
    for s in ['top','right','left']:ax.spines[s].set_visible(False)
    ax.spines['bottom'].set_color('#AAB4BC')
    for b,k,p in zip(bars,cov.activity_records,cov.share_percent):ax.text(k+45,b.get_y()+b.get_height()/2,f'{k:,}  ({p:.1f}%)',va='center',fontsize=8.4,color=TEXT)
    ax.text(0,-.79,f'N = {n:,}. Target organism is not necessarily assay organism; detailed assay-organism metadata joined for only 3 rows.',transform=ax.transAxes,fontsize=6.9,color=MUTED,va='top')
    fig.subplots_adjust(left=.32,right=.98,top=.80,bottom=.21)
    save(fig,'figure2_species_data_coverage')

# Figure 3: exact AOP 12 official events, roles, KER directions and evidence levels.
aops=read('data/processed/aops.csv');events=read('data/processed/aop_events.csv');kers=read('data/processed/aop_kers.csv')
scope=read('data/processed/aop_scope_notes.csv');e12=events[events.aop_id.astype(str)=='12'].copy();k12=kers[kers.aop_id.astype(str)=='12'].copy()
assert len(e12)==8 and len(k12)==8
meta=aops[aops.aop_id.astype(str)=='12'].iloc[0]
role={'MolecularInitiatingEvent':'MIE','KeyEvent':'KE','AdverseOutcome':'AO'}
labels={201:'NMDAR antagonist binding',195:'NMDAR inhibition',52:'Decreased calcium influx',381:'Reduced BDNF levels',55:'Increased cell injury / death',188:'Neuroinflammation',352:'Neurodegeneration',341:'Impaired learning and memory'}
# Display-scale annotations are an interpretive aid based on event names; they are not official AOP-Wiki fields.
scale={201:'Molecular',195:'Molecular',52:'Cellular',381:'Molecular',55:'Cellular',188:'Neuroimmune process',352:'Tissue-level outcome',341:'Functional outcome'}
rows=[]
for r in e12.itertuples():
    eid=int(r.event_id); rows.append([12,eid,role[r.event_type],r.event_name,labels[eid],scale[eid],r.source_url])
pd.DataFrame(rows,columns=['aop_id','event_id','role','official_event_name','display_label','display_biological_scale_interpretive','source_url']).to_csv(TAB/'figure3_aop12_event_nodes.csv',index=False,encoding='utf-8-sig')
k12.to_csv(TAB/'figure3_aop12_ker_edges.csv',index=False,encoding='utf-8-sig')
# Official tuples are checked before drawing; exact source fields remain in the CSV.
expected={(229,201,195,'High'),(213,195,52,'Moderate'),(347,52,381,'Low'),(353,381,55,'Low'),(365,55,188,'Moderate'),(208,188,352,'Low'),(207,352,188,'Moderate'),(1069,352,341,'High')}
observed={(int(r.ker_id),int(r.upstream_event_id),int(r.downstream_event_id),str(r.evidence_level)) for r in k12.itertuples()}
assert observed==expected, {'missing':expected-observed,'extra':observed-expected}
assert role[e12.set_index('event_id').loc[352,'event_type']]=='AO'
# Landscape canvas: a compact sequence with explicit branching to the two AOs.
pos={201:(.55,7.50),195:(.55,6.28),52:(.55,5.06),381:(.55,3.84),55:(.55,2.62),188:(.55,1.40),352:(8.65,1.40),341:(8.65,.15)}
nw,nh=4.45,.78
fig,ax=plt.subplots(figsize=(7.2,6.15));ax.set_xlim(0,13.4);ax.set_ylim(-1.38,9.35);ax.axis('off')
ax.text(.15,9.02,'Biological Mechanism of Developmental Neurotoxicity: AOP 12',fontsize=12.0,fontweight='bold',color=NAVY,va='center')
ctx=scope[scope.aop_id.astype(str)=='12'].iloc[0]
ax.text(.15,8.62,f"Chronic antagonist binding during development | aging-related outcome context | {meta.oecd_status}",fontsize=7.0,color=MUTED,va='center')
role_fill={'MIE':MIE,'KE':KE,'AO':AO}
for r in e12.itertuples():
    eid=int(r.event_id);x,y=pos[eid];rr=role[r.event_type]
    patch=FancyBboxPatch((x,y),nw,nh,boxstyle='round,pad=.035,rounding_size=.08',fc=role_fill[rr],ec=LINE,lw=1.05,zorder=3);ax.add_patch(patch)
    ax.text(x+nw/2,y+nh*.76,f'{rr}  |  Event {eid}',ha='center',va='center',fontsize=7.8,fontweight='bold',color=NAVY,zorder=4)
    ax.text(x+nw/2,y+nh*.43,labels[eid],ha='center',va='center',fontsize=7.0,color=TEXT,zorder=4)
    ax.text(x+nw/2,y+nh*.15,scale[eid],ha='center',va='center',fontsize=5.8,color=MUTED,zorder=4)
def center(e): return (pos[e][0]+nw/2,pos[e][1]+nh/2)
def clip(c,o):
    dx,dy=o[0]-c[0],o[1]-c[1];scale_=1/max(abs(dx)/(nw/2),abs(dy)/(nh/2));return(c[0]+dx*scale_,c[1]+dy*scale_)
# Labels are centered in the open space between successive nodes.
label_xy={229:(6.45,7.39),213:(6.45,6.17),347:(6.45,4.95),353:(6.45,3.73),365:(6.45,2.51),208:(7.35,1.72),207:(7.35,1.10),1069:(9.72,1.14)}
for r in k12.itertuples():
    u,v=int(r.upstream_event_id),int(r.downstream_event_id);color,sty,lw=LEVEL[str(r.evidence_level)]
    c1,c2=center(u),center(v)
    if int(r.ker_id) in (208,207):
        # Reciprocal official KERs are routed as separated curved arrows.
        rad=-.32
    else: rad=0
    ax.add_patch(FancyArrowPatch(clip(c1,c2),clip(c2,c1),arrowstyle='-|>',mutation_scale=10,lw=1.9,linestyle='-',color=color,connectionstyle=f'arc3,rad={rad}',zorder=2))
    ax.text(*label_xy[int(r.ker_id)],f"KER {int(r.ker_id)} | {r.evidence_level}",ha='center',va='center',fontsize=6.4,fontweight='bold',color=color,bbox={'boxstyle':'round,pad=.10','fc':'white','ec':'none','alpha':.98},zorder=5)
role_handles=[plt.Line2D([0],[0],marker='s',color='white',markerfacecolor=c,markeredgecolor=LINE,label=t,markersize=7) for t,c in [('MIE',MIE),('KE',KE),('AO',AO)]]
lev_handles=[plt.Line2D([0],[0],color=LEVEL[t][0],ls='-',lw=2.0,label=t) for t in ['High','Moderate','Low']]
leg=ax.legend(handles=role_handles,title='Official event role',loc='lower left',bbox_to_anchor=(.02,.058),ncol=3,frameon=False,fontsize=6.6,title_fontsize=6.6);ax.add_artist(leg)
ax.legend(handles=lev_handles,title='KER evidence level (color + text)',loc='lower right',bbox_to_anchor=(.98,.058),ncol=3,frameon=False,fontsize=6.6,title_fontsize=6.6)
ax.text(.15,-.83,'AOP-Wiki proposed pathway; not demonstrated for a specific chemical. Display-scale labels are interpretive annotations, not official AOP fields.',fontsize=6.1,color=MUTED,va='center')
ax.text(.15,-1.12,'Scope: chronic NMDAR-antagonist binding during brain development; aging-related outcome context. Event 352 is AO in AOP 12.',fontsize=6.1,color=MUTED,va='center')
if '3' in FIGURES: save(fig,'figure3_aop12_biological_mechanism')
else: plt.close(fig)

# Figure 4: concise four-column evidence appraisal; no unsupported causal links.
case=read('experiment/tables/step05_final/case_evidence_source_data.csv');focal=case[case.PMID.astype(str)=='28648819'].iloc[0]
assay=read('experiment/tables/step05_final/shared_target_assay_detail.csv')
pcp=assay[(assay.molecule_chembl_id=='CHEMBL275528')&(assay.target_chembl_id=='CHEMBL218')]
dr=assay[(assay.molecule_chembl_id=='CHEMBL465')&(assay.target_chembl_id=='CHEMBL218')]
assert len(pcp)==2 and len(dr)==34
nodes4=pd.DataFrame([
 ['Direct evidence','PMID 28648819; mouse; abstract-level','Selected behavioral potentiation; cortical NR1 / CB1 expression changes reported.','Sequential exposure; no formal additivity/synergy test; mediation unestablished. The paper?s THC scope is not equated with the broad INCB entry.'],
 ['Supporting evidence','ChEMBL + UniProt; human target records','PCP and dronabinol records map to CNR1 / Gene 1268; PCP has 2 AC50 records, both >30,000 nM; dronabinol has 34 mixed-endpoint records.','Assays are not matched. Target mapping does not provide a causal bridge to behavior.'],
 ['Biological context','CTD + AOP-Wiki','CTD cites the same PMID; AOP 12/13 developmental NMDAR-antagonist context differs from adult AOP 48 receptor-overactivation context.','CTD is not independent replication; no chemical-specific Event/KER assignment.'],
 ['Evidence gap','Integrated appraisal','No human AO 341 outcome or complete chemical-specific causal chain established.','Formal interaction class and chemical-specific AOP remain unestablished.']
],columns=['evidence_category','source','key_finding','interpretation_boundary'])
nodes4.to_csv(TAB/'figure4_integrated_evidence_nodes.csv',index=False,encoding='utf-8-sig')
edges4=pd.DataFrame(columns=['source','displayed_target','relationship','evidence_class','interpretation_limit'])
edges4.to_csv(TAB/'figure4_integrated_evidence_edges.csv',index=False,encoding='utf-8-sig')
fig,ax=plt.subplots(figsize=(7.2,5.1));ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off')
ax.text(.02,.975,'Integrated Evidence Appraisal and Remaining Knowledge Gaps',transform=ax.transAxes,fontsize=11.5,fontweight='bold',color=NAVY,va='top')
ax.text(.02,.925,'Project-specific evidence groupings; not a formal clinical evidence-grading system.',transform=ax.transAxes,fontsize=7.0,color=MUTED,va='top')
cols=[.02,.25,.45,.72,.98];headers=['Evidence category','Source','Key finding','Interpretation boundary']
# Four column positions: category, source, finding, boundary.
for i,h in enumerate(headers):
    ax.text(cols[i]+.008,.862,h,transform=ax.transAxes,fontsize=7.2,fontweight='bold',color='white',va='center',ha='left',zorder=4)
ax.add_patch(plt.Rectangle((.02,.828),.96,.068,transform=ax.transAxes,fc=NAVY,ec='none',zorder=1))
# Headers redraw atop the band.
for i,h in enumerate(headers): ax.text(cols[i]+.008,.862,h,transform=ax.transAxes,fontsize=7.2,fontweight='bold',color='white',va='center',ha='left',zorder=4)
row_data=[
 ('Direct evidence','PMID 28648819\nMouse; abstract-level','Selected locomotor, NOR and MWM behavioral potentiation; cortical NR1 / CB1 expression changes.','Sequential exposure. No formal additivity / synergy test; expression is not mediation. Paper THC is not equated with broad INCB THC.'),
 ('Supporting evidence','ChEMBL + UniProt\nHuman target records','PCP and dronabinol map to CNR1 / Gene 1268. PCP: 2 AC50 records, both >30,000 nM; dronabinol: 34 varied records.','Assays are not matched. Target mapping does not bridge causally to behavior.'),
 ('Biological context','CTD + AOP-Wiki','CTD cites the same PMID. AOP 12/13: developmental antagonist context; AOP 48: adult overactivation context.','Not independent replication. No chemical-specific Event / KER assignment.'),
 ('Evidence gap','Integrated appraisal','No human AO 341 outcome or complete chemical-specific causal chain established.','Formal interaction class and chemical-specific AOP remain unestablished.')]
row_bottoms=[.626,.424,.222,.020];row_h=.202
fills=['#EAF4F1','#F0F5F9','#F7F1E8','#FBF0EF'];accent=[TEAL,BLUE,AMBER,RED]
for i,row in enumerate(row_data):
    bottom=row_bottoms[i]
    ax.add_patch(plt.Rectangle((.02,bottom),.96,row_h,transform=ax.transAxes,fc=fills[i],ec='#D6DEE3',lw=.65,zorder=1))
    ax.add_patch(plt.Rectangle((.02,bottom),.008,row_h,transform=ax.transAxes,fc=accent[i],ec='none',zorder=2))
    widths=[18,20,28,27]
    for j,txt in enumerate(row):
        wrapped='\n'.join(textwrap.fill(part,width=widths[j],break_long_words=False,break_on_hyphens=False) for part in txt.split('\n'))
        fs=6.4 if j!=0 else 6.5
        ax.text(cols[j]+.009,bottom+row_h/2,wrapped,transform=ax.transAxes,fontsize=fs,fontweight='bold' if j==0 else 'normal',color=TEXT,ha='left',va='center',linespacing=1.08,zorder=3)
# Tiny note just below the table; retained inside canvas.
# Boundary note is already stated in the subtitle and row-specific interpretation column.
if '4' in FIGURES: save(fig,'figure4_integrated_evidence_appraisal')
else: plt.close(fig)

if FIGURES=={'1','2','3','4'}:
    summary={'api_calls':0,'incb_records':len(master),'activity_records':n,
     'species_counts':{r.target_organism_group:{'records':int(r.activity_records),'percent':round(float(r.share_percent),3)} for r in cov.itertuples()},
     'aop_event_rows_all':len(events),'aop_unique_event_ids_all':int(events.event_id.nunique()),'aop_ker_rows_all':len(kers),
     'aop12_event_rows':len(e12),'aop12_ker_rows':len(k12),'evidence_rows':len(evidence),'linkage_rows':len(link),
     'full_network_nodes':len(read('data/processed/step05/integrated_network_nodes.csv')),
     'full_network_edges':len(read('data/processed/step05/integrated_network_edges.csv')),
     'pcp_cnr1_records':len(pcp),'dronabinol_cnr1_records':len(dr),
     'claim_boundary':'Coverage is not toxicity/risk; database associations are not causal; chemical-specific AOP and formal synergy/additivity remain unestablished.'}
    (TAB/'step05_visual_final_summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
    print(json.dumps({'output':str(OUT),'summary':summary},ensure_ascii=False))
