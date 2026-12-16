from pathlib import Path
import textwrap
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / 'data' / 'processed'
OUT = ROOT / 'experiment' / 'figures' / 'step05_body_v2'
TAB = ROOT / 'experiment' / 'tables' / 'step05_body_v2'
OUT.mkdir(parents=True, exist_ok=True)
TAB.mkdir(parents=True, exist_ok=True)

NAVY = '#20364D'; TEXT = '#263746'; MUTED = '#516273'; BORDER = '#677888'
MIE_FILL = '#D9EAF5'; KE_FILL = '#E8EEF2'; AO_FILL = '#E7E0F2'
LEVEL = {'High': ('#087E75', '-', 1.8), 'Moderate': ('#C87912', '--', 1.55), 'Low': ('#7162A5', ':', 1.45)}
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':8.5,'pdf.fonttype':42,'ps.fonttype':42,'figure.facecolor':'white','axes.facecolor':'white'})

def read(rel):
    return pd.read_csv(ROOT / rel, encoding='utf-8-sig', low_memory=False)

def short_event(name):
    fixed = {
      201:'NMDAR antagonist\nbinding',195:'NMDAR inhibition',52:'Calcium influx\ndecreased',
      381:'BDNF decreased',55:'Cell injury / death\nincreased',188:'Neuroinflammation',
      352:'Neurodegeneration',341:'Learning / memory\nimpaired',382:'Dendritic morphology\naberrant',
      385:'Synaptogenesis\ndecreased',386:'Neuronal network\nfunction decreased',383:'Presynaptic glutamate\nrelease decreased',
      875:'Ionotropic glutamate\nreceptor agonist binding',177:'Mitochondrial dysfunction\nincreased',
      388:'NMDAR overactivation',389:'Intracellular calcium\noverload',618:'Adult neuronal network\nfunction decreased'
    }
    return fixed


def draw_box(ax, xy, w, h, event_id, role, name, role_fill=None, fs=7.3):
    x,y=xy
    fill = MIE_FILL if role == 'MIE' else AO_FILL if role == 'AO' else KE_FILL
    p=FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.025,rounding_size=0.07',facecolor=fill,edgecolor=BORDER,linewidth=0.85,zorder=4)
    ax.add_patch(p)
    ax.text(x+w/2,y+h*.69,f'{role} {event_id}',ha='center',va='center',fontsize=6.5,fontweight='bold',color=NAVY,zorder=5)
    ax.text(x+w/2,y+h*.32,name,ha='center',va='center',fontsize=fs,color=TEXT,linespacing=1.03,zorder=5)


def draw_ker(ax, p1, p2, row, curve=0, label_xy=None, direction=True):
    level=str(row.evidence_level)
    color,style,lw=LEVEL.get(level,(MUTED,'-',1.3))
    a=FancyArrowPatch(p1,p2,arrowstyle='-|>',mutation_scale=9,linewidth=lw,linestyle=style,color=color,
                      connectionstyle=f'arc3,rad={curve}',shrinkA=24,shrinkB=24,zorder=2)
    ax.add_patch(a)
    if label_xy is None:
        label_xy=((p1[0]+p2[0])/2,(p1[1]+p2[1])/2+.16)
    ax.text(*label_xy,f"{int(row.ker_id)} | {level}",ha='center',va='center',fontsize=5.9,color=color,
            bbox=dict(boxstyle='round,pad=.13',facecolor='white',edgecolor='none',alpha=.94),zorder=6)


def node_center(xy,w,h): return (xy[0]+w/2,xy[1]+h/2)

# Official AOP nodes and KERs from the saved AOP-Wiki snapshot.
aops=read('data/processed/aops.csv').set_index('aop_id')
events=read('data/processed/aop_events.csv')
kers=read('data/processed/aop_kers.csv')
scopes=read('data/processed/aop_scope_notes.csv').set_index('aop_id')
assert len(events)==27 and len(kerS:=kers)==29
assert set(kerS.aop_id)=={12,13,48}
assert set(events.aop_id)=={12,13,48}
assert ((kerS.aop_id==12)&(kerS.ker_id==207)&(kerS.upstream_event_id==352)&(kerS.downstream_event_id==188)).any()
assert ((kerS.aop_id==12)&(kerS.ker_id==208)&(kerS.upstream_event_id==188)&(kerS.downstream_event_id==352)).any()

rolemap={}
for r in events.itertuples(): rolemap[(int(r.aop_id),int(r.event_id))]={'role':{'MolecularInitiatingEvent':'MIE','KeyEvent':'KE','AdverseOutcome':'AO'}[r.event_type], 'name':short_event(r.event_name).get(int(r.event_id),r.event_name)}
events.assign(role=[rolemap[(int(r.aop_id),int(r.event_id))]['role'] for r in events.itertuples()],
              displayed_name=[rolemap[(int(r.aop_id),int(r.event_id))]['name'].replace('\n',' / ') for r in events.itertuples()])\
    .to_csv(TAB/'figure1_aop_events_source.csv',index=False,encoding='utf-8-sig')
kers.to_csv(TAB/'figure1_aop_kers_source.csv',index=False,encoding='utf-8-sig')

# Figure 1: official pathways, roles, direction and evidence level; panels keep biological contexts distinct.
fig,axs=plt.subplots(3,1,figsize=(13.2,9.0),gridspec_kw={'height_ratios':[1,1.2,1.05]})
for ax in axs:
    ax.set_xlim(0,12.25); ax.set_ylim(0,3.05); ax.axis('off')

layout={
 12:{201:(.12,1.18),195:(1.58,1.18),52:(3.04,1.18),381:(4.50,1.18),55:(5.96,1.18),188:(7.42,1.18),352:(8.88,1.18),341:(10.34,1.18)},
 13:{201:(.12,1.20),195:(1.48,1.20),52:(2.84,1.20),381:(4.20,1.20),55:(5.72,2.08),382:(5.72,1.20),383:(5.72,.32),385:(7.35,1.20),386:(9.00,1.20),341:(10.55,1.20)},
 48:{875:(.12,1.20),388:(1.48,1.20),389:(2.84,1.20),177:(4.20,1.20),55:(5.56,1.20),352:(6.92,1.20),188:(7.22,.30),618:(8.54,1.20),341:(10.15,1.20)}
}
ww=1.18; hh=.68
for ax,aid in zip(axs,[12,13,48]):
    color={12:'#2878B5',13:'#D9822B',48:'#2E8B57'}[aid]
    ax.add_patch(Rectangle((.015,.015),.97,.97,transform=ax.transAxes,facecolor='none',edgecolor=color,linewidth=1.5))
    title=aops.loc[aid,'short_name']
    status=aops.loc[aid,'oecd_status']
    ax.text(.20,2.86,f'AOP {aid}  |  {title}',fontsize=10.2,fontweight='bold',color=color,va='center')
    note=str(scopes.loc[aid,'exposure_and_stage_note'])
    if aid==12: context='Context: chronic NMDAR antagonist binding during brain development; aging-related AO context.'
    elif aid==13: context='Context: chronic NMDAR antagonist binding during brain development; synaptogenesis window.'
    else: context='Context: adult ionotropic glutamate-receptor agonism / NMDAR overactivation; not the antagonist pathway.'
    ax.text(.20,2.59,context+f'  Status: {status}.',fontsize=7.4,color=MUTED,va='center')
    these=events[events.aop_id==aid]
    for r in these.itertuples():
        e=int(r.event_id); role=rolemap[(aid,e)]['role']; name=rolemap[(aid,e)]['name']
        draw_box(ax,layout[aid][e],ww,hh,e,role,name,fs=6.8 if aid==48 and e==875 else 7.2)
    # Manual label positions for branch/cycle edges; all relations are drawn from saved KER direction.
    custom={}
    if aid==12:
        custom={229:(1.45,2.12),213:(2.90,.94),347:(4.35,2.12),353:(5.82,.94),365:(7.28,2.12),208:(8.74,.94),1069:(10.22,2.12),207:(8.15,.70)}
    elif aid==13:
        custom={229:(1.39,2.12),213:(2.75,.94),347:(3.85,2.12),353:(5.10,2.60),348:(5.90,1.56),354:(5.82,.45),355:(6.64,2.48),356:(6.65,1.02),357:(6.67,.35),358:(8.75,1.58),359:(10.30,2.12)}
    else:
        custom={919:(1.38,2.12),361:(2.73,.94),362:(4.10,2.12),363:(5.47,.94),364:(6.75,2.12),365:(6.65,.40),208:(7.95,.89),207:(7.63,.60),647:(8.35,2.10),634:(10.06,2.12)}
    for row in kerS[kerS.aop_id==aid].itertuples():
        u=int(row.upstream_event_id); v=int(row.downstream_event_id)
        p1=node_center(layout[aid][u],ww,hh); p2=node_center(layout[aid][v],ww,hh)
        curve=0
        if aid==12 and int(row.ker_id)==207: curve=-.62
        if aid==48 and int(row.ker_id)==208: curve=.48
        if aid==48 and int(row.ker_id)==207: curve=-.48
        # The AOP 48 KER 208/207 connect vertically adjacent events in reverse directions; curve them apart.
        draw_ker(ax,p1,p2,row,curve=curve,label_xy=custom.get(int(row.ker_id)))
    ax.text(.20,.13,'Event roles and KER direction are AOP-specific; line style/color encodes KER evidence level.',fontsize=6.9,color=MUTED,va='center')

legend_y=.01
for i,(lev,(c,ls,lw)) in enumerate(LEVEL.items()):
    x=.54+i*.15
    axs[2].plot([],[],color=c,linestyle=ls,linewidth=lw,label=lev)
# Figure-wide legend and explanatory title/caption.
handles=[plt.Line2D([0],[0],color=LEVEL[l][0],linestyle=LEVEL[l][1],linewidth=LEVEL[l][2],label=l) for l in ['High','Moderate','Low']]
fig.legend(handles=handles,title='KER evidence level',loc='lower center',ncol=3,frameon=False,bbox_to_anchor=(.5,.035),fontsize=7.2,title_fontsize=7.2)
fig.suptitle('Official AOP Event and KER structures for learning/memory impairment',fontsize=13,fontweight='bold',color=NAVY,y=.99)
fig.text(.5,.005,'AOP-Wiki snapshot: 2026-12-11. Event 352 is an AO in AOP 12 but a KE in AOP 48; arrows show official KER direction, not chemical-specific proof. The AOP 12 Event 188/352 reciprocal KERs are shown as separate curved arrows. Event records: 27 AOP-specific rows / 17 unique Event IDs; KER records: 29.',ha='center',va='bottom',fontsize=7.2,color=MUTED,wrap=True)
fig.tight_layout(rect=(.015,.075,.99,.965),h_pad=.15)
fig.savefig(OUT/'figure1_official_aop_pathway_comparison.png',dpi=320,bbox_inches='tight')
fig.savefig(OUT/'figure1_official_aop_pathway_comparison.pdf',bbox_inches='tight')
plt.close(fig)

# Figure 2: the focal paper's actual measured results; DB and AOP facts are explicitly contextual, not causal bridges.
lit=read('data/processed/step04_3/literature_case_appraisal.csv')
case=lit[lit.PMID.astype(str)=='28648819'].iloc[0]
assay=read('experiment/tables/step05_final/shared_target_assay_detail.csv')
pcp=assay[(assay.molecule_chembl_id=='CHEMBL275528')&(assay.target_chembl_id=='CHEMBL218')]
dron=assay[(assay.molecule_chembl_id=='CHEMBL465')&(assay.target_chembl_id=='CHEMBL218')]
assert len(pcp)==2 and len(dron)>0

fig=plt.figure(figsize=(12.2,7.2),layout='constrained')
gs=fig.add_gridspec(2,1,height_ratios=[1.22,1])
ax=fig.add_subplot(gs[0]); ax.set_xlim(0,12); ax.set_ylim(0,4.2); ax.axis('off')
ax.text(.20,3.93,'A  FOCAL STUDY: SEQUENTIAL MOUSE EXPOSURE AND MEASURED OUTCOMES',fontsize=10.5,fontweight='bold',color=NAVY,va='center')
ax.text(.20,3.62,'PMID 28648819 | abstract-level appraisal | mouse model',fontsize=8,color=MUTED,va='center')
# Exposure sequence
x0=[.35,2.55]; y=2.73; w=1.85; h=.70
for x,title,sub in [(x0[0],'PCP once at P7','neonatal exposure'),(x0[1],'Delta-9-THC P55-80','subacute, early-adult exposure')]:
    p=FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.03,rounding_size=.08',facecolor=MIE_FILL,edgecolor=BORDER,lw=1.0,zorder=3); ax.add_patch(p)
    ax.text(x+w/2,y+.46,title,ha='center',va='center',fontsize=8.5,fontweight='bold',color=NAVY)
    ax.text(x+w/2,y+.19,sub,ha='center',va='center',fontsize=7.4,color=MUTED)
ax.add_patch(FancyArrowPatch((2.20,3.08),(2.48,3.08),arrowstyle='-|>',mutation_scale=11,color=NAVY,lw=1.35))
ax.text(2.34,3.31,'study sequence',ha='center',fontsize=6.8,color=MUTED)
# Measurement outcomes; relation is reported study comparison, not a universal mechanism.
results=[
 (.35,'Behavioral endpoints','PCP + THC: potentiated locomotor, NOR and MWM changes vs PCP alone. PCP alone changed MWM/PPI, not locomotion/NOR.'),
 (4.22,'Cortical NR1 expression','Decreased in PCP and PCP + THC groups.'),
 (8.09,'Cortical CB1 expression','Decreased in THC and PCP + THC groups.')]
for x,title,sub in results:
    p=FancyBboxPatch((x,.95),3.48,1.12,boxstyle='round,pad=.035,rounding_size=.08',facecolor=KE_FILL,edgecolor=BORDER,lw=1.0,zorder=3); ax.add_patch(p)
    ax.text(x+1.74,1.76,title,ha='center',va='center',fontsize=8.6,fontweight='bold',color=NAVY)
    ax.text(x+1.74,1.34,textwrap.fill(sub,42),ha='center',va='center',fontsize=7.1,color=TEXT,linespacing=1.08)
# Link sequence to the study's observations with an explicit observational label.
for x in [2.09,5.96,9.83]:
    ax.add_patch(FancyArrowPatch((3.48,2.72),(x,2.13),arrowstyle='-|>',mutation_scale=9,color='#3F657F',lw=1.0,connectionstyle='arc3,rad=0',linestyle='solid',shrinkA=5,shrinkB=5))
ax.text(6.0,2.38,'outcomes reported after the sequence; not a formal synergy/additivity test',ha='center',fontsize=7.2,color='#3F657F',bbox=dict(facecolor='white',edgecolor='none',pad=1.5))
ax.text(.35,.53,'These endpoints support learning/memory relevance in an animal model; they do not establish a clinical psychiatric diagnosis or a complete AOP.',fontsize=7.6,color=MUTED,va='center')

# Context panel: independent database/AOP context and the precise evidence gap.
bx=fig.add_subplot(gs[1]); bx.set_xlim(0,12); bx.set_ylim(0,3.2); bx.axis('off')
bx.text(.20,2.94,'B  CONTEXT AND EVIDENCE GAPS (NOT A CONTINUOUS CAUSAL PATH)',fontsize=10.5,fontweight='bold',color=NAVY,va='center')
blocks=[
 (.28,'ChEMBL target context',f'PCP CHEMBL275528 and dronabinol CHEMBL465 have records at CHEMBL218 (human CNR1). PCP: {len(pcp)} AC50 records, both reported >30,000 nM. Dronabinol records use distinct assay endpoints. Paper-to-dronabinol identity is not asserted.'),
 (4.28,'Official AOP context','AOP 12/13: chronic NMDAR antagonist binding during brain development. AOP 48: adult agonist-driven glutamate-receptor overactivation. Their mechanisms and life-stage contexts differ.'),
 (8.28,'Interpretation boundary','The paper used one neonatal PCP exposure followed by early-adult subacute THC. AOP fit is NOT ASSERTED; no full event chain, formal synergy/additivity result, or human risk estimate is established.')]
for x,title,body in blocks:
    p=FancyBboxPatch((x,.62),3.42,1.85,boxstyle='round,pad=.035,rounding_size=.08',facecolor='#F4F5F6',edgecolor=BORDER,lw=1.0,zorder=3);bx.add_patch(p)
    bx.text(x+1.71,2.16,title,ha='center',va='center',fontsize=8.4,fontweight='bold',color=NAVY)
    bx.text(x+1.71,1.47,textwrap.fill(body,40),ha='center',va='center',fontsize=7.1,color=TEXT,linespacing=1.08)
bx.text(.28,.28,'Solid arrows above indicate the study exposure sequence and reported outcome comparison only. Context boxes are independent evidence sources, not linked causal steps.',fontsize=7.4,color=MUTED,va='center')
fig.savefig(OUT/'figure2_focal_study_evidence_map.png',dpi=320,bbox_inches='tight')
fig.savefig(OUT/'figure2_focal_study_evidence_map.pdf',bbox_inches='tight')
plt.close(fig)

# Traceability tables for every node and KER in Figure 1 and every displayed assertion in Figure 2.
case_nodes=pd.DataFrame([
 ['PCP once at P7','Exposure','PMID 28648819','literature_case_appraisal.csv','neonatal mouse exposure'],
 ['Delta-9-THC P55-80','Exposure','PMID 28648819','literature_case_appraisal.csv','subacute early-adult exposure'],
 ['Behavioral endpoints','Observed outcome','PMID 28648819','literature_case_appraisal.csv','animal behavioral proxies; no formal interaction model'],
 ['Cortical NR1 expression','Observed molecular endpoint','PMID 28648819','literature_case_appraisal.csv','direction is reported in the abstract appraisal'],
 ['Cortical CB1 expression','Observed molecular endpoint','PMID 28648819','literature_case_appraisal.csv','direction is reported in the abstract appraisal'],
 ['ChEMBL target context','Database records','CHEMBL275528/CHEMBL465; CHEMBL218','shared_target_assay_detail.csv','distinct assays; paper-to-dronabinol mapping not asserted'],
 ['AOP contexts','Official AOP metadata','AOP 12, 13, 48','aops.csv; aop_scope_notes.csv','not chemical-specific validation'],
 ['Interpretation boundary','Study appraisal','PMID 28648819','literature_case_appraisal.csv; aop_case_applicability.csv','abstract-level review; AOP fit not asserted']
],columns=['displayed_item','evidence_class','source_record','source_file','limitation'])
case_nodes.to_csv(TAB/'figure2_focal_study_trace.csv',index=False,encoding='utf-8-sig')

summary={
 'figure1':{'aop_event_rows':int(len(events)),'unique_event_ids':int(events.event_id.nunique()),'ker_rows':int(len(kerS)),'aop_ids':[12,13,48],'event_188_352_reciprocal_kers':['12:208 188->352','12:207 352->188','48:208 188->352','48:207 352->188']},
 'figure2':{'case_pmid':28648819,'pcp_chembl_id':'CHEMBL275528','dronabinol_chembl_id':'CHEMBL465','target_chembl_id':'CHEMBL218','pcp_ac50_records':int(len(pcp)),'dronabinol_records':int(len(dron)),'aop_fit':'NOT_ASSERTED','formal_synergy_additivity':'UNCLASSIFIED'}
}
import json
(TAB/'figure_summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
print(json.dumps({'figures':str(OUT),'tables':str(TAB),'aop_event_rows':len(events),'unique_event_ids':events.event_id.nunique(),'ker_rows':len(kerS),'focal_pcp_rows':len(pcp),'focal_dronabinol_rows':len(dron)},ensure_ascii=False))
