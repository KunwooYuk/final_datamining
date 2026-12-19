#!/usr/bin/env python3
"""Build concise, report-scale figures from frozen project validation tables.

All source paths are resolved from the repository root. This script reads only
existing project results; it does not query databases or perform new analyses.
Original Figure 1-4 PNG assets are never overwritten.
"""
from __future__ import annotations

import pandas as pd
import matplotlib.pyplot as plt
import csv
import hashlib
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from pathlib import Path
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parents[2]
SOURCE_FIG = ROOT / "experiment" / "figures" / "final"
FIG = ROOT / "experiment" / "figures" / "final"
TABLE = ROOT / "experiment" / "tables" / "final"
DATA = ROOT / "data" / "processed"
STEP = DATA / "step04_3"

NAVY = "#17365D"
BLUE = "#2F75B5"
TEAL = "#2A9D8F"
GOLD = "#E9A23B"
RED = "#C65353"
GREY = "#64748B"
LIGHT = "#F2F5F9"


def _rows(path: Path) -> pd.DataFrame:
    if not path.is_file():
        raise FileNotFoundError(path)
    return pd.read_csv(path, dtype=str, keep_default_na=False)


def _count(path: Path) -> int:
    return len(_rows(path))


def _crop_white_margin(path: Path) -> Image.Image:
    image = Image.open(path).convert("RGB")
    bg = Image.new("RGB", image.size, "white")
    diff = ImageChops.difference(image, bg).convert("L")
    bbox = diff.point(lambda p: 255 if p > 10 else 0).getbbox()
    if bbox:
        pad_x = max(10, int(image.width * 0.015))
        pad_y = max(10, int(image.height * 0.02))
        x0, y0, x1, y1 = bbox
        bbox = (max(0, x0-pad_x), max(0, y0-pad_y), min(image.width, x1+pad_x), min(image.height, y1+pad_y))
        image = image.crop(bbox)
    return image


def build_figure1_summary() -> Path:
    master = _rows(DATA / "chemical_master.csv")
    activity = _rows(STEP / "chembl_activities.csv")
    evidence = _rows(STEP / "evidence_table.csv")
    links = _rows(STEP / "database_linkage_edges.csv")
    nodes = _rows(DATA / "step05" / "integrated_network_nodes.csv")
    edges = _rows(DATA / "step05" / "integrated_network_edges.csv")
    target_col = "target_chembl_id"
    if target_col not in activity:
        target_col = "target_chembl_id" if target_col in activity else "target_id"
    stats = [
        ("INCB source records", len(master), "rows; not unique structures"),
        ("ChEMBL activity records", len(activity), "assay activity rows"),
        ("ChEMBL target IDs", activity[target_col].replace("", pd.NA).nunique(), "unique target identifiers"),
        ("Integrated evidence", len(evidence), "source-linked records"),
        ("Database linkages", len(links), "validated relation rows"),
        ("Integrated network", f"{len(nodes)} / {len(edges)}", "nodes / directed edges"),
    ]
    expected = [373, 4488, 254, 38863, 18543, "80 / 123"]
    observed = [x[1] for x in stats]
    if observed != expected:
        raise ValueError(f"Summary counts differ from locked validation: {observed} != {expected}")

    source = SOURCE_FIG / "figure1_database_integration.png"
    diagram = _crop_white_margin(source)
    fig = plt.figure(figsize=(12.2, 7.5), facecolor="white")
    gs = fig.add_gridspec(2, 1, height_ratios=[4.2, 2.1], hspace=0.02)
    ax = fig.add_subplot(gs[0]); ax.axis("off")
    ax.imshow(diagram, aspect="auto", extent=(0, 1, 0, 1))
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    sub = gs[1].subgridspec(2, 3, wspace=0.055, hspace=0.13)
    for i, (label, value, note) in enumerate(stats):
        a = fig.add_subplot(sub[i // 3, i % 3]); a.axis("off")
        card = FancyBboxPatch((0.015, 0.05), 0.97, 0.9,
                              boxstyle="round,pad=0.02,rounding_size=0.04",
                              facecolor=LIGHT, edgecolor="#D6DEE8", linewidth=0.8,
                              transform=a.transAxes)
        a.add_patch(card)
        a.text(0.5, 0.72, label, ha="center", va="center", color=NAVY,
               fontsize=12, weight="bold", transform=a.transAxes)
        a.text(0.5, 0.43, f"{value:,}" if isinstance(value, int) else value,
               ha="center", va="center", color=BLUE, fontsize=20, weight="bold",
               transform=a.transAxes)
        a.text(0.5, 0.16, note, ha="center", va="center", color=GREY,
               fontsize=10, transform=a.transAxes)
    out = FIG / "figure1_database_integration_summary.png"
    fig.savefig(out, dpi=300, bbox_inches="tight", facecolor="white", pad_inches=0.12)
    plt.close(fig)
    return out


def build_figure2_quality_coverage() -> Path:
    mapping = _rows(DATA / "mapping_validation.csv")
    species = pd.read_csv(TABLE / "figure2_species_data_coverage.csv")
    counts = mapping["mapping_validation_status"].value_counts().to_dict()
    left_labels = ["CID/CAS matches", "CID/InChIKey matches", "CID/CAS discrepancy", "No CID supplied"]
    keys = ["CID_and_CAS_RN_match", "CID_and_InChIKey_match", "CID_CAS_not_in_RN_xrefs", "CID_not_supplied"]
    vals = [int(counts.get(k, 0)) for k in keys]
    if vals != [304, 35, 1, 33] or len(mapping) != 373:
        raise ValueError(f"Identifier validation counts changed: {vals}; rows={len(mapping)}")
    queue = _count(DATA / "manual_review_queue.csv")
    if queue != 81:
        raise ValueError(f"Manual review queue changed: {queue}")
    expected_species = {"Human": 755, "Mouse": 229, "Rat": 2931, "Other / unknown": 573}
    observed_species = dict(zip(species["target_organism_group"], species["activity_records"].astype(int)))
    if observed_species != expected_species or int(species["activity_records"].sum()) != 4488:
        raise ValueError(f"Target-organism summary changed: {observed_species}")

    plt.rcParams.update({"font.family": "Arial", "font.size": 12})
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 6.0), gridspec_kw={"width_ratios": [1.02, 1.18]})
    fig.subplots_adjust(left=0.10, right=0.98, top=0.84, bottom=0.23, wspace=0.30)
    fig.suptitle("Data quality and biological coverage", fontsize=18, color=NAVY, weight="bold", y=0.97)
    colors = [BLUE, TEAL, RED, GOLD]
    y = list(range(len(vals)))
    ax1.barh(y, vals, color=colors, height=0.58)
    ax1.set_yticks(y, left_labels); ax1.invert_yaxis(); ax1.set_xlim(0, 373)
    ax1.set_xlabel("INCB source records (n=373)")
    ax1.set_title("A  Identifier validation", loc="left", color=NAVY, weight="bold", pad=12)
    ax1.grid(axis="x", color="#D9E0E8", linewidth=0.7); ax1.set_axisbelow(True)
    for spine in ("top", "right", "left"):
        ax1.spines[spine].set_visible(False)
    for yy, value in zip(y, vals):
        ax1.text(value + 5, yy, str(value), va="center", color=NAVY, weight="bold", fontsize=12.5)

    order = ["Human", "Mouse", "Rat", "Other / unknown"]
    sdf = species.set_index("target_organism_group").loc[order].reset_index()
    sval = sdf["activity_records"].astype(int).tolist()
    shares = sdf["share_percent"].astype(float).tolist()
    yy = list(range(len(order)))
    ax2.barh(yy, sval, color=[BLUE, TEAL, GOLD, "#94A3B8"], height=0.58)
    ax2.set_yticks(yy, order); ax2.invert_yaxis(); ax2.set_xlim(0, 3300)
    ax2.set_xlabel("ChEMBL activity records")
    ax2.set_title("B  Target-organism annotation", loc="left", color=NAVY, weight="bold", pad=12)
    ax2.grid(axis="x", color="#D9E0E8", linewidth=0.7); ax2.set_axisbelow(True)
    for spine in ("top", "right", "left"):
        ax2.spines[spine].set_visible(False)
    for yy0, value, share in zip(yy, sval, shares):
        ax2.text(value + 40, yy0, f"{value:,}  ({share:.1f}%)", va="center", color=NAVY, weight="bold", fontsize=12)
    fig.text(0.5, 0.07, f"{queue} records are flagged for review but retained among 373; target-organism labels do not confirm assay species.",
             ha="center", va="center", color=GREY, fontsize=11)
    out = FIG / "figure2_data_quality_species_coverage.png"
    fig.savefig(out, dpi=300, bbox_inches="tight", facecolor="white", pad_inches=0.14)
    plt.close(fig)
    return out


def build_figure3_identifier_mapping() -> Path:
    components = _rows(STEP / "chembl_target_components.csv")
    proteins = _rows(STEP / "uniprot_proteins.csv")
    target = components.loc[components["target_chembl_id"] == "CHEMBL218"]
    protein = proteins.loc[proteins["accession"] == "P21554"]
    if len(target) != 1 or len(protein) != 1:
        raise ValueError("Expected unique CHEMBL218 and UniProt P21554 mapping rows.")
    t, p = target.iloc[0], protein.iloc[0]
    gene_ids = {x.strip() for x in p["gene_ids"].split(";") if x.strip()}
    if t["uniprot_accession"] != "P21554" or "1268" not in gene_ids or p["gene"] != "CNR1":
        raise ValueError("Verified CHEMBL218 → P21554 → Gene 1268 route changed.")

    plt.rcParams.update({"font.family": "Arial", "font.size": 10})
    fig, ax = plt.subplots(figsize=(12.2, 4.4))
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    fig.subplots_adjust(left=0.025, right=0.975, top=0.83, bottom=0.14)
    fig.suptitle("Verified cross-database identifier mapping", fontsize=16, color=NAVY, weight="bold", y=0.96)
    boxes = [
        (0.035, "ChEMBL target", "CHEMBL218", "CNR1 cannabinoid receptor"),
        (0.365, "UniProt accession", "P21554", "CNR1_HUMAN"),
        (0.695, "NCBI Gene", "1268", "CNR1"),
    ]
    width, height, y0 = 0.27, 0.48, 0.31
    for x, label, ident, detail in boxes:
        patch = FancyBboxPatch((x, y0), width, height,
                               boxstyle="round,pad=0.016,rounding_size=0.02",
                               facecolor=LIGHT, edgecolor="#B7C6D8", linewidth=1.2,
                               transform=ax.transAxes)
        ax.add_patch(patch)
        ax.text(x+width/2, y0+0.79*height, label, ha="center", va="center", color=NAVY,
                fontsize=13, weight="bold", transform=ax.transAxes)
        ax.text(x+width/2, y0+0.49*height, ident, ha="center", va="center", color=BLUE,
                fontsize=21, weight="bold", transform=ax.transAxes)
        ax.text(x+width/2, y0+0.2*height, detail, ha="center", va="center", color=GREY,
                fontsize=11, transform=ax.transAxes)
    arrows = [
        (0.307, 0.359, "target-component\ncross-reference"),
        (0.637, 0.689, "protein-to-gene\ncross-reference"),
    ]
    for x1, x2, label in arrows:
        arrow = FancyArrowPatch((x1, 0.55), (x2, 0.55), transform=ax.transAxes,
                                arrowstyle="-|>", mutation_scale=14, color=TEAL, linewidth=1.8)
        ax.add_patch(arrow)
        ax.text((x1+x2)/2, 0.865, label, ha="center", va="bottom", color=GREY,
                fontsize=11.5, transform=ax.transAxes)
    ax.text(0.5, 0.09, "Identifier cross-references show database correspondence; they do not establish a causal pathway or mixture effect.",
            ha="center", va="center", color=GREY, fontsize=10.5, transform=ax.transAxes)
    out = FIG / "figure3_verified_identifier_mapping.png"
    fig.savefig(out, dpi=300, bbox_inches="tight", facecolor="white", pad_inches=0.13)
    plt.close(fig)
    return out


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def write_figure_manifest() -> Path:
    out1 = FIG / "figure1_database_integration_summary.png"
    out2 = FIG / "figure2_data_quality_species_coverage.png"
    out3 = FIG / "figure3_verified_identifier_mapping.png"
    aop_source = SOURCE_FIG / "figure3_aop12_biological_mechanism.png"
    aop = FIG / "figure3_aop12_biological_mechanism.png"
    aop.write_bytes(aop_source.read_bytes())
    originals = [
        ("Source-only integration diagram", SOURCE_FIG / "figure1_database_integration.png", "Original integration diagram; unchanged; included as a source panel in displayed Figure 1."),
        ("Source-only species-coverage image", SOURCE_FIG / "figure2_species_data_coverage.png", "Original species-coverage image; unchanged; displayed Figure 2 is plotted from its validated source table."),
        ("Source-only AOP 12 mechanism image", aop_source, "Original AOP 12 image; unchanged; used as displayed Figure 4."),
        ("Source-only legacy evidence-appraisal image", SOURCE_FIG / "figure4_integrated_evidence_appraisal.png", "Original evidence-appraisal image; unchanged; its evidence categories are summarized in current Table 2."),
    ]
    rows = [
        {"Displayed figure (or asset role)": "Figure 1", "Image path": out1.relative_to(ROOT).as_posix(), "SHA-256": _sha256(out1),
         "Source data path(s)": "experiment/figures/final/figure1_database_integration.png; experiment/tables/final/figure1_database_integration_nodes.csv; experiment/tables/final/figure1_database_integration_edges.csv; data/processed/chemical_master.csv; data/processed/step04_3/chembl_activities.csv; data/processed/step04_3/evidence_table.csv; data/processed/step04_3/database_linkage_edges.csv; data/processed/step05/integrated_network_nodes.csv; data/processed/step05/integrated_network_edges.csv",
         "Generation script": "experiment/scripts/build_human_centered_figures.py", "Attribution / use note": "Project-created composite from existing validated database relations and counts; original source diagram preserved unchanged. Counts are not effect sizes or risk metrics."},
        {"Displayed figure (or asset role)": "Figure 2", "Image path": out2.relative_to(ROOT).as_posix(), "SHA-256": _sha256(out2),
         "Source data path(s)": "data/processed/mapping_validation.csv; data/processed/manual_review_queue.csv; experiment/tables/final/figure2_species_data_coverage.csv",
         "Generation script": "experiment/scripts/build_human_centered_figures.py", "Attribution / use note": "Project-derived Matplotlib panels; retain upstream INCB/PubChem/ChEMBL attribution and state that 81 review records are retained, not excluded."},
        {"Displayed figure (or asset role)": "Figure 3", "Image path": out3.relative_to(ROOT).as_posix(), "SHA-256": _sha256(out3),
         "Source data path(s)": "data/processed/step04_3/chembl_target_components.csv; data/processed/step04_3/uniprot_proteins.csv",
         "Generation script": "experiment/scripts/build_human_centered_figures.py", "Attribution / use note": "Verified identifier cross-references only: CHEMBL218 → P21554 → Gene 1268; not a causal/mechanistic path."},
        {"Displayed figure (or asset role)": "Figure 4", "Image path": aop.relative_to(ROOT).as_posix(), "SHA-256": _sha256(aop),
         "Source data path(s)": "experiment/tables/final/figure3_aop12_event_nodes.csv; experiment/tables/final/figure3_aop12_ker_edges.csv",
         "Generation script": "experiment/scripts/build_step05_visual_final.py", "Attribution / use note": "Original AOP-Wiki-derived PNG, unchanged; cite AOP-Wiki and preserve BY-SA attribution and official Event/KER context."},
    ]
    for role, path, note in originals:
        rows.append({"Displayed figure (or asset role)": role, "Image path": path.relative_to(ROOT).as_posix(), "SHA-256": _sha256(path),
                     "Source data path(s)": "See original figure manifest record in project history and source tables retained in experiment/tables/final/.",
                     "Generation script": "Original asset preserved unchanged", "Attribution / use note": note})
    manifest = ROOT / "experiment" / "tables" / "final_figure_manifest.csv"
    columns = ["Displayed figure (or asset role)", "Image path", "SHA-256", "Source data path(s)", "Generation script", "Attribution / use note"]
    with manifest.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader(); writer.writerows(rows)
    return manifest


def main() -> None:
    FIG.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"savefig.dpi": 300, "figure.facecolor": "white", "axes.facecolor": "white"})
    outputs = [build_figure1_summary(), build_figure2_quality_coverage(), build_figure3_identifier_mapping()]
    manifest = write_figure_manifest()
    for path in outputs:
        with Image.open(path) as image:
            image.verify()
        print(f"{path.relative_to(ROOT).as_posix()}\t{path.stat().st_size}")
    print(f"{manifest.relative_to(ROOT).as_posix()}\t{manifest.stat().st_size}")


if __name__ == "__main__":
    main()
