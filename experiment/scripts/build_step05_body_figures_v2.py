from pathlib import Path
import textwrap, json
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'experiment/figures/step05_body_v2'; TAB=ROOT/'experiment/tables/step05_body_v2'
OUT.mkdir(parents=True,exist_ok=True); TAB.mkdir(parents=True,exist_ok=True)
NAVY='#20364D'; TEXT='#263746'; MUTED='#516273'; BORDER='#677888'
MIE_FILL='#D9EAF5'; KE_FILL='#E8EEF2'; AO_FILL='#E7E0F2'
LEVEL={'High':('#087E75','-',1.8),'Moderate':('#C87912','--',1.5),'Low':('#7162A5',':',1.4)}
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':8.5,'pdf.fonttype':42,'ps.fonttype':42,'figure.facecolor':'white','axes.facecolor':'white'})

def read(rel): return pd.read_csv(ROOT/rel,encoding='utf-8-sig',low_memory=False)
def node(ax,xy,w,h,eid,role,title,fs=7.0):
 x,y=xy; fc=MIE_FILL if role=='MIE' else AO_FILL if role=='AO' else KE_FILL
 ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.025,rounding_size=.06',fc=fc,ec=BORDER,lw=.85,zorder=4))
 ax.text(x+w/2,y+h*.71,f'{role} {eid}',ha='center',va='center',fontsize=6.5,fontweight='bold',color=NAVY,zorder=5)
 ax.text(x+w/2,y+h*.31,title,ha='center',va='center',fontsize=fs,color=TEXT,linespacing=1.02,zorder=5)
def center(pos,w,h): return (pos[0]+w/2,pos[1]+h/2)
def clip_to_box(source,target,w,h):
 dx=target[0]-source[0]; dy=target[1]-source[1]
 scale=1/max(abs(dx)/(w/2),abs(dy)/(h/2))
 return (source[0]+dx*scale,source[1]+dy*scale)
def edge(ax,source,target,row,curve=0,label_xy=None,box=(1.22,.82)):
 color,ls,lw=LEVEL[str(row.evidence_level)]
 start=clip_to_box(source,target,*box); end=clip_to_box(target,source,*box)
 ax.add_patch(FancyArrowPatch(start,end,arrowstyle='-|>',mutation_scale=11,linewidth=lw,linestyle=ls,color=color,
    connectionstyle=f'arc3,rad={curve}',shrinkA=0,shrinkB=0,zorder=2))
 if label_xy is not None:
  ax.text(*label_xy,str(int(row.ker_id)),ha='center',va='center',fontsize=6.5,color=color,
          bbox=dict(boxstyle='round,pad=.12',facecolor='white',edgecolor='none',alpha=.97),zorder=6)

AOPS=read('data/processed/aops.csv').set_index('aop_id')
EV=read('data/processed/aop_events.csv')
KER=read('data/processed/aop_kers.csv')
SCOPE=read('data/processed/aop_scope_notes.csv').set_index('aop_id')
assert len(EV)==27 and EV.event_id.nunique()==17 and len(KER)==29
assert ((KER.aop_id==12)&(KER.ker_id==208)&(KER.upstream_event_id==188)&(KER.downstream_event_id==352)).any()
assert ((KER.aop_id==12)&(KER.ker_id==207)&(KER.upstream_event_id==352)&(KER.downstream_event_id==188)).any()
short={201:'NMDAR antagonist\nbinding',195:'NMDAR inhibition',52:'Calcium influx\ndecreased',381:'BDNF decreased',55:'Cell injury / death\nincreased',188:'Neuroinflammation',352:'Neurodegeneration',341:'Learning / memory\nimpaired',382:'Dendritic form\naberrant',385:'Synaptogenesis\ndecreased',386:'Network function\ndecreased',383:'Glutamate release\ndecreased',875:'Glutamate receptor\nagonist binding',177:'Mitochondrial\ndysfunction increased',388:'NMDAR overactivation',389:'Calcium overload',618:'Adult network function\ndecreased'}
role={'MolecularInitiatingEvent':'MIE','KeyEvent':'KE','AdverseOutcome':'AO'}
EV2=EV.copy(); EV2['role']=[role[v] for v in EV2.event_type]; EV2['display_name']=[short[int(v)] for v in EV2.event_id]
EV2.to_csv(TAB/'figure1_aop_event_nodes.csv',index=False,encoding='utf-8-sig')
KER.to_csv(TAB/'figure1_aop_ker_edges.csv',index=False,encoding='utf-8-sig')

# Figure 1: focal AOP 12, with all eight official KERs and its reciprocal Event 188/352 pair.
fig,ax=plt.subplots(figsize=(12.8,3.9)); ax.set_xlim(0,12.8); ax.set_ylim(0,3.9); ax.axis('off')
ax.text(.22,3.58,'AOP 12 | Developmental NMDAR antagonist pathway',fontsize=12,fontweight='bold',color='#2878B5',va='center')
ax.text(.22,3.26,'Chronic antagonist binding during brain development; aging-related outcomes in the official AOP context. WPHA/WNT Endorsed.',fontsize=8.2,color=MUTED,va='center')
ax.plot([.22,1.0],[3.08,3.08],color='#2878B5',lw=1.5,solid_capstyle='round')
positions={201:(.20,1.72),195:(1.72,1.72),52:(3.24,1.72),381:(4.76,1.72),55:(6.28,1.72),188:(7.80,1.72),352:(9.32,1.72),341:(10.84,1.72)}
w=1.22; h=.82
for r in EV[EV.aop_id==12].itertuples(): node(ax,positions[int(r.event_id)],w,h,int(r.event_id),role[r.event_type],short[int(r.event_id)],fs=7.1)
lab={229:(1.48,2.78),213:(3.00,1.37),347:(4.52,2.78),353:(6.04,1.37),365:(7.56,2.78),208:(9.08,2.78),1069:(10.60,2.78)}
for r in KER[KER.aop_id==12].itertuples():
 p1=center(positions[int(r.upstream_event_id)],w,h);p2=center(positions[int(r.downstream_event_id)],w,h)
 curve=-.58 if int(r.ker_id)==207 else 0
 loc=(8.55,1.35) if int(r.ker_id)==207 else lab[int(r.ker_id)]
 edge(ax,p1,p2,r,curve,loc,box=(w,h))
# Legend: redundant evidence encoding through color and line style.
handles=[plt.Line2D([0],[0],color=LEVEL[x][0],linestyle=LEVEL[x][1],linewidth=LEVEL[x][2],label=x) for x in ['High','Moderate','Low']]
fig.legend(handles=handles,title='KER evidence level',loc='lower center',bbox_to_anchor=(.5,.10),ncol=3,frameon=False,fontsize=7.5,title_fontsize=7.5)
fig.text(.5,.018,'Arrow labels are official KER IDs; arrows show upstream-to-downstream direction. Event 188 <-> 352 uses separate reciprocal KERs (208 and 207). This is the AOP structure, not a chemical-specific causal finding.',ha='center',fontsize=7.1,color=MUTED)
fig.tight_layout(rect=(.02,.18,.98,.98))
fig.savefig(OUT/'figure1_aop12_core_pathway.png',dpi=320,bbox_inches='tight');fig.savefig(OUT/'figure1_aop12_core_pathway.pdf',bbox_inches='tight');plt.close(fig)

# Figure 2: comparison pathways AOP 13 and AOP 48, visually separate and condition-labeled.
fig,axs=plt.subplots(2,1,figsize=(13.0,8.6),gridspec_kw={'height_ratios':[1.08,1]})
for a in axs:a.set_xlim(0,12.6);a.axis('off')
# AOP 13 branched developmental pathway.
ax=axs[0];ax.set_ylim(0,5.15)
ax.text(.2,4.84,'AOP 13 | Developmental NMDAR antagonist pathway',fontsize=11.2,fontweight='bold',color='#D9822B',va='center')
ax.text(.2,4.53,'Chronic antagonist binding during brain development; synaptogenesis window. Official AO: learning and memory impairment.',fontsize=7.8,color=MUTED,va='center')
ax.plot([.2,.9],[4.35,4.35],color='#D9822B',lw=1.4,solid_capstyle='round')
P13={201:(.12,1.78),195:(1.48,1.78),52:(2.84,1.78),381:(4.20,1.78),55:(5.85,3.05),382:(5.85,1.78),383:(5.85,.51),385:(7.48,1.78),386:(9.02,1.78),341:(10.55,1.78)}
w13=1.24;h13=.72
for r in EV[EV.aop_id==13].itertuples():node(ax,P13[int(r.event_id)],w13,h13,int(r.event_id),role[r.event_type],short[int(r.event_id)],fs=6.8)
L13={229:(.92,2.63),213:(2.28,1.49),347:(3.56,2.63),353:(5.35,2.88),348:(5.35,2.62),354:(5.35,1.36),355:(7.25,2.89),356:(7.25,2.62),357:(7.25,1.36),358:(8.28,2.62),359:(10.31,2.62)}
for r in KER[KER.aop_id==13].itertuples():
 p1=center(P13[int(r.upstream_event_id)],w13,h13);p2=center(P13[int(r.downstream_event_id)],w13,h13)
 edge(ax,p1,p2,r,label_xy=L13[int(r.ker_id)],box=(w13,h13))
ax.text(.2,.15,'The branch and convergence at Event 385 are AOP-Wiki relationships; evidence level is encoded by line color/style.',fontsize=7.2,color=MUTED)
# AOP 48 adult agonist/overactivation pathway.
ax=axs[1];ax.set_ylim(0,4.75)
ax.text(.2,4.48,'AOP 48 | Adult glutamate-receptor agonist / overactivation pathway',fontsize=11.2,fontweight='bold',color='#2E8B57',va='center')
ax.text(.2,4.17,'Adult context; receptor agonism and NMDAR overactivation differ mechanistically from AOP 12/13 antagonism.',fontsize=7.8,color=MUTED,va='center')
ax.plot([.2,.9],[4.00,4.00],color='#2E8B57',lw=1.4,solid_capstyle='round')
P48={875:(.12,2.15),388:(1.48,2.15),389:(2.84,2.15),177:(4.20,2.15),55:(5.56,2.15),352:(6.92,2.15),188:(7.65,.48),618:(8.58,2.15),341:(10.20,2.15)}
w48=1.24;h48=.72
for r in EV[EV.aop_id==48].itertuples():node(ax,P48[int(r.event_id)],w48,h48,int(r.event_id),role[r.event_type],short[int(r.event_id)],fs=6.8)
L48={919:(.92,3.00),361:(2.28,1.86),362:(3.56,3.00),363:(4.92,1.86),364:(6.62,3.00),365:(6.18,1.00),208:(8.55,1.75),207:(6.70,1.45),647:(8.10,3.00),634:(10.00,3.00)}
for r in KER[KER.aop_id==48].itertuples():
 p1=center(P48[int(r.upstream_event_id)],w48,h48);p2=center(P48[int(r.downstream_event_id)],w48,h48)
 # For reciprocal arcs, keep the same signed radius: reversing the edge direction
 # then places the curves on opposite sides of the Event 352–188 axis.
 curve=(.72 if int(r.ker_id) in (208,207) else 0)
 edge(ax,p1,p2,r,curve,L48[int(r.ker_id)],box=(w48,h48))
ax.text(.2,.13,'Event 352 is a KE here (it is an AO in AOP 12); KER labels are IDs and line color/style gives evidence level.',fontsize=7.1,color=MUTED)
fig.legend(handles=handles,title='KER evidence level',loc='lower center',bbox_to_anchor=(.5,.005),ncol=3,frameon=False,fontsize=7.3,title_fontsize=7.3)
fig.suptitle('Comparison AOPs retain distinct event structure and biological context',fontsize=12.5,fontweight='bold',color=NAVY,y=.99)
fig.tight_layout(rect=(.01,.045,.99,.94),h_pad=.12)
fig.savefig(OUT/'figure2_aop13_aop48_comparison.png',dpi=320,bbox_inches='tight');fig.savefig(OUT/'figure2_aop13_aop48_comparison.pdf',bbox_inches='tight');plt.close(fig)

# Figure 3: focal paper findings; contextual database/AOP information is kept in separate boxes.
lit=read('data/processed/step04_3/literature_case_appraisal.csv');case=lit[lit.PMID.astype(str)=='28648819'].iloc[0]
assay=read('experiment/tables/step05_final/shared_target_assay_detail.csv')
pcp=assay[(assay.molecule_chembl_id=='CHEMBL275528')&(assay.target_chembl_id=='CHEMBL218')]
dron=assay[(assay.molecule_chembl_id=='CHEMBL465')&(assay.target_chembl_id=='CHEMBL218')]
assert len(pcp)==2 and len(dron)==34
fig=plt.figure(figsize=(12.2,7.2),layout='constrained');gs=fig.add_gridspec(2,1,height_ratios=[1.22,1])
ax=fig.add_subplot(gs[0]);ax.set_xlim(0,12);ax.set_ylim(0,4.2);ax.axis('off')
ax.text(.2,3.93,'A  FOCAL STUDY: SEQUENTIAL MOUSE EXPOSURE AND MEASURED OUTCOMES',fontsize=10.5,fontweight='bold',color=NAVY,va='center')
ax.text(.2,3.62,'PMID 28648819 | abstract-level appraisal | mouse model',fontsize=8,color=MUTED,va='center')
y=2.73;w=1.85;h=.70
for x,title,sub in [(.35,'PCP once at P7','neonatal exposure'),(2.55,'Delta-9-THC P55-80','subacute, early-adult exposure')]:
 ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.03,rounding_size=.08',fc=MIE_FILL,ec=BORDER,lw=1,zorder=3))
 ax.text(x+w/2,y+.46,title,ha='center',va='center',fontsize=8.5,fontweight='bold',color=NAVY);ax.text(x+w/2,y+.19,sub,ha='center',va='center',fontsize=7.4,color=MUTED)
 ax.add_patch(FancyArrowPatch((2.20,3.08),(2.48,3.08),arrowstyle='-|>',mutation_scale=11,color=NAVY,lw=1.35));ax.text(2.34,3.48,'sequence',ha='center',fontsize=6.8,color=MUTED)
results=[(.35,'Behavioral endpoints','PCP + THC: potentiated locomotor, NOR and MWM changes vs PCP alone. PCP alone changed MWM/PPI, not locomotion/NOR.'),(4.22,'Cortical NR1 expression','Decreased in PCP and PCP + THC groups.'),(8.09,'Cortical CB1 expression','Decreased in THC and PCP + THC groups.')]
for x,title,sub in results:
 ax.add_patch(FancyBboxPatch((x,.95),3.48,1.12,boxstyle='round,pad=.035,rounding_size=.08',fc=KE_FILL,ec=BORDER,lw=1,zorder=3))
 ax.text(x+1.74,1.76,title,ha='center',va='center',fontsize=8.6,fontweight='bold',color=NAVY)
 ax.text(x+1.74,1.34,textwrap.fill(sub,42),ha='center',va='center',fontsize=7.1,color=TEXT,linespacing=1.08)
ax.text(6,2.32,'Observed study-group results (boxes are not causal links)',ha='center',fontsize=7.2,color='#3F657F')
ax.text(6,.70,'No formal synergy/additivity test was reported in this appraisal.',ha='center',fontsize=7.2,color='#3F657F')
ax.text(.35,.53,'Animal behavioral proxies are relevant to learning/memory, but do not establish a clinical diagnosis or a complete AOP.',fontsize=7.6,color=MUTED,va='center')
bx=fig.add_subplot(gs[1]);bx.set_xlim(0,12);bx.set_ylim(0,3.2);bx.axis('off')
bx.text(.2,2.94,'B  DATABASE CONTEXT AND INTERPRETATION BOUNDARIES',fontsize=10.5,fontweight='bold',color=NAVY,va='center')
blocks=[(.28,'ChEMBL context',f'PCP CHEMBL275528 and dronabinol CHEMBL465 have human CNR1 (CHEMBL218) records. PCP: 2 AC50 records, both >30,000 nM; dronabinol records use distinct endpoints. Article THC identity mapping is not asserted.'),(4.28,'Official AOP context','AOP 12/13: chronic NMDAR antagonist binding during brain development. AOP 48: adult agonist-driven receptor overactivation. Contexts differ.'),(8.28,'Evidence boundary','Paper: one neonatal PCP exposure followed by subacute early-adult THC. AOP fit NOT ASSERTED; no full event chain, formal interaction model, or human risk estimate.')]
for x,title,body in blocks:
 bx.add_patch(FancyBboxPatch((x,.62),3.42,1.85,boxstyle='round,pad=.035,rounding_size=.08',fc='#F4F5F6',ec=BORDER,lw=1,zorder=3))
 bx.text(x+1.71,2.16,title,ha='center',va='center',fontsize=8.4,fontweight='bold',color=NAVY)
 bx.text(x+1.71,1.47,textwrap.fill(body,40),ha='center',va='center',fontsize=7.1,color=TEXT,linespacing=1.08)
bx.text(.28,.28,'The ChEMBL records and official AOP descriptions are context, not additional causal steps in the mouse study.',fontsize=7.4,color=MUTED,va='center')
fig.savefig(OUT/'figure3_pcp_thc_observed_evidence.png',dpi=320,bbox_inches='tight');fig.savefig(OUT/'figure3_pcp_thc_observed_evidence.pdf',bbox_inches='tight');plt.close(fig)

# Figure 3 trace table and summary; figure 1/2 source KER tables are direct copies above.
trace=pd.DataFrame([
 ['PCP once at P7','Exposure condition','PMID 28648819','literature_case_appraisal.csv','neonatal mouse exposure'],['Delta-9-THC P55-80','Exposure condition','PMID 28648819','literature_case_appraisal.csv','subacute early-adult exposure'],['Behavioral endpoints','Reported outcome','PMID 28648819','literature_case_appraisal.csv','behavioral proxies; no formal interaction model'],['Cortical NR1 expression','Reported molecular outcome','PMID 28648819','literature_case_appraisal.csv','abstract-level appraisal'],['Cortical CB1 expression','Reported molecular outcome','PMID 28648819','literature_case_appraisal.csv','abstract-level appraisal'],['ChEMBL target context','Database records','CHEMBL275528/CHEMBL465; CHEMBL218','shared_target_assay_detail.csv','distinct assays; article THC mapping not asserted'],['AOP context','Official AOP metadata','AOP 12, 13, 48','aops.csv; aop_scope_notes.csv','chemical-specific AOP fit not asserted']
],columns=['displayed_item','evidence_class','source_record','source_file','limitation'])
trace.to_csv(TAB/'figure3_evidence_trace.csv',index=False,encoding='utf-8-sig')
summary={'source_snapshot':'AOP-Wiki stored snapshot retrieved 2026-12-11','AOP_event_rows':27,'unique_event_IDs':17,'AOP_KER_rows':29,'AOP12_KER_rows':8,'AOP13_KER_rows':11,'AOP48_KER_rows':10,'AOP12_188_352_KERs':['208: 188 -> 352','207: 352 -> 188'],'focal_case':'PMID 28648819','PCP_CHEMBL218_rows':int(len(pcp)),'dronabinol_CHEMBL218_rows':int(len(dron)),'case_AOP_fit':'NOT_ASSERTED','synergy_additivity':'UNCLASSIFIED'}
(TAB/'figure_summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
print(json.dumps({'output':str(OUT),'event_rows':len(EV),'unique_events':EV.event_id.nunique(),'kers':len(KER),'pcp_rows':len(pcp),'dronabinol_rows':len(dron)},ensure_ascii=False))
