"""Fetch official AOP-Wiki records for AOPs 12, 13, and 48 and normalize tables.

The script stores the AOP-specific JSON, XML, HTML pages and each referenced
KER JSON under data/raw/aopwiki/. It then writes normalized CSV files under
data/processed/. No fuzzy/name-based links are created.
Run: python experiment/scripts/collect_aopwiki.py
"""
from __future__ import annotations

import csv
import datetime as dt
import json
import re
import time
from pathlib import Path
from typing import Any
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw" / "aopwiki"
PROCESSED = ROOT / "data" / "processed"
BASE = "https://aopwiki.org"
AOP_IDS = [12, 13, 48]
TODAY = dt.datetime.now(dt.timezone.utc).date().isoformat()
HEADERS = {"User-Agent": "Duksung Data Mining course project (AOP-Wiki public data)"}


def request_bytes(url: str) -> tuple[bytes, int, str]:
    response = requests.get(url, headers=HEADERS, timeout=45)
    response.raise_for_status()
    return response.content, response.status_code, response.headers.get("Content-Type", "")


def save_response(url: str, path: Path, manifest: list[dict[str, str]]) -> bytes:
    body, status, content_type = request_bytes(url)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(body)
    manifest.append({
        "url": url, "local_path": path.relative_to(ROOT).as_posix(),
        "retrieved_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "http_status": str(status), "content_type": content_type,
        "bytes": str(len(body)),
    })
    return body


def cells(row) -> list[str]:
    return [c.get_text(" ", strip=True) for c in row.find_all(["td", "th"], recursive=False)]


def structured_table(soup: BeautifulSoup, tbody_id: str) -> list[list[str]]:
    body = soup.find("tbody", id=tbody_id)
    if body is None:
        return []
    return [cells(row) for row in body.find_all("tr", recursive=False)]


def parse_metadata(soup: BeautifulSoup) -> tuple[str, str]:
    title_node = soup.find("h1")
    title = title_node.get_text(" ", strip=True) if title_node else ""
    oecd_status = ""
    oecd_project = ""
    for table in soup.find_all("table"):
        headers = [x.get_text(" ", strip=True) for x in table.find_all("th")]
        if "OECD Project #" in headers and "OECD Status" in headers:
            row = table.find("tbody")
            if row and row.find("tr"):
                vals = cells(row.find("tr"))
                if len(vals) >= 2:
                    oecd_project, oecd_status = vals[0], vals[1]
            break
    return title, json.dumps({"oecd_project": oecd_project, "oecd_status": oecd_status}, ensure_ascii=False)


def parse_relationship_rows(soup: BeautifulSoup) -> list[dict[str, Any]]:
    result = []
    for table in soup.find_all("table"):
        body = table.find("tbody")
        if body is None:
            continue
        item_rows = body.find_all("tr", class_="item", recursive=False)
        if not item_rows:
            continue
        for row in item_rows:
            vals = cells(row)
            link = row.find("a", href=re.compile(r"/relationships/\d+"))
            if not link or len(vals) < 4:
                continue
            rid = int(re.search(r"/relationships/(\d+)", link["href"]).group(1))
            result.append({
                "ker_id": rid,
                "title": vals[0],
                "adjacency": vals[1],
                "evidence_level": vals[2],
                "quantitative_understanding": vals[3],
            })
    return result


def main() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    PROCESSED.mkdir(parents=True, exist_ok=True)
    manifest: list[dict[str, str]] = []
    aop_rows: list[dict[str, Any]] = []
    event_rows: list[dict[str, Any]] = []
    ker_rows: list[dict[str, Any]] = []
    applicability_rows: list[dict[str, Any]] = []
    scope_rows: list[dict[str, Any]] = []

    for aop_id in AOP_IDS:
        stem = f"aop_{aop_id}"
        json_url = f"{BASE}/aops/{aop_id}.json"
        xml_url = f"{BASE}/aops/{aop_id}.xml"
        html_url = f"{BASE}/aops/{aop_id}"
        source = json.loads(save_response(json_url, RAW / f"{stem}.json", manifest).decode("utf-8"))
        save_response(xml_url, RAW / f"{stem}.xml", manifest)
        html = save_response(html_url, RAW / f"{stem}.html", manifest)
        soup = BeautifulSoup(html, "html.parser")
        title, status_json = parse_metadata(soup)
        status = json.loads(status_json)
        aop_rows.append({
            "aop_id": aop_id, "title": source.get("title", title),
            "short_name": source.get("short_name", ""),
            "created_at": source.get("created_at", ""),
            "updated_at": source.get("updated_at", ""),
            "oecd_project": status["oecd_project"], "oecd_status": status["oecd_status"],
            "source_json": json_url, "source_xml": xml_url, "source_html": html_url,
            "retrieved_date": TODAY,
        })

        source_events = []
        for group_name in ("aop_mies", "aop_kes", "aop_aos"):
            source_events.extend(source.get(group_name, []))
        for ev in source_events:
            event_rows.append({
                "aop_id": aop_id,
                "event_id": ev.get("event_id"),
                "event_type": ev.get("event_type", ""),
                "event_name": ev.get("event", ""),
                "source_url": f"{BASE}/events/{ev.get('event_id')}",
            })

        for stressor in source.get("aop_stressors", []):
            applicability_rows.append({
                "aop_id": aop_id, "record_type": "prototypical_stressor",
                "term": stressor.get("stressor_name", ""), "evidence": "",
                "scientific_term": "", "source_url": html_url,
            })
        for record_type, tbody_id in (("life_stage", "aop-life-stage"), ("taxon", "aop-taxon"), ("sex", "aop-sex")):
            for vals in structured_table(soup, tbody_id):
                if record_type == "taxon":
                    term = vals[0] if vals else ""
                    scientific = vals[1] if len(vals) > 1 else ""
                    evidence = vals[2] if len(vals) > 2 else ""
                else:
                    term = vals[0] if vals else ""
                    scientific = ""
                    evidence = vals[1] if len(vals) > 1 else ""
                applicability_rows.append({
                    "aop_id": aop_id, "record_type": record_type,
                    "term": term, "evidence": evidence,
                    "scientific_term": scientific, "source_url": html_url,
                })

        ker_meta = parse_relationship_rows(soup)
        api_relations = source.get("relationships", [])
        # Link rows identify global KER IDs; AOP JSON provides the source-specific
        # directed pair. Match by exact event IDs, never by event-name similarity.
        for rel in api_relations:
            pair = (rel.get("upstream_event_id"), rel.get("downstream_event_id"))
            matches = []
            for meta in ker_meta:
                match = re.match(r"^(.*?) leads to (.*)$", meta["title"])
                if not match:
                    continue
                # The ID pair is read from the referenced relationship JSON below.
                matches.append(meta)
            ker_id = None
            ker_detail = None
            for meta in matches:
                if meta.get("_checked"):
                    continue
                kjson_url = f"{BASE}/relationships/{meta['ker_id']}.json"
                kpath = RAW / f"relationship_{meta['ker_id']}.json"
                detail = json.loads(save_response(kjson_url, kpath, manifest).decode("utf-8"))
                events = detail.get("events", {})
                up_id = events.get("upstream_event", {}).get("id")
                down_id = events.get("downstream_event", {}).get("id")
                meta["_checked"] = True
                if (up_id, down_id) == pair:
                    ker_id, ker_detail = meta["ker_id"], detail
                    break
                # Already downloaded and checked; cache to avoid repeated requests.
                meta["_detail"] = detail
            if ker_id is None:
                for meta in ker_meta:
                    detail = meta.get("_detail")
                    if detail:
                        events = detail.get("events", {})
                        pair2 = (events.get("upstream_event", {}).get("id"), events.get("downstream_event", {}).get("id"))
                        if pair2 == pair:
                            ker_id, ker_detail = meta["ker_id"], detail
                            break
            if ker_id is None or ker_detail is None:
                raise RuntimeError(f"Could not map AOP {aop_id} KER source row to exact event IDs: {pair}")
            meta = next(m for m in ker_meta if m["ker_id"] == ker_id)
            ker_rows.append({
                "aop_id": aop_id, "ker_id": ker_id,
                "upstream_event_id": pair[0], "upstream_event": rel.get("upstream_event", ""),
                "downstream_event_id": pair[1], "downstream_event": rel.get("downstream_event", ""),
                "adjacency": meta["adjacency"], "evidence_level": meta["evidence_level"],
                "quantitative_understanding": meta["quantitative_understanding"],
                "source_url": f"{BASE}/relationships/{ker_id}",
            })
        scope_rows.append({
            "aop_id": aop_id,
            "exposure_and_stage_note": {
                12: "Official title/assessment: chronic NMDAR antagonist binding during brain development; AOP-Wiki links it to neurodegeneration and learning/memory impairment in aging. Prototypical stressor listed: Lead.",
                13: "Official title/domain: chronic NMDAR antagonist binding during brain development; applies to the synaptogenesis window, which differs by species and brain region. Its AO is learning/memory impairment, without the AOP 12 aging neurodegeneration extension.",
                48: "Official abstract/domain: sustained agonist-driven ionotropic glutamate receptor/NMDAR overactivation in adults; examples include domoic acid and glufosinate. The AOP notes relevance to acute brain injury and chronic neurodegenerative disease; it does not define one universal exposure duration.",
            }[aop_id],
            "interpretation_limit": "Duration and life stage are source-context qualifiers; do not equate AOP membership or shared KE IDs with identical exposure or mechanism.",
            "source_url": html_url,
        })
        time.sleep(0.15)

    write_csv(PROCESSED / "aops.csv", aop_rows)
    write_csv(PROCESSED / "aop_events.csv", event_rows)
    write_csv(PROCESSED / "aop_kers.csv", ker_rows)
    write_csv(PROCESSED / "aop_applicability.csv", applicability_rows)
    write_csv(PROCESSED / "aop_scope_notes.csv", scope_rows)
    write_csv(RAW / "source_manifest.csv", manifest)
    print(f"AOPs={len(aop_rows)} events={len(event_rows)} KER rows={len(ker_rows)} applicability rows={len(applicability_rows)}")


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    if not rows:
        path.write_text("", encoding="utf-8")
        return
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()

