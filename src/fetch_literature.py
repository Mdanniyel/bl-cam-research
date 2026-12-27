#!/usr/bin/env python3
"""Fetch verified bibliographic metadata from the arXiv Atom API.

Stores query logs, checksums, and generates literature/sources.md and
literature/references.bib without fabricating any citations.
"""

from __future__ import annotations

import hashlib
import json
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIT_DIR = ROOT / "literature"
RAW_LIT_DIR = ROOT / "literature" / "raw"

ARXIV_API = "https://export.arxiv.org/api/query"
NS = {
    "atom": "http://www.w3.org/2005/Atom",
    "arxiv": "http://arxiv.org/schemas/atom",
}

TARGET_IDS = [
    "2608.19076",  # Szewczuk et al. 2026 - Asteroseismology of BL Cam
    "1103.3070",   # Alvarez et al. 2011 - Spectroscopy of BL Cam
    "2504.14189",  # CY Aqr triple system (SX Phe comparison)
    "2509.06780",  # Complex network approach to TESS delta Sct stars
]

SEARCH_QUERIES = [
    ("bl_cam_search", 'all:"BL Cam" OR all:"BL Camelopardalis"', 10),
    ("sx_phe_tess_search", 'all:"SX Phoenicis" AND all:"TESS"', 10),
]


def fetch_url(url: str, timeout: int = 30) -> bytes:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "bl-cam-research-reproducibility/1.0 (undergraduate astronomy project)"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def clean_ws(text: str | None) -> str:
    if not text:
        return ""
    return re.sub(r"\s+", " ", text).strip()


def parse_arxiv_feed(xml_bytes: bytes) -> list[dict]:
    root = ET.fromstring(xml_bytes)
    entries = []
    for entry in root.findall("atom:entry", NS):
        raw_id = clean_ws(entry.findtext("atom:id", default="", namespaces=NS))
        arxiv_id_match = re.search(r"arxiv\.org/abs/([^\s]+)", raw_id)
        arxiv_id = arxiv_id_match.group(1) if arxiv_id_match else raw_id
        arxiv_id_base = re.sub(r"v\d+$", "", arxiv_id)

        title = clean_ws(entry.findtext("atom:title", default="", namespaces=NS))
        summary = clean_ws(entry.findtext("atom:summary", default="", namespaces=NS))
        published = clean_ws(entry.findtext("atom:published", default="", namespaces=NS))
        updated = clean_ws(entry.findtext("atom:updated", default="", namespaces=NS))
        authors = [
            clean_ws(a.findtext("atom:name", default="", namespaces=NS))
            for a in entry.findall("atom:author", NS)
        ]
        doi = clean_ws(entry.findtext("arxiv:doi", default="", namespaces=NS))
        journal_ref = clean_ws(entry.findtext("arxiv:journal_ref", default="", namespaces=NS))
        comment = clean_ws(entry.findtext("arxiv:comment", default="", namespaces=NS))
        categories = [
            c.attrib.get("term", "") for c in entry.findall("atom:category", NS)
        ]
        if not title or "Error" == title:
            continue
        entries.append(
            {
                "arxiv_id": arxiv_id_base,
                "arxiv_id_versioned": arxiv_id,
                "url": f"https://arxiv.org/abs/{arxiv_id_base}",
                "title": title,
                "authors": authors,
                "published": published,
                "updated": updated,
                "year": published[:4] if len(published) >= 4 else "",
                "doi": doi,
                "journal_ref": journal_ref,
                "comment": comment,
                "categories": categories,
                "abstract": summary,
            }
        )
    return entries


def make_bib_key(entry: dict) -> str:
    first_author = entry["authors"][0] if entry["authors"] else "unknown"
    surname = re.sub(r"[^a-zA-Z]", "", first_author.split()[-1]).lower()
    year = entry.get("year") or "nd"
    aid = re.sub(r"[^0-9]", "", entry["arxiv_id"])[-4:]
    return f"{surname}{year}_{aid}"


def bibtex_escape(s: str) -> str:
    return s.replace("&", r"\&").replace("_", r"\_").replace("%", r"\%")


def entry_to_bibtex(entry: dict, key: str) -> str:
    authors_str = " and ".join(entry["authors"])
    lines = [
        f"@article{{{key},",
        f"  author = {{{authors_str}}},",
        f"  title = {{{{{bibtex_escape(entry['title'])}}}}},",
        f"  year = {{{entry['year']}}},",
        f"  eprint = {{{entry['arxiv_id']}}},",
        f"  archivePrefix = {{arXiv}},",
    ]
    if entry.get("categories"):
        lines.append(f"  primaryClass = {{{entry['categories'][0]}}},")
    if entry.get("doi"):
        lines.append(f"  doi = {{{entry['doi']}}},")
    if entry.get("journal_ref"):
        lines.append(f"  journal = {{{bibtex_escape(entry['journal_ref'])}}},")
    else:
        lines.append(f"  journal = {{arXiv e-prints}},")
    lines.append(f"  url = {{{entry['url']}}},")
    if entry.get("comment"):
        lines.append(f"  note = {{{bibtex_escape(entry['comment'])}}}")
    lines.append("}")
    return "\n".join(lines)


def main() -> None:
    LIT_DIR.mkdir(parents=True, exist_ok=True)
    RAW_LIT_DIR.mkdir(parents=True, exist_ok=True)

    retrieved_at = datetime.now(timezone.utc).isoformat()
    query_logs = []
    all_entries: dict[str, dict] = {}

    # 1. Fetch prioritized arXiv IDs
    id_query_url = f"{ARXIV_API}?id_list={','.join(TARGET_IDS)}&max_results={len(TARGET_IDS)}"
    print(f"Fetching arXiv ID list: {id_query_url}")
    try:
        xml_bytes = fetch_url(id_query_url)
        raw_path = RAW_LIT_DIR / "arxiv_priority_ids.xml"
        raw_path.write_bytes(xml_bytes)
        parsed = parse_arxiv_feed(xml_bytes)
        for e in parsed:
            all_entries[e["arxiv_id"]] = e
        query_logs.append(
            {
                "name": "priority_ids",
                "url": id_query_url,
                "retrieved_at_utc": retrieved_at,
                "sha256": sha256_bytes(xml_bytes),
                "bytes": len(xml_bytes),
                "n_entries": len(parsed),
                "raw_file": str(raw_path.relative_to(ROOT)),
            }
        )
        print(f"  -> {len(parsed)} entries parsed")
    except Exception as exc:
        print(f"  ERROR fetching priority IDs: {exc}")
        query_logs.append(
            {
                "name": "priority_ids",
                "url": id_query_url,
                "retrieved_at_utc": retrieved_at,
                "error": str(exc),
            }
        )

    # 2. Keyword searches
    for name, q, max_res in SEARCH_QUERIES:
        time.sleep(1.5)
        params = urllib.parse.urlencode(
            {
                "search_query": q,
                "start": 0,
                "max_results": max_res,
                "sortBy": "submittedDate",
                "sortOrder": "descending",
            }
        )
        url = f"{ARXIV_API}?{params}"
        print(f"Searching arXiv ({name}): {url}")
        try:
            xml_bytes = fetch_url(url)
            raw_path = RAW_LIT_DIR / f"arxiv_{name}.xml"
            raw_path.write_bytes(xml_bytes)
            parsed = parse_arxiv_feed(xml_bytes)
            for e in parsed:
                all_entries[e["arxiv_id"]] = e
            query_logs.append(
                {
                    "name": name,
                    "query": q,
                    "url": url,
                    "retrieved_at_utc": retrieved_at,
                    "sha256": sha256_bytes(xml_bytes),
                    "bytes": len(xml_bytes),
                    "n_entries": len(parsed),
                    "raw_file": str(raw_path.relative_to(ROOT)),
                }
            )
            print(f"  -> {len(parsed)} entries parsed")
        except Exception as exc:
            print(f"  ERROR in {name}: {exc}")
            query_logs.append(
                {
                    "name": name,
                    "query": q,
                    "url": url,
                    "retrieved_at_utc": retrieved_at,
                    "error": str(exc),
                }
            )

    # Save query log JSON
    log_out = {
        "retrieved_at_utc": retrieved_at,
        "nasa_ads_note": (
            "No NASA_ADS_TOKEN configured in this environment; NASA ADS API was not queried "
            "programmatically. Bibliographic verification was performed via the public arXiv Atom API "
            "and cross-referenced web metadata."
        ),
        "queries": query_logs,
        "entries": list(all_entries.values()),
    }
    (LIT_DIR / "arxiv_query_log.json").write_text(
        json.dumps(log_out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    # Write references.bib
    sorted_entries = sorted(
        all_entries.values(),
        key=lambda e: (e["arxiv_id"] not in TARGET_IDS, e.get("published", "")),
        reverse=False,
    )
    # Keep priority IDs first
    priority = [all_entries[aid] for aid in TARGET_IDS if aid in all_entries]
    others = [e for e in sorted_entries if e["arxiv_id"] not in TARGET_IDS]
    ordered = priority + sorted(others, key=lambda e: e.get("published", ""), reverse=True)

    bib_blocks = [
        "% Verified bibliographic entries retrieved via the arXiv Atom API",
        f"% Retrieved at: {retrieved_at}",
        "% Do not add unverified entries without DOI/arXiv confirmation.",
        "",
    ]
    key_map = {}
    for entry in ordered:
        key = make_bib_key(entry)
        key_map[entry["arxiv_id"]] = key
        bib_blocks.append(entry_to_bibtex(entry, key))
        bib_blocks.append("")

    (LIT_DIR / "references.bib").write_text("\n".join(bib_blocks), encoding="utf-8")

    # Write sources.md
    md_lines = [
        "# Bibliographic Sources & Metadata Index",
        "",
        f"Retrieved via the official arXiv Atom API on `{retrieved_at}`.",
        "Full PDFs are **not** committed to respect publisher/arXiv redistribution norms; ",
        "metadata, raw Atom XML responses, SHA-256 checksums, and arXiv/DOI links are stored instead.",
        "",
        "## Priority Verified Papers",
        "",
        "| BibTeX Key | arXiv ID | Year | Authors | Title | DOI |",
        "|---|---|---|---|---|---|",
    ]
    for entry in priority:
        key = key_map[entry["arxiv_id"]]
        authors_short = ", ".join(entry["authors"][:3]) + (" et al." if len(entry["authors"]) > 3 else "")
        doi_str = entry["doi"] if entry["doi"] else f"10.48550/arXiv.{entry['arxiv_id']}"
        md_lines.append(
            f"| `{key}` | [{entry['arxiv_id']}]({entry['url']}) | {entry['year']} | {authors_short} | {entry['title']} | `{doi_str}` |"
        )

    md_lines += [
        "",
        "## Additional Verified arXiv Search Results",
        "",
        "| BibTeX Key | arXiv ID | Year | Authors | Title |",
        "|---|---|---|---|---|",
    ]
    for entry in others:
        key = key_map[entry["arxiv_id"]]
        authors_short = ", ".join(entry["authors"][:3]) + (" et al." if len(entry["authors"]) > 3 else "")
        md_lines.append(
            f"| `{key}` | [{entry['arxiv_id']}]({entry['url']}) | {entry['year']} | {authors_short} | {entry['title']} |"
        )

    md_lines += [
        "",
        "## Raw Query Logs & Checksums",
        "",
        "| Query Name | Raw File | Bytes | Entries | SHA-256 |",
        "|---|---|---:|---:|---|",
    ]
    for qlog in query_logs:
        if "error" in qlog:
            md_lines.append(f"| `{qlog['name']}` | ERROR: {qlog['error']} | - | - | - |")
        else:
            md_lines.append(
                f"| `{qlog['name']}` | `{qlog['raw_file']}` | {qlog['bytes']} | {qlog['n_entries']} | `{qlog['sha256'][:16]}...` |"
            )

    md_lines += [
        "",
        "## Licensing & Redistribution Note",
        "",
        "- Raw arXiv XML query logs contain only bibliographic metadata and abstracts.",
        "- Full-text PDFs from arXiv / A&A / RevMexAA are linked directly via their canonical URLs and DOIs.",
        "- NASA ADS API was not queried programmatically because no API token is stored in this environment.",
        "",
    ]
    (LIT_DIR / "sources.md").write_text("\n".join(md_lines), encoding="utf-8")
    print(f"Wrote {len(ordered)} verified entries to literature/references.bib and literature/sources.md")


if __name__ == "__main__":
    main()
