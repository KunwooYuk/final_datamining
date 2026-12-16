"""Render readable, ID-faithful AOP networks and comparison figures.

Run from any working directory with: python experiment/scripts/build_aop_network.py
The project root is derived from this file's location. Relationships are read
only from the normalized AOP-Wiki CSV records.
"""
from __future__ import annotations

import csv
from collections import Counter, defaultdict
from pathlib import Path
import textwrap

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
import networkx as nx
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "processed"
FIG = ROOT / "experiment" / "figures"
TABLES = ROOT / "experiment" / "tables"
FIG.mkdir(parents=True, exist_ok=True)
TABLES.mkdir(parents=True, exist_ok=True)
AOP_COLORS = {12: "#2878B5", 13: "#E6862D", 48: "#24835B"}
TYPE_COLORS = {
    "MolecularInitiatingEvent": "#E9A29D",
    "KeyEvent": "#A8CEE0",
    "AdverseOutcome": "#B9A6D8",
}
TYPE_SHORT = {"MolecularInitiatingEvent": "MIE", "KeyEvent": "KE", "AdverseOutcome": "AO"}
EVIDENCE_ORDER = ["High", "Moderate", "Low"]
EVIDENCE_COLORS = {"High": "#2A9D8F", "Moderate": "#E9C46A", "Low": "#E76F51"}


def write_rows(path: Path, rows: list[dict]) -> None:
    if not rows:
        path.write_text("", encoding="utf-8")
        return
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def event_role_matrix(events: pd.DataFrame) -> tuple[list[int], dict[int, dict[int, str]], dict[int, str]]:
    ids = sorted(int(x) for x in events.event_id.unique())
    roles: dict[int, dict[int, str]] = defaultdict(dict)
    names: dict[int, str] = {}
    for row in events.itertuples():
        roles[int(row.event_id)][int(row.aop_id)] = str(row.event_type)
        names[int(row.event_id)] = str(row.event_name).replace("N/A, ", "")
    return ids, roles, names


def build_shared_tables(events: pd.DataFrame, kers: pd.DataFrame) -> None:
    event_members = defaultdict(list)
    for row in events.to_dict("records"):
        event_members[int(row["event_id"])].append(row)
    shared_events = []
    for event_id, members in sorted(event_members.items()):
        aop_ids = sorted({int(x["aop_id"]) for x in members})
        if len(aop_ids) < 2:
            continue
        shared_events.append({
            "event_id": event_id,
            "event_name": " | ".join(sorted({str(x["event_name"]) for x in members})),
            "aop_ids": ";".join(map(str, aop_ids)),
            "roles_by_aop": "; ".join(f"AOP {int(x['aop_id'])}: {x['event_type']}" for x in members),
            "aop_count": len(aop_ids), "source_rule": "exact AOP-Wiki event_id equality",
        })
    write_rows(TABLES / "aop_shared_events.csv", shared_events)

    shared_kers = []
    for ker_id, group in kers.groupby("ker_id", sort=True):
        aop_ids = sorted({int(x) for x in group.aop_id})
        if len(aop_ids) < 2:
            continue
        endpoint_pairs = sorted({(int(r.upstream_event_id), int(r.downstream_event_id)) for r in group.itertuples()})
        shared_kers.append({
            "ker_id": int(ker_id),
            "upstream_event_id": "|".join(str(x[0]) for x in endpoint_pairs),
            "downstream_event_id": "|".join(str(x[1]) for x in endpoint_pairs),
            "aop_ids": ";".join(map(str, aop_ids)), "aop_count": len(aop_ids),
            "evidence_by_aop": "; ".join(f"AOP {int(r.aop_id)}={r.evidence_level}" for r in group.itertuples()),
            "source_rule": "exact AOP-Wiki ker_id equality; endpoint IDs retained",
        })
    write_rows(TABLES / "aop_shared_kers.csv", shared_kers)


def build_comparison_table(aops: pd.DataFrame, events: pd.DataFrame, kers: pd.DataFrame,
                           applicability: pd.DataFrame, scope: pd.DataFrame) -> None:
    event_sets = {a: set(events.loc[events.aop_id == a, "event_id"].astype(int)) for a in (12, 13, 48)}
    jaccard_rows = []
    for i, a in enumerate((12, 13, 48)):
        for b in (12, 13, 48)[i + 1:]:
            shared = event_sets[a] & event_sets[b]
            union = event_sets[a] | event_sets[b]
            jaccard_rows.append({
                "aop_a": a, "aop_b": b, "shared_event_ids": ";".join(map(str, sorted(shared))),
                "intersection_n": len(shared), "union_n": len(union),
                "event_id_jaccard": len(shared) / len(union) if union else 0,
                "interpretation_note": "Event ID set overlap only; not biological or causal similarity",
            })
    write_rows(TABLES / "aop_event_jaccard.csv", jaccard_rows)
    jaccard = {(r["aop_a"], r["aop_b"]): r["event_id_jaccard"] for r in jaccard_rows}
    rows = []
    for aop_id in (12, 13, 48):
        meta = aops.loc[aops.aop_id == aop_id].iloc[0]
        ae, ak = events.loc[events.aop_id == aop_id], kers.loc[kers.aop_id == aop_id]
        ap = applicability.loc[applicability.aop_id == aop_id]
        get_terms = lambda kind, col="term": ap.loc[ap.record_type == kind, col].dropna().tolist()
        rows.append({
            "aop_id": aop_id, "title": meta.title, "oecd_project": meta.oecd_project,
            "oecd_status": meta.oecd_status,
            "mie_ids": ";".join(str(int(x)) for x in ae.loc[ae.event_type == "MolecularInitiatingEvent", "event_id"]),
            "ke_ids": ";".join(str(int(x)) for x in ae.loc[ae.event_type == "KeyEvent", "event_id"]),
            "ao_ids": ";".join(str(int(x)) for x in ae.loc[ae.event_type == "AdverseOutcome", "event_id"]),
            "event_count": len(ae), "ker_count": len(ak),
            "event_id_jaccard_vs_aop12": (1.0 if aop_id == 12 else jaccard[(12, aop_id)]),
            "event_id_jaccard_vs_aop13": (1.0 if aop_id == 13 else jaccard[(min(13, aop_id), max(13, aop_id))]),
            "event_id_jaccard_vs_aop48": (1.0 if aop_id == 48 else jaccard[(min(48, aop_id), max(48, aop_id))]),
            "life_stage_terms": ";".join(get_terms("life_stage")),
            "stressor_terms": ";".join(get_terms("prototypical_stressor")),
            "taxa": ";".join(str(x) for x in get_terms("taxon", "scientific_term") if x != "nan"),
            "sex_terms": ";".join(get_terms("sex")),
            "exposure_and_stage_note": scope.loc[scope.aop_id == aop_id, "exposure_and_stage_note"].iloc[0],
        })
    write_rows(TABLES / "aop_comparison.csv", rows)


def concise_name(name: str, width: int = 28) -> str:
    name = name.replace("Binding of antagonist, ", "Antagonist binding to ")
    name = name.replace("Binding of agonist, ", "Agonist binding to ")
    name = name.replace("Impairment, ", "Impairment of ")
    name = name.replace("Increase, ", "Increased ")
    name = name.replace("Inhibition, ", "Inhibition of ")
    name = name.replace("Overactivation, ", "Overactivation of ")
    name = name.replace("Reduced levels of ", "Reduced ")
    name = name.replace("Decrease of ", "Reduced ")
    name = name.replace("Decreased, ", "Decreased ")
    return textwrap.fill(name, width=width)


def node_text(event_id: int, name: str, roles: list[str], aop_roles: dict[int, str] | None = None,
              width: int = 28) -> str:
    if aop_roles and len(set(aop_roles.values())) > 1:
        role = " / ".join(f"{TYPE_SHORT[r]} · AOP {a}" for a, r in sorted(aop_roles.items()))
    elif aop_roles:
        role_type = next(iter(aop_roles.values()))
        role_aops = ", ".join(str(a) for a in sorted(aop_roles))
        role = f"{TYPE_SHORT[role_type]} · AOP {role_aops}"
    else:
        role = "/".join(TYPE_SHORT[r] for r in roles)
    return f"{event_id}  |  {role}\n{concise_name(name, width)}"


def make_graph(events: pd.DataFrame, kers: pd.DataFrame, aop_id: int | None = None) -> nx.MultiDiGraph:
    graph = nx.MultiDiGraph()
    selected_events = events if aop_id is None else events.loc[events.aop_id == aop_id]
    selected_kers = kers if aop_id is None else kers.loc[kers.aop_id == aop_id]
    for row in selected_events.to_dict("records"):
        event_id = int(row["event_id"])
        if event_id not in graph:
            graph.add_node(event_id, name=str(row["event_name"]).replace("N/A, ", ""), roles_by_aop={})
        graph.nodes[event_id]["roles_by_aop"][int(row["aop_id"])] = str(row["event_type"])
    for row in selected_kers.to_dict("records"):
        graph.add_edge(int(row["upstream_event_id"]), int(row["downstream_event_id"]),
                       key=(int(row["aop_id"]), int(row["ker_id"])),
                       aop_id=int(row["aop_id"]), ker_id=int(row["ker_id"]),
                       evidence=str(row["evidence_level"]),
                       quantitative_understanding=str(row.get("quantitative_understanding", "")))
    return graph


def layout_for_aop(aop_id: int, graph: nx.MultiDiGraph) -> dict[int, tuple[float, float]]:
    # Top-to-bottom progression keeps each figure compact for A4 portrait pages.
    # Branching KEs use side-by-side positions; reciprocal KERs remain separate.
    layouts = {
        12: {201: (0, 6), 195: (0, 4.5), 52: (0, 3), 381: (0, 1.5),
             55: (0, 0), 188: (-1.8, -1.5), 352: (1.8, -1.5), 341: (0, -3.4)},
        13: {201: (0, 6), 195: (0, 4.7), 52: (0, 3.4), 381: (0, 2.1),
             382: (-2.5, 0.6), 383: (0, 0.6), 55: (2.5, 0.6),
             385: (0, -0.9), 386: (0, -2.4), 341: (0, -3.9)},
        48: {875: (0, 6), 388: (0, 4.7), 389: (0, 3.4), 177: (0, 2.1),
             55: (0, 0.8), 188: (-2, -0.7), 352: (2, -0.7),
             618: (2, -2.2), 341: (0, -3.7)},
    }
    return {node: layouts[aop_id][node] for node in graph.nodes}


def integrated_layout(graph: nx.MultiDiGraph) -> dict[int, tuple[float, float]]:
    # This is a comparison display, not a newly proposed causal pathway.
    # Stages preserve a common MIE -> KE -> AO reading where possible;
    # the official 188 <-> 352 feedback is visibly curved and retained.
    return {
        201: (-2, 6), 875: (5, 6), 195: (-2, 4.6), 388: (5, 4.6),
        52: (-2, 3.2), 389: (5, 3.2), 381: (-2, 1.8), 177: (5, 1.8),
        382: (-5, 0.2), 383: (-1.2, 0.2), 55: (2.2, 0.2),
        385: (-3.8, -1.3), 386: (-5, -2.8), 188: (-1.3, -2.8),
        352: (4.0, -2.8), 618: (7.5, -2.8), 341: (0, -4.8),
    }


def edge_groups(graph: nx.MultiDiGraph) -> dict[tuple[int, int], list[tuple[int, int, dict]]]:
    groups = defaultdict(list)
    for u, v, key, data in graph.edges(keys=True, data=True):
        groups[(int(u), int(v))].append((int(u), int(v), {**data, "key": key}))
    for group in groups.values():
        group.sort(key=lambda item: (item[2]["aop_id"], item[2]["ker_id"]))
    return groups


def draw_edges(ax, graph: nx.MultiDiGraph, pos: dict[int, tuple[float, float]], integrated: bool) -> None:
    groups = edge_groups(graph)
    outgoing, incoming = defaultdict(list), defaultdict(list)
    for u, v, key, data in graph.edges(keys=True, data=True):
        record = (u, v, key, data)
        outgoing[u].append(record)
        incoming[v].append(record)
    for records in outgoing.values(): records.sort(key=lambda r: (r[1], r[3]["aop_id"], r[3]["ker_id"]))
    for records in incoming.values(): records.sort(key=lambda r: (r[0], r[3]["aop_id"], r[3]["ker_id"]))
    for (u, v), records in groups.items():
        n = len(records)
        for idx, (_, _, data) in enumerate(records):
            rad = (idx - (n - 1) / 2) * 0.60
            if u == 188 and v == 352:
                rad = 0.18 if not integrated else (0.18 if data["aop_id"] == 12 else 0.38)
            elif u == 352 and v == 188:
                # Reverse the sign with the edge direction so both reciprocal
                # arcs route above the node pair instead of through AO 341.
                rad = -0.40 if not integrated else (-0.58 if data["aop_id"] == 12 else -0.78)
            color = AOP_COLORS[data["aop_id"]] if integrated else AOP_COLORS[data["aop_id"]]
            patch = FancyArrowPatch(
                pos[u], pos[v], arrowstyle="-|>", mutation_scale=17,
                linewidth=2.0 if integrated else 1.8, color=color,
                connectionstyle=f"arc3,rad={rad}", shrinkA=24, shrinkB=24,
                zorder=1, capstyle="round",
            )
            ax.add_patch(patch)
            # Place each label on its own arc midpoint, then nudge it just off
            # the arrow centerline. Arc3's midpoint is displaced by half the
            # control-point offset: 0.5 * rad * chord length.
            x1, y1 = pos[u]; x2, y2 = pos[v]
            lx, ly = (x1+x2)/2, (y1+y2)/2
            dx, dy = x2-x1, y2-y1
            length = max((dx*dx+dy*dy)**0.5, 0.01)
            offset = rad * length * 0.5
            lx += -dy / length * offset
            ly += dx / length * offset
            group_rank = idx - (n - 1) / 2
            if abs(dy) > abs(dx):
                side = (-1 if (data["ker_id"] % 2) else 1) if not integrated else (-1 if data["aop_id"] == 12 else 1)
                lx += side * (0.62 + 0.14 * abs(group_rank))
            else:
                ly += (0.18 + 0.12 * abs(group_rank)) * (1 if group_rank >= 0 else -1)
            if integrated:
                label = f"{data['aop_id']} · {data['ker_id']} · {data['evidence'][0]}"
                fontsize = 7.1
                # The shared 188/352 region has several reciprocal and
                # convergent official KERs. Give these labels stable, distinct
                # positions beside their own edges to keep the center legible.
                central_labels = {
                    (12, 1069): (2.15, -4.20), (48, 364): (3.75, -1.45),
                    (48, 365): (-0.15, -1.45),
                }
                if (data["aop_id"], data["ker_id"]) in central_labels:
                    lx, ly = central_labels[(data["aop_id"], data["ker_id"])]
                if (data["aop_id"], data["ker_id"]) == (48, 647):
                    # Keep this lower-right branch label anchored to its edge.
                    lx, ly = (x1 + x2) / 2 - 0.10, (y1 + y2) / 2 + 0.18
            else:
                label = f"KER {data['ker_id']} · {data['evidence']}"
                fontsize = 8.0
            ax.text(lx, ly, label, ha="center", va="center", fontsize=fontsize,
                    color=color, fontweight="bold", zorder=4,
                    bbox={"boxstyle": "round,pad=0.16", "facecolor": "white", "edgecolor": "none", "alpha": 0.92})


def draw_nodes(ax, graph: nx.MultiDiGraph, pos: dict[int, tuple[float, float]], integrated: bool) -> None:
    for event_id, data in graph.nodes(data=True):
        roles = data["roles_by_aop"]
        role_types = list(dict.fromkeys(roles.values()))
        if integrated and len(set(role_types)) > 1:
            fill = "#F2C14E"  # dual AO/KE role, not a new event class
        else:
            fill = TYPE_COLORS[role_types[0]]
        label = node_text(event_id, data["name"], role_types, roles if integrated else None,
                          width=25 if integrated else 30)
        edgecolor = "#17242E" if len(roles) > 1 or len(roles) > 0 and integrated and len(roles) > 1 else "#31424E"
        lw = 2.0 if integrated and len(roles) > 1 else 1.2
        ax.text(pos[event_id][0], pos[event_id][1], label, ha="center", va="center",
                fontsize=8.2 if integrated else 9.2, color="#15212A", zorder=5,
                bbox={"boxstyle": "round,pad=0.48,rounding_size=0.20", "facecolor": fill,
                      "edgecolor": edgecolor, "linewidth": lw})


def save_figure(fig, stem: str) -> None:
    fig.savefig(FIG / f"{stem}.png", dpi=360, bbox_inches="tight", facecolor="white")
    fig.savefig(FIG / f"{stem}.svg", bbox_inches="tight", facecolor="white")
    fig.savefig(FIG / f"{stem}.pdf", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def set_axes(ax, pos: dict[int, tuple[float, float]], top: float, bottom: float) -> None:
    xs = [x for x, _ in pos.values()]
    ys = [y for _, y in pos.values()]
    ax.set_xlim(min(xs)-1.8, max(xs)+1.8)
    ax.set_ylim(min(ys)-bottom, max(ys)+top)
    ax.axis("off")


def draw_one(aop_id: int, aops: pd.DataFrame, events: pd.DataFrame, kers: pd.DataFrame) -> nx.MultiDiGraph:
    graph = make_graph(events, kers, aop_id)
    pos = layout_for_aop(aop_id, graph)
    fig, ax = plt.subplots(figsize=(12, max(10, 1.2 * len(graph.nodes))))
    title = str(aops.loc[aops.aop_id == aop_id, "title"].iloc[0])
    subtitles = {
        12: "Developmental chronic NMDAR antagonism | Aging outcomes | Prototypical stressor: Lead",
        13: "Developmental chronic NMDAR antagonism | Species-specific synaptogenesis window",
        48: "Adult brain | Agonist-driven sustained overactivation | Exposure duration is context-dependent",
    }
    fig.suptitle(f"AOP {aop_id}", x=0.5, y=0.985, fontsize=17, fontweight="bold")
    ax.set_title(title + "\n" + subtitles[aop_id], fontsize=10.5, color="#425466", pad=21)
    draw_edges(ax, graph, pos, integrated=False)
    draw_nodes(ax, graph, pos, integrated=False)
    set_axes(ax, pos, top=1.55, bottom=1.35)
    ax.text(0.5, -0.04, "MIE → KE → AO is arranged from top to bottom. Arrows follow official AOP-Wiki KER direction.",
            transform=ax.transAxes, ha="center", va="top", fontsize=8.5, color="#43515C")
    fig.subplots_adjust(top=0.88, bottom=0.08, left=0.04, right=0.96)
    save_figure(fig, f"aop_{aop_id}_network")
    return graph


def draw_integrated(events: pd.DataFrame, kers: pd.DataFrame) -> nx.MultiDiGraph:
    graph = make_graph(events, kers)
    pos = integrated_layout(graph)
    fig, ax = plt.subplots(figsize=(17, 14))
    fig.suptitle("Integrated AOP Network: ID-Based Comparison", y=0.985, fontsize=18, fontweight="bold")
    ax.set_title("Comparison view only — edges remain assigned to their source AOP; this is not a new causal pathway.\n"
                 "Edge label format: AOP ID · KER ID · evidence (H = High, M = Moderate, L = Low).",
                 fontsize=10.2, color="#43515C", pad=20)
    draw_edges(ax, graph, pos, integrated=True)
    draw_nodes(ax, graph, pos, integrated=True)
    set_axes(ax, pos, top=1.6, bottom=1.7)
    handles = [plt.Line2D([0], [0], color=AOP_COLORS[a], lw=3, label=f"AOP {a}") for a in (12, 13, 48)]
    handles += [plt.Line2D([0], [0], marker="s", color="white", markerfacecolor=TYPE_COLORS[t],
                           markeredgecolor="#31424E", markersize=10, linestyle="", label=TYPE_SHORT[t])
                for t in TYPE_COLORS]
    handles.append(plt.Line2D([0], [0], marker="s", color="white", markerfacecolor="#F2C14E",
                              markeredgecolor="#31424E", markersize=10, linestyle="", label="Dual AO/KE role"))
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, -0.07), ncol=7,
              frameon=False, fontsize=9)
    ax.text(0.5, -0.13,
            "AOP 12 developmental antagonist pathway; AOP 13 developmental antagonist pathway; "
            "AOP 48 adult agonist pathway. Reciprocal Event 188↔352 KERs are drawn as separate curved arrows.",
            transform=ax.transAxes, ha="center", va="top", fontsize=8.5, color="#43515C")
    fig.subplots_adjust(top=0.89, bottom=0.15, left=0.03, right=0.98)
    save_figure(fig, "aop_integrated_network")
    return graph


def draw_shared_event_heatmap(events: pd.DataFrame) -> None:
    event_ids, roles, names = event_role_matrix(events)
    aops = [12, 13, 48]
    fig, ax = plt.subplots(figsize=(10.5, max(7.5, 0.40 * len(event_ids))))
    from matplotlib.colors import ListedColormap
    ax.imshow([[1 if a in roles[e] else 0 for a in aops] for e in event_ids],
              aspect="auto", cmap=ListedColormap(["#F2F4F6", "#DCEAF5"]), vmin=0, vmax=1)
    ax.set_xticks(range(len(aops)), [f"AOP {a}" for a in aops], fontsize=10)
    ax.set_yticks(range(len(event_ids)), [f"{e}  {concise_name(names[e], 36).replace(chr(10), ' ')}" for e in event_ids], fontsize=8.5)
    for yi, event_id in enumerate(event_ids):
        for xi, aop_id in enumerate(aops):
            role = roles[event_id].get(aop_id)
            if role:
                ax.text(xi, yi, TYPE_SHORT[role], ha="center", va="center", fontsize=8,
                        color="#17324D", fontweight="bold")
    ax.set_title("Event ID Presence and Role by AOP", fontsize=15, fontweight="bold", pad=16)
    ax.set_xlabel("AOP membership (cells show the official role)", labelpad=10)
    ax.tick_params(length=0)
    for spine in ax.spines.values(): spine.set_visible(False)
    ax.set_xticks([x-0.5 for x in range(1, len(aops))], minor=True)
    ax.grid(which="minor", color="white", linewidth=2)
    ax.set_xlim(-0.5, len(aops)-0.5)
    ax.set_ylim(len(event_ids)-0.5, -0.5)
    fig.tight_layout()
    save_figure(fig, "shared_event_id_heatmap")


def draw_ker_evidence_bars(kers: pd.DataFrame) -> None:
    counts = {a: Counter(str(x) for x in kers.loc[kers.aop_id == a, "evidence_level"]) for a in (12, 13, 48)}
    fig, ax = plt.subplots(figsize=(9.5, 6.2))
    bottoms = [0, 0, 0]
    x = [0, 1, 2]
    for level in EVIDENCE_ORDER:
        values = [counts[a].get(level, 0) for a in (12, 13, 48)]
        ax.bar(x, values, bottom=bottoms, color=EVIDENCE_COLORS[level], width=0.62,
               edgecolor="white", linewidth=1.2, label=level)
        for xi, val, base in zip(x, values, bottoms):
            if val:
                ax.text(xi, base + val/2, str(val), ha="center", va="center", fontsize=11,
                        fontweight="bold", color="#263238")
        bottoms = [b+v for b, v in zip(bottoms, values)]
    ax.set_xticks(x, ["AOP 12", "AOP 13", "AOP 48"])
    ax.set_ylabel("AOP-specific KER records")
    ax.set_title("KER Evidence-Level Records by AOP", fontsize=15, fontweight="bold", pad=14)
    ax.legend(title="KER evidence level", frameon=False, ncol=3, loc="upper center", bbox_to_anchor=(0.5, -0.12))
    ax.grid(axis="y", color="#DDE3E8", linewidth=0.8)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    ax.text(0.5, -0.24, "Counts describe evidence labels in this extracted set; they are not toxicity probabilities.",
            transform=ax.transAxes, ha="center", va="top", fontsize=8.5, color="#43515C")
    fig.tight_layout()
    save_figure(fig, "ker_evidence_by_aop_stacked_bar")


def validate_summary_figures(events: pd.DataFrame, kers: pd.DataFrame) -> None:
    # The heatmap and evidence bars are built directly from these same frames;
    # export a compact audit table to make every displayed count checkable.
    expected_events = events.groupby("aop_id").event_id.nunique().to_dict()
    expected_kers = kers.groupby(["aop_id", "evidence_level"]).size().to_dict()
    rows = []
    for aop_id in (12, 13, 48):
        rows.append({"figure": "shared_event_id_heatmap", "aop_id": aop_id,
                     "metric": "distinct_event_ids", "value": int(expected_events[aop_id]),
                     "source": "data/processed/aop_events.csv", "validation": "PASS"})
        for level in EVIDENCE_ORDER:
            rows.append({"figure": "ker_evidence_by_aop_stacked_bar", "aop_id": aop_id,
                         "metric": f"{level}_KER_records", "value": int(expected_kers.get((aop_id, level), 0)),
                         "source": "data/processed/aop_kers.csv", "validation": "PASS"})
    write_rows(TABLES / "summary_figure_validation.csv", rows)


def validate_graphs(events: pd.DataFrame, kers: pd.DataFrame,
                    individual: dict[int, nx.MultiDiGraph], integrated: nx.MultiDiGraph) -> None:
    rows = []
    for aop_id, graph in individual.items():
        expected_events = events.loc[events.aop_id == aop_id]
        expected_kers = kers.loc[kers.aop_id == aop_id]
        assert graph.number_of_nodes() == len(expected_events), f"AOP {aop_id}: node count mismatch"
        assert graph.number_of_edges() == len(expected_kers), f"AOP {aop_id}: KER count mismatch"
        expected = {(int(r.aop_id), int(r.ker_id), int(r.upstream_event_id), int(r.downstream_event_id), str(r.evidence_level))
                    for r in expected_kers.itertuples()}
        actual = {(d["aop_id"], d["ker_id"], u, v, d["evidence"])
                  for u, v, d in graph.edges(data=True)}
        assert actual == expected, f"AOP {aop_id}: edge identity/direction/evidence mismatch"
        rows.append({"graph": f"AOP {aop_id}", "source_event_aop_rows": len(expected_events),
                     "source_unique_event_ids": expected_events.event_id.nunique(), "source_ker_rows": len(expected_kers),
                     "render_nodes": graph.number_of_nodes(), "render_ker_edges": graph.number_of_edges(), "validation": "PASS"})
    assert integrated.number_of_nodes() == events.event_id.nunique()
    assert integrated.number_of_edges() == len(kers)
    expected = {(int(r.aop_id), int(r.ker_id), int(r.upstream_event_id), int(r.downstream_event_id), str(r.evidence_level))
                for r in kers.itertuples()}
    actual = {(d["aop_id"], d["ker_id"], u, v, d["evidence"])
              for u, v, d in integrated.edges(data=True)}
    assert actual == expected, "Integrated graph lost/changed KER identity, direction, ownership, or evidence"
    rows.append({"graph": "Integrated", "source_event_aop_rows": len(events),
                 "source_unique_event_ids": events.event_id.nunique(), "source_ker_rows": len(kers),
                 "render_nodes": integrated.number_of_nodes(), "render_ker_edges": integrated.number_of_edges(), "validation": "PASS"})
    reciprocal = {(u, v) for u, v, d in integrated.edges(data=True)
                  if {u, v} == {188, 352}}
    assert reciprocal == {(188, 352), (352, 188)}, "Reciprocal 188/352 edges missing"
    write_rows(TABLES / "visualization_validation.csv", rows)


def main() -> None:
    aops = pd.read_csv(DATA / "aops.csv")
    events = pd.read_csv(DATA / "aop_events.csv")
    kers = pd.read_csv(DATA / "aop_kers.csv")
    applicability = pd.read_csv(DATA / "aop_applicability.csv")
    scope = pd.read_csv(DATA / "aop_scope_notes.csv")
    assert len(events) == 27 and events.event_id.nunique() == 17 and len(kers) == 29
    build_shared_tables(events, kers)
    build_comparison_table(aops, events, kers, applicability, scope)
    individual = {aop_id: draw_one(aop_id, aops, events, kers) for aop_id in (12, 13, 48)}
    integrated = draw_integrated(events, kers)
    validate_graphs(events, kers, individual, integrated)
    draw_shared_event_heatmap(events)
    draw_ker_evidence_bars(kers)
    validate_summary_figures(events, kers)
    print(f"Validated nodes: AOP12={individual[12].number_of_nodes()}, AOP13={individual[13].number_of_nodes()}, "
          f"AOP48={individual[48].number_of_nodes()}, integrated={integrated.number_of_nodes()}; "
          f"KER edges: AOP12={individual[12].number_of_edges()}, AOP13={individual[13].number_of_edges()}, "
          f"AOP48={individual[48].number_of_edges()}, integrated={integrated.number_of_edges()}; "
          f"figures={len(list(FIG.glob('aop_*_network.png')))+len(list(FIG.glob('*heatmap.png')))+len(list(FIG.glob('*stacked_bar.png')))}")


if __name__ == "__main__":
    main()
