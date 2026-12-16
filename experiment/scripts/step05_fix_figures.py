"""Create report-ready evidence figures from stored STEP 05 data only.

No API requests are made. Selection rules for the simplified network are
declared in the function below; the complete source graph remains unchanged.
"""
from pathlib import Path
import textwrap
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import networkx as nx

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "processed"
FIG = ROOT / "experiment" / "figures" / "step05_final"
TAB = ROOT / "experiment" / "tables" / "step05_final"
FIG.mkdir(parents=True, exist_ok=True)
TAB.mkdir(parents=True, exist_ok=True)
plt.rcParams.update({"font.family":"DejaVu Sans", "font.size":9,
                     "pdf.fonttype":42, "ps.fonttype":42,
                     "figure.facecolor":"white", "axes.facecolor":"white"})

def read(path):
    return pd.read_csv(path, low_memory=False)

def shared_target_audit():
    """Export exact saved activity rows for the already approved PCP/THC case."""
    a=read(DATA/"step04_3"/"chembl_activities.csv")
    selected=a[(a["target_chembl_id"]=="CHEMBL218") &
               (a["molecule_chembl_id"].isin(["CHEMBL275528","CHEMBL465"]))].copy()
    keep=["activity_id","molecule_chembl_id","molecule_pref_name","target_chembl_id",
          "target_pref_name","assay_chembl_id","target_organism","target_tax_id",
          "assay_type","assay_description","standard_type","standard_value",
          "standard_units","standard_relation","standard_flag","pchembl_value",
          "activity_comment","data_validity_comment","document_chembl_id","document_year"]
    keep=[c for c in keep if c in selected.columns]
    selected=selected[keep].sort_values(["molecule_chembl_id","standard_type","activity_id"])
    selected.to_csv(TAB/"shared_target_assay_detail.csv",index=False,encoding="utf-8-sig")
    rows=[]
    for mid,name in [("CHEMBL275528","Phencyclidine (PCP)"),("CHEMBL465","Delta-9-tetrahydrocannabinol")]:
        part=selected[selected.molecule_chembl_id==mid]
        endpoint=(part.groupby(["standard_type","standard_units","standard_relation"],dropna=False)
                  .size().reset_index(name="record_count"))
        profile="; ".join(f"{int(r.record_count)} records {r.standard_type or 'Unspecified'} [{r.standard_units or 'unit n/a'}], relation {r.standard_relation or 'n/a'}" for r in endpoint.itertuples())
        rows.append({"chemical_id":mid,"chemical_name":name,"shared_target_id":"CHEMBL218",
          "target_name":"Cannabinoid receptor 1","target_organism":"Homo sapiens",
          "activity_record_count":len(part),"assay_id_count":part.assay_chembl_id.nunique(),
          "endpoint_profile":profile,"interpretation":"Identifier-level shared target in ChEMBL; endpoints/assay systems differ and no mixture interaction, direction, AO, or synergy is inferred.",
          "source_file":"data/processed/step04_3/chembl_activities.csv",
          "source_target_url":"https://www.ebi.ac.uk/chembl/target/CHEMBL218"})
    pd.DataFrame(rows).to_csv(TAB/"shared_target_evidence_summary.csv",index=False,encoding="utf-8-sig")
    return len(selected)

def existing_case_common_node_audit():
    """Resolve only the shared IDs within the already approved PCP/THC case."""
    e=read(DATA/"step05"/"integrated_network_edges.csv")
    pcp_target=e[(e.source_id=="PCP") & (e.target_id=="CHEMBL218")]
    thc_target=e[(e.source_id=="THC9") & (e.target_id=="CHEMBL218")]
    pcp_gene=e[(e.source_id=="D010622") & (e.target_id.astype(str)=="1268") & (e.relationship=="curated chemical-gene relation")]
    thc_uniprot=e[(e.source_id=="P21554") & (e.target_id.astype(str)=="1268") & (e.relationship=="protein-to-gene cross-reference")]
    if min(len(pcp_target),len(thc_target),len(pcp_gene),len(thc_uniprot))==0:
        raise ValueError("Expected approved-case shared identifiers are not present in the validated full network.")
    rows=[
      {"common_node_id":"CHEMBL218","common_node_name":"Cannabinoid receptor 1","node_type":"ChEMBL target",
       "pcp_route":"PCP → CHEMBL218; 2 ChEMBL activity records (AC50 >30,000 nM, functional assay type)",
       "thc_route":"Delta-9-THC → CHEMBL218; 34 ChEMBL activity records across endpoint types",
       "identifier_connection":"Same Target ChEMBL ID; target organism annotated Homo sapiens",
       "source_evidence":"ChEMBL activity records; see shared_target_assay_detail.csv",
       "interpretation_limit":"Assay organism detail not joined for these rows; endpoint and conditions differ; record counts are not effect sizes; shared target does not establish a mixture interaction."},
      {"common_node_id":"1268","common_node_name":"CNR1","node_type":"NCBI Gene",
       "pcp_route":"PCP → CTD chemical D010622 → Gene 1268; one curated record citing PMID 28648819 (mouse context)",
       "thc_route":"Delta-9-THC → CHEMBL218 → UniProt P21554 → Gene 1268 (human target mapping)",
       "identifier_connection":"Exact NCBI Gene ID 1268; routes originate from different databases and biological contexts",
       "source_evidence":"CTD curated association; ChEMBL target/component mapping; UniProt protein-to-gene cross-reference",
       "interpretation_limit":"The CTD citation is not an independent replication of PMID 28648819; mouse literature association and human target mapping are not direction-matched or a chemical-specific AOP."}]
    pd.DataFrame(rows).to_csv(TAB/"existing_case_common_node_summary.csv",index=False,encoding="utf-8-sig")
    return len(rows)

def draw_arrow(ax, p0, p1, color, style="solid", rad=0.0, width=1.5, z=2):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=12,
        connectionstyle=f"arc3,rad={rad}", linewidth=width, color=color,
        linestyle=style, shrinkA=16, shrinkB=16, zorder=z))

def wrapped(s, width=23):
    return "\n".join(textwrap.wrap(str(s), width=width, break_long_words=True, break_on_hyphens=False))

def network_figure():
    edges = read(DATA / "step05" / "integrated_network_edges.csv")
    nodes = read(DATA / "step05" / "integrated_network_nodes.csv")
    # Representative, question-relevant rows from the validated 80/123 graph.
    # Chemical-target assay edges are selected by the exact target identifiers
    # present in the existing graph; no inferred targets are introduced.
    # Include the identifier-level shared CB1 target in the already approved
    # PCP/THC case. This overlap is descriptive and is not a mixture-effect test.
    pairs = {"PCP":{"CHEMBL2094124", "CHEMBL218"}, "THC9":{"CHEMBL218"}}
    selected = edges[
        edges.apply(lambda r: r.source_id in pairs and r.target_id in pairs.get(r.source_id,set()),axis=1)
    ].copy()
    first_nodes=set(selected.source_id)|set(selected.target_id)
    # Use the exact chemical identity crosswalk to show the separately curated CTD lane.
    crosswalk=edges[(edges.source_node_type=="Chemical") & (edges.target_node_type=="CTD chemical") & edges.source_id.isin({"PCP","THC9"})]
    selected=pd.concat([selected,crosswalk]).drop_duplicates()
    # Add exact component links only for selected single-protein targets. The PCP
    # NMDAR node remains a target record; it is not expanded to unmeasured subunits.
    single_targets={"CHEMBL218"}
    components=edges[edges.source_id.isin(single_targets) & (edges.relationship=="target component accession")]
    selected=pd.concat([selected,components]).drop_duplicates()
    protein_ids=set(components.target_id)
    mappings=edges[edges.source_id.isin(protein_ids) & edges.relationship.isin(["protein-to-gene cross-reference","pathway membership"])]
    # Keep at most two pathway membership rows per protein in the presentation
    # map; all original membership records remain in the full validated graph.
    pm=mappings[mappings.relationship=="pathway membership"].sort_values(["source_id","target_id"])
    pm=pm.groupby("source_id",group_keys=False).head(2)
    mappings=pd.concat([mappings[mappings.relationship!="pathway membership"],pm])
    selected=pd.concat([selected,mappings]).drop_duplicates()
    ctd_ids=set(crosswalk.target_id)
    relevant=r"memory|cognit|neurodegener|schizophren|psychosis|psychiatr"
    ctd_gene=edges[edges.source_id.isin(ctd_ids) & (edges.relationship=="curated chemical-gene relation") &
                   edges.target_label.str.fullmatch(r"CNR1|GRIN1",case=False,na=False)]
    ctd_disease=edges[edges.source_id.isin(ctd_ids) & (edges.relationship=="curated chemical-disease association") & edges.target_label.str.contains(relevant,case=False,na=False)]
    ctd_disease=ctd_disease.sort_values(["source_id","target_id"]).groupby("source_id",group_keys=False).head(2)
    ctd_links=pd.concat([ctd_gene,ctd_disease])
    selected=pd.concat([selected,ctd_links]).drop_duplicates()
    ctd_genes=set(ctd_links.loc[ctd_links.target_node_type=="Gene","target_id"])
    ot=edges[edges.source_id.isin(ctd_genes) & (edges.relationship=="target-disease association") & edges.target_label.str.contains(relevant,case=False,na=False)]
    selected=pd.concat([selected,ot]).drop_duplicates()
    selected=selected.drop_duplicates(subset=["source_node_type","source_id","target_node_type","target_id","relationship"])
    keep_ids=set(selected.source_id)|set(selected.target_id)
    n=nodes[nodes.node_id.isin(keep_ids)].copy()
    # Two explicitly separated lanes prevent curated associations and assay
    # records from looking like one continuous causal chain.
    G=nx.MultiDiGraph()
    for row in n.itertuples(): G.add_node(row.node_id, label=row.label, typ=row.node_type)
    for row in selected.itertuples():
        if row.source_id in G and row.target_id in G:
            G.add_edge(row.source_id,row.target_id,relationship=row.relationship,source=row.source_database,
                       evidence=row.evidence_class,records=row.record_count,source_ids=row.source_record_ids,
                       species=row.species_context, note=row.interpretation_note)
    fig,axs=plt.subplots(1,2,figsize=(14,7),layout="constrained")
    palette={"Chemical":"#DCEAF7","ChEMBL target":"#FCE3B2","Protein":"#DDF0DF","Gene":"#E7E2F4","Reactome pathway":"#F4E6D3","Disease":"#F6DADA","Open Targets disease":"#F6DADA"}
    # A: assay/target to protein/pathway records.
    assay_edges=[(u,v,d) for u,v,key,d in G.edges(data=True,keys=True) if d["source"] in ("ChEMBL","ChEMBL / UniProt","UniProt","Reactome")]
    assay_nodes={z for u,v,d in assay_edges for z in (u,v)}
    positions={"PCP":(0,1),"THC9":(0,-1),"CHEMBL2094124":(1,1),"CHEMBL218":(1,-1),"P21554":(2,-1)}
    # Attach exact pathway/gene members to stable vertical slots.
    gene_nodes=sorted([z for z in assay_nodes if G.nodes[z]["typ"]=="Gene" and z not in positions],key=lambda z:G.nodes[z]["label"])
    path_nodes=sorted([z for z in assay_nodes if G.nodes[z]["typ"]=="Pathway" and z not in positions],key=lambda z:G.nodes[z]["label"])
    for i,z in enumerate(gene_nodes): positions[z]=(2.9,.2-i*.7)
    for i,z in enumerate(path_nodes): positions[z]=(3.8,.55-i*1.1)
    ax=axs[0]; ax.set_title("A  ChEMBL → UniProt → Reactome",loc="left",fontsize=11,weight="bold")
    ax.text(.03,.94,"Solid: recorded assay or identifier/component mapping. Dashed: pathway membership.",transform=ax.transAxes,fontsize=7.2,va="top")
    for u,v,d in assay_edges:
        if u not in positions or v not in positions: continue
        rel=str(d["relationship"]).lower(); solid=any(k in rel for k in ["assay activity","component","identifier"])
        draw_arrow(ax,positions[u],positions[v],"#416B8C" if solid else "#777777","solid" if solid else "dashed",width=1.2)
    for z in assay_nodes:
        if z not in positions: continue
        x,y=positions[z]; a=G.nodes[z]; box=FancyBboxPatch((x-.36,y-.28),.72,.56,boxstyle="round,pad=.035,rounding_size=.06",facecolor=palette.get(a["typ"],"#EEEEEE"),edgecolor="#44515C",linewidth=.8,zorder=4)
        ax.add_patch(box)
        shown=a["label"]
        if z=="CHEMBL218": shown="Cannabinoid receptor 1\n(shared target)"
        ax.text(x,y+.065,wrapped(shown,16),ha="center",va="center",fontsize=6.5,zorder=5)
        ax.text(x,y-.205,f"{a['typ']} · {z}",ha="center",va="center",fontsize=4.8,color="#4B5563",zorder=5)
    ax.set_xlim(-.5,4.2); ax.set_ylim(-2,2); ax.axis("off")
    # B: exact chemical crosswalk followed by curated CTD/OT associations.
    assoc_edges=[(u,v,d) for u,v,key,d in G.edges(data=True,keys=True) if d["source"] in ("INCB / PubChem / CTD","CTD","Open Targets")]
    assoc_nodes={z for u,v,d in assoc_edges for z in (u,v)}
    cols={"Chemical":0,"CTD chemical":1,"Gene":2,"Disease":3,"Open Targets disease":3}
    pos_b={}; groups={}
    for z in assoc_nodes: groups.setdefault(cols.get(G.nodes[z]["typ"],2),[]).append(z)
    for x,group in groups.items():
        group=sorted(group,key=lambda z:G.nodes[z]["label"])
        for i,z in enumerate(group): pos_b[z]=(x,(len(group)-1)/2-i)
    ax=axs[1]; ax.set_title("B  Chemical identity → CTD / disease associations",loc="left",fontsize=11,weight="bold")
    ax.text(.03,.94,"Dashed: exact crosswalk or curated association; not causal evidence.",transform=ax.transAxes,fontsize=7.2,va="top")
    for u,v,d in assoc_edges: draw_arrow(ax,pos_b[u],pos_b[v],"#777777","dashed",width=1.2)
    for z,(x,y) in pos_b.items():
        a=G.nodes[z]; box=FancyBboxPatch((x-.38,y-.27),.76,.54,boxstyle="round,pad=.035,rounding_size=.06",facecolor=palette.get(a["typ"],"#EEEEEE"),edgecolor="#44515C",linewidth=.8,zorder=4)
        ax.add_patch(box); ax.text(x,y+.045,wrapped(a["label"],17),ha="center",va="center",fontsize=6.8,zorder=5); ax.text(x,y-.18,f"{a['typ']} · {z}",ha="center",va="center",fontsize=5.1,color="#4B5563",zorder=5)
    for x,t in [(0,"Chemical ID"),(1,"CTD ID"),(2,"Gene ID"),(3,"Disease term")]: ax.text(x, max(1.5,len(max(groups.values(),key=len))/2+.8),t,ha="center",va="top",weight="bold",fontsize=7.0,color="#243746")
    ax.set_xlim(-.55,3.55); ax.set_ylim(-max(2.3,max((len(v) for v in groups.values()),default=1)/2+1),max(2.3,max((len(v) for v in groups.values()),default=1)/2+1)); ax.axis("off")
    fig.suptitle("Simplified Integrated Database Linkage Map",fontsize=15,weight="bold")
    fig.text(.5,.01,"PCP and delta-9-THC share ChEMBL target CHEMBL218; different assay endpoints do not test a mixture effect. Other links show database records, pathway membership, or curated associations—not a continuous causal chain or chemical-specific AOP.",ha="center",fontsize=7.2,color="#3E4C59")
    fig.savefig(FIG/"simplified_integrated_database_network.png",dpi=320)
    fig.savefig(FIG/"simplified_integrated_database_network.pdf")
    # Preserve the exact source rows used for every rendered link.
    rows=[]
    for u,v,key,d in G.edges(data=True,keys=True):
        rows.append({"source_id":u,"source_label":G.nodes[u]["label"],"source_type":G.nodes[u]["typ"],
                     "target_id":v,"target_label":G.nodes[v]["label"],"target_type":G.nodes[v]["typ"],
                     "relationship":d["relationship"],"database":d["source"],"evidence_class":d["evidence"],
                     "species_context":d["species"],"record_count":d["records"],"source_record_ids":d["source_ids"],
                     "interpretation_note":d["note"],"selection_rule":"Question-relevant representative edges selected from validated STEP05 network; no new edge inferred."})
    pd.DataFrame(rows).to_csv(TAB/"simplified_network_edges.csv",index=False,encoding="utf-8-sig")
    return len(G),G.number_of_edges()

def evidence_map():
    # Use the final reviewed source register, including the separate adult-rat context paper.
    case=read(ROOT/"experiment"/"tables"/"literature_validation.csv")
    out=[]
    fig,axs=plt.subplots(3,1,figsize=(12,11),layout="constrained")
    colors={"study":"#DCEAF7","direct":"#DDF0DF","context":"#FCE3B2","gap":"#F6DADA"}
    panels=[
      ("A  Sequential PCP → Δ9-THC mouse study (PMID 28648819)",
       [("Exposure sequence", "PCP once at P7\n→ subacute Δ9-THC, P55–80", "study"),
        ("Observed in this study", "Potentiation reported for selected locomotor, NOR and MWM outcomes; cortical NR1/CB1 expression changes", "direct"),
        ("Contextual counterexample (PMID 32163506)", "Different adult rat model: subchronic PCP. THC effects varied by dose and endpoint; low dose improved some measures, while amphetamine hyperactivity was unchanged.", "context"),
        ("AO 341 interpretation", "Memory tasks overlap conceptually with AO 341, but behavioral proxies and distinct models cannot be pooled as one effect.", "context"),
        ("Evidence boundary", "Abstract-level; synergy/additivity unclassified; AOP 12/13/48 not asserted. AO 352 and psychiatric screens are supplemental associations, not endpoints in this study.", "gap")]),
      ("B  Acute cocaine–ethanol human interaction study (PMID 14636972)",
       [("Study design", "Double-blind crossover; 10 healthy adults; ethanol before IV cocaine", "study"),
        ("Directly observed", "Cocaethylene formation (17 ± 6% mean conversion) and reduced urinary benzoylecgonine; greater subjective intoxication reported", "direct"),
        ("Interaction class", "Pharmacokinetic interaction demonstrated; not an AO 341 experiment or formal synergy/additivity test", "context"),
        ("Evidence boundary", "Acute small volunteer study; no evidence here for long-term cognition or a chemical-specific AOP", "gap")]),
      ("C  Methadone–CYP2B6 pharmacogenomic guideline (PMID 38863207)",
       [("Evidence source", "CPIC guideline synthesizing clinical pharmacogenetic literature", "study"),
        ("Supported finding", "CYP2B6 variation affects methadone pharmacokinetics, especially S-methadone exposure", "direct"),
        ("Clinical actionability", "Evidence does not support routine genotype-based change to standard methadone prescribing", "context"),
        ("Evidence boundary", "Not a combination study; no patient-level probability or individual adverse-event prediction", "gap")])]
    for ax,(title,items) in zip(axs,panels):
        ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis("off"); ax.set_title(title,loc="left",fontsize=12,weight="bold",pad=7)
        w=.17 if len(items)==5 else .22
        xs=[.02 + i*((.96-w)/(len(items)-1)) for i in range(len(items))]
        h=.55; y=.22
        for i,(head,body,kind) in enumerate(items):
            x=xs[i]
            patch=FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.012,rounding_size=.015",facecolor=colors[kind],edgecolor="#5B6770",linewidth=.9)
            ax.add_patch(patch); ax.text(x+w/2,y+h-.06,wrapped(head,20),ha="center",va="top",fontsize=8 if len(items)==5 else 9,weight="bold")
            ax.text(x+w/2,y+h-.17,wrapped(body,22 if len(items)==5 else 28),ha="center",va="top",fontsize=7 if len(items)==5 else 8,linespacing=1.2)
            out.append({"panel":title,"step":i+1,"evidence_role":kind,"heading":head,"content":body,"link_semantics":"The adult-rat context box is independent and disconnected; remaining within-case links organize design/interpretation, not a chemical-specific causal chain."})
            if len(items)==5:
                # Panel A's fifth box is a distinct adult-rat context study,
                # not another step in the neonatal-mouse evidence chain.
                if i==0:
                    draw_arrow(ax,(x+w,y+h/2),(xs[1],y+h/2),"#44515C","solid",width=1.2)
                elif i==3:
                    draw_arrow(ax,(x+w,y+h/2),(xs[4],y+h/2),"#7A6A9A","dashed",width=1.2)
            elif i<3:
                draw_arrow(ax,(x+w,y+h/2),(xs[i+1],y+h/2),"#44515C","solid" if kind in ("study","direct") else "dashed",width=1.2)
        ax.text(.5,.08,"Solid connector = study design or directly reported observation within this case. Dashed connector = interpretation/context only.",ha="center",va="center",fontsize=7.5,color="#44515C")
    fig.suptitle("Biological Process and Interaction Evidence Map",fontsize=16,weight="bold")
    fig.savefig(FIG/"biological_process_interaction_evidence_map.png",dpi=320)
    fig.savefig(FIG/"biological_process_interaction_evidence_map.pdf")
    pd.DataFrame(out).to_csv(TAB/"biological_process_interaction_evidence_map_data.csv",index=False,encoding="utf-8-sig")
    # Source traceability table: case IDs are cross-walked to the verified appraisal rows.
    case.to_csv(TAB/"case_evidence_source_data.csv",index=False,encoding="utf-8-sig")

if __name__=="__main__":
    shared_records=shared_target_audit()
    common_nodes=existing_case_common_node_audit()
    n,e=network_figure(); evidence_map()
    print(f"Simplified network: {n} nodes, {e} edges")
    print(f"Shared-target assay detail rows: {shared_records}")
    print(f"Identifier-resolved common nodes in approved case: {common_nodes}")
    print(f"Figures written under {FIG.relative_to(ROOT)}; source tables under {TAB.relative_to(ROOT)}")
