#!/usr/bin/env python3
"""
Self-sufficient reproducibility, concept-explorer & source-recovery CLI for the
Unified Biomedical Knowledge Graph (Biology x Machine Learning).
"""
import argparse
import concurrent.futures
import csv
import gzip
import json
import os
import re
import subprocess
import sys
import urllib.parse
from collections import defaultdict
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CATALOG_JSON = BASE_DIR / "unified_literature_catalog.json"
CATALOG_JSON_GZ = BASE_DIR / "unified_literature_catalog.json.gz"
HEADERS_WEB = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
}


def load_catalog_obj():
    if CATALOG_JSON.exists():
        with open(CATALOG_JSON, "r", encoding="utf-8") as f:
            return json.load(f)
    if CATALOG_JSON_GZ.exists():
        with gzip.open(CATALOG_JSON_GZ, "rt", encoding="utf-8") as f:
            return json.load(f)
    raise SystemExit(f"Missing catalog file: expected {CATALOG_JSON.name} or {CATALOG_JSON_GZ.name} in {BASE_DIR}")


def load_records():
    return load_catalog_obj()["records"]


def unpack_catalog():
    if not CATALOG_JSON_GZ.exists():
        raise SystemExit(f"Missing {CATALOG_JSON_GZ}")
    with gzip.open(CATALOG_JSON_GZ, "rt", encoding="utf-8") as f:
        obj = json.load(f)
    CATALOG_JSON.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Unpacked {CATALOG_JSON_GZ.name} -> {CATALOG_JSON.name} ({len(obj.get('records', [])):,} records)")


_SAFE_NAME_RE = re.compile(r'[<>:"/\\|?*\x00-\x1f]+')


def safe_name(s: str, max_len: int = 100) -> str:
    s = _SAFE_NAME_RE.sub("_", (s or "item")).strip(" .")
    return s[:max_len] or "item"


def create_folders(target_dir: Path, corpus_filter: str = "all", domain_filter: str = "", records=None):
    if records is None:
        records = load_records()
    grouped = defaultdict(list)
    for r in records:
        if corpus_filter != "all" and r["corpus"] != corpus_filter:
            continue
        if domain_filter and r["scientific_domain"] != domain_filter:
            continue
        grouped[(r["corpus"], r["topic_folder"])].append(r)

    created_dirs = 0
    for (corpus, topic), items in sorted(grouped.items()):
        tdir = target_dir / corpus / topic
        tdir.mkdir(parents=True, exist_ok=True)
        created_dirs += 1
        lines = [
            f"# {corpus} / `{topic}/` ({len(items)} items)",
            "",
            "| ID | Title | Type | Year | DOI / ID | Original Source | Open-Access PDF | Code | Dataset | Reproducibility |",
            "| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
        ]
        for r in sorted(items, key=lambda x: (x.get("cited_by_count", 0), x.get("year", "")), reverse=True):
            t = (r.get("title") or "").replace("|", "\\|")[:85]
            src = f"[source]({r['article_url']})" if r.get("article_url") else "-"
            oa = f"[OA]({r['open_access_url']})" if r.get("open_access_url") else "-"
            cl = f"[code]({r['code_links'][0]})" if r.get("code_links") else "-"
            dl = f"[data]({r['dataset_links'][0]})" if r.get("dataset_links") else (", ".join(r.get("named_datasets", [])[:2]) or "-")
            repro = (r.get("how_to_reproduce") or "").replace("|", "\\|")[:120]
            lines.append(f"| {r['id']} | {t} | `{r['item_type']}` | {r.get('year') or '-'} | `{r.get('doi_or_id') or '-'}` | {src} | {oa} | {cl} | {dl} | {repro} |")
        (tdir / "INDEX.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"Created {created_dirs} topic folders with INDEX.md manifests under {target_dir}")


def fetch_sources(target_dir: Path, corpus_filter: str = "all", domain_filter: str = "", limit: int = 0, clone_code: bool = False):
    import requests
    records = load_records()
    create_folders(target_dir, corpus_filter, domain_filter, records=records)
    selected = [
        r for r in records
        if (corpus_filter == "all" or r["corpus"] == corpus_filter)
        and (not domain_filter or r["scientific_domain"] == domain_filter)
    ]
    if limit > 0:
        selected = selected[:limit]

    paywalled = []
    downloaded = 0
    cloned = 0
    for r in selected:
        tdir = target_dir / r["corpus"] / r["topic_folder"]
        url = r.get("open_access_url") or r.get("published_journal_url") or r.get("article_url") or r.get("doi_url")
        if url and url.startswith("http"):
            ext = ".pdf" if (url.lower().endswith(".pdf") or "/pdf/" in url.lower()) else ".html"
            out_file = tdir / f"{r['id']}_{safe_name(r['title'], 70)}{ext}"
            if not out_file.exists():
                try:
                    resp = requests.get(url, headers=HEADERS_WEB, timeout=15, allow_redirects=True)
                    if resp.status_code == 200 and len(resp.content) > 200:
                        if "pdf" in (resp.headers.get("content-type") or "").lower():
                            out_file = out_file.with_suffix(".pdf")
                        out_file.write_bytes(resp.content)
                        downloaded += 1
                    elif resp.status_code in (401, 402, 403, 429):
                        paywalled.append({"id": r["id"], "title": r["title"], "url": url, "status": resp.status_code, "doi": r.get("doi_or_id", "")})
                except Exception as e:
                    paywalled.append({"id": r["id"], "title": r["title"], "url": url, "status": str(e), "doi": r.get("doi_or_id", "")})

        if clone_code and r.get("code_links"):
            for cl in r["code_links"][:1]:
                if "github.com/" in cl.lower():
                    repo_name = cl.rstrip("/").split("/")[-1]
                    clone_dst = tdir / "_code" / safe_name(repo_name, 50)
                    if not clone_dst.exists():
                        clone_dst.parent.mkdir(parents=True, exist_ok=True)
                        res = subprocess.run(["git", "clone", "--depth", "1", cl, str(clone_dst)], capture_output=True)
                        if res.returncode == 0:
                            cloned += 1

    if paywalled:
        pw_csv = target_dir / "paywalled_or_restricted_sources.csv"
        with open(pw_csv, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["id", "title", "url", "status", "doi"])
            w.writeheader()
            w.writerows(paywalled)
        print(f"Logged {len(paywalled)} paywalled/restricted items -> {pw_csv}")
    print(f"Fetch complete: downloaded={downloaded}, cloned_repos={cloned}, restricted={len(paywalled)}")


def verify_links(limit: int = 50):
    import requests
    records = load_records()
    urls = []
    for r in records:
        u = r.get("article_url") or r.get("doi_url")
        if u and u.startswith("http"):
            urls.append((r["id"], u))
    if limit > 0:
        urls = urls[:limit]

    def probe(item):
        rid, u = item
        try:
            r = requests.head(u, headers=HEADERS_WEB, allow_redirects=True, timeout=8)
            return rid, r.status_code
        except Exception as e:
            return rid, str(e)

    counts = defaultdict(int)
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        for _, st in ex.map(probe, urls):
            counts[str(st)] += 1
    print(f"Checked {len(urls)} original source URLs -> {dict(counts)}")


def rebuild_graph():
    bg = BASE_DIR / "scripts" / "build_graph.py"
    bh = BASE_DIR / "scripts" / "build_html.py"
    subprocess.run([sys.executable, str(bg)], check=True)
    subprocess.run([sys.executable, str(bh)], check=True)
    print("Rebuilt graph.json, graph.graphml, GRAPH_REPORT.md, and graph.html from unified_literature_catalog.json.")


def verify_self():
    req = [
        "unified_literature_catalog.csv",
        "graph.html",
        "graph.json",
        "graph.graphml",
        "GRAPH_REPORT.md",
        "UNIFIED_LITERATURE_SUMMARY.md",
        "IDEA_HIERARCHY.md",
        "CONCEPTS_GUIDE.md",
        "EVIDENCE_QUOTES_BY_CONCEPT.md",
        "TIMELINE_OF_DISCOVERIES.md",
        "concepts_index.json",
        "README.md",
        "vosviewer_network.json",
        "wiki/index.md",
        "wiki/idea_hierarchy.md",
        "wiki/concepts_index.md",
        "wiki/evidence_quotes.md",
        "wiki/timeline.md",
        "scripts/build_graph.py",
        "scripts/build_html.py",
        "manifests/medicine_reorganization_manifest.json",
        "manifests/variants_reorganization_manifest.json",
        "manifests/pathology_reorganization_manifest.json",
        "manifests/gwas_reorganization_manifest.json",
        "manifests/oncology_reorganization_manifest.json",
        "manifests/gd_folder_discovery_manifest.json",
    ]
    missing = [p for p in req if not (BASE_DIR / p).exists()]
    if not (CATALOG_JSON.exists() or CATALOG_JSON_GZ.exists()):
        missing.insert(0, "unified_literature_catalog.json(.gz)")
    if missing:
        raise SystemExit(f"Missing required self-contained files: {missing}")
    recs = load_records()
    cat_src = CATALOG_JSON.name if CATALOG_JSON.exists() else CATALOG_JSON_GZ.name
    print(f"Self-sufficiency check OK: {len(recs)} records bundled ({cat_src}), all {len(req) + 1} core files present in {BASE_DIR}")


def show_concept(keyword: str):
    cpath = BASE_DIR / "concepts_index.json"
    concepts = json.loads(cpath.read_text(encoding="utf-8"))["concepts"]
    q = keyword.strip().lower()
    hits = [
        c for c in concepts
        if q in c["label"].lower() or q in c["id"].lower()
        or q in (c.get("problem") or "").lower() or q in (c.get("mechanism") or "").lower()
    ]
    if not hits:
        print(f"No Base Idea or Benchmark matching '{keyword}'. Total indexed: {len(concepts)}")
        return
    for c in hits[:5]:
        print(f"\n=== {c['label']} ({c['kind']}, {c['item_count']} items) ===")
        print("Axis:", c.get("axis_label") or c.get("domain_label"), "| Wiki:", c["wiki_file"])
        if c.get("problem"):
            print("Addresses:", c["problem"])
        if c.get("mechanism"):
            print("Principle:", c["mechanism"])
        for u in c.get("upstream_ideas", [])[:4]:
            print(f"  <- [{u['verb']}] {u['label']} ({u['shared_papers']} shared, {u['cross_cites']} cites)")
        for d in c.get("downstream_ideas", [])[:4]:
            print(f"  -> [{d['verb']}] {d['label']} ({d['shared_papers']} shared, {d['cross_cites']} cites)")
        for it in c.get("top_items", [])[:6]:
            u = it.get("best_url") or it.get("doi_url") or it.get("original_source_url") or it["local_relative_path"]
            print(f"  - [{it['id']}] {it['title'][:75]} | {u}")
            if it.get("relevant_quote"):
                print(f"      Quote ({it.get('quote_source') or 'Summary'}): \"{it['relevant_quote'][:160]}\"")


def show_hierarchy():
    ana = json.loads((BASE_DIR / ".graphify_analysis.json").read_text(encoding="utf-8"))
    axes = ana.get("axes", [])
    ideas = ana.get("base_ideas", [])
    links = ana.get("idea_links", [])
    trails = ana.get("trails", [])
    if not axes or not ideas:
        print("No axes/base_ideas found in .graphify_analysis.json")
        return
    by_ax = defaultdict(list)
    for b in ideas:
        by_ax[b["axis"]].append(b)
    out_links = defaultdict(list)
    for l in links:
        out_links[l["source"]].append(l)
    lbl_by_id = {b["id"]: b["label"] for b in ideas}
    st = ana.get("stats", {})
    print(f"=== Biology x Machine Learning Blueprint (2 Pillars, {len(axes)} Stages, {len(ideas)} Concepts, {len(links)} Connections, {st.get('total_items', 0):,} Works) ===")
    for pil_key, pil_hdr in [("biology", "PILLAR I: BASICS OF BIOLOGY"), ("ml", "PILLAR II: BASICS OF MACHINE LEARNING")]:
        print(f"\n--- {pil_hdr} ---")
        for ax in axes:
            if ax.get("pillar") != pil_key:
                continue
            print(f"\n[{ax['short']}] {ax['question']} ({ax.get('item_count', 0):,} primary works)")
            for b in by_ax.get(ax["key"], []):
                print(f"  * {b['label']} ({b['total_items']} works)")
                print(f"      Addresses: {b['problem']}")
                conns = sorted(out_links[b["id"]], key=lambda x: -(x["shared_papers"] + x["cross_cites"]))
                for c in conns[:3]:
                    print(f"      -> {c['verb']} {lbl_by_id.get(c['target'], c['target'])} ({c['shared_papers']} shared / {c['cross_cites']} cites)")
    if trails:
        print("\n--- GUIDED STORIES ---")
        for tr in trails:
            print(f"  * {tr['label']}: " + " -> ".join(lbl_by_id.get(s, s) for s in tr.get("steps", [])))


def show_timeline():
    ana = json.loads((BASE_DIR / ".graphify_analysis.json").read_text(encoding="utf-8"))
    tl = ana.get("timeline") or {}
    eras = tl.get("eras") or []
    ms = tl.get("milestones") or []
    lineage = tl.get("lineage") or []
    print(f"=== Timeline of Discoveries & Inventions ({len(eras)} Eras, {len(ms)} Landmarks, {len(lineage)} Lineage Links) ===")
    ms_by_era = defaultdict(list)
    for m in ms:
        ms_by_era[int(m.get("eraIdx", 0))].append(m)
    for e in eras:
        print(f"\n[{e['label']}] {e['span']} ({e.get('recordCount', 0):,} cataloged items) — {e.get('theme', '')}")
        for m in ms_by_era.get(int(e["idx"]), []):
            pil = "BIO" if m.get("pillar") == "biology" else "ML "
            print(f"  * {m.get('year')} [{pil} · {m.get('kindTag')}] {m.get('title')} ({m.get('cites', 0)} cites)")
            if m.get("bestUrl"):
                print(f"      Source: {m['bestUrl']}")


def main():
    p = argparse.ArgumentParser(description="Reproduce all biomedical corpora, concepts, and knowledge graph.")
    p.add_argument("--create-folders", action="store_true", help="Recreate topic folders with INDEX.md source/repro manifests")
    p.add_argument("--fetch-sources", action="store_true", help="Download open-access sources (and optional git repos) into --target")
    p.add_argument("--verify-links", action="store_true", help="Re-check reachability of original source URLs")
    p.add_argument("--rebuild-graph", action="store_true", help="Rebuild graph, concepts, wiki, VOSviewer, and HTML outputs")
    p.add_argument("--unpack-catalog", action="store_true", help="Decompress unified_literature_catalog.json.gz to .json for editing")
    p.add_argument("--verify-self", action="store_true", help="Verify all self-contained files exist")
    p.add_argument("--hierarchy", action="store_true", help="Print the 5-level Hierarchy of Ideas offline")
    p.add_argument("--timeline", action="store_true", help="Print the 7-Era Timeline of Discoveries & Inventions offline")
    p.add_argument("--concept", default="", help="Follow any extracted concept keyword cleanly offline")
    p.add_argument("--target", type=Path, default=BASE_DIR / "reproduced_corpus", help="Target directory for --create-folders / --fetch-sources")
    p.add_argument("--corpus", default="all", help="Filter by corpus group name or 'all'")
    p.add_argument("--domain", default="", help="Optional scientific_domain key filter")
    p.add_argument("--limit", type=int, default=0, help="Limit items when fetching or verifying (0 = all)")
    p.add_argument("--clone-code", action="store_true", help="Also shallow-clone linked GitHub repositories")
    args = p.parse_args()

    if args.verify_self:
        verify_self()
    elif args.unpack_catalog:
        unpack_catalog()
    elif args.hierarchy:
        show_hierarchy()
    elif args.timeline:
        show_timeline()
    elif args.concept:
        show_concept(args.concept)
    elif args.create_folders:
        create_folders(args.target, args.corpus, args.domain)
    elif args.fetch_sources:
        fetch_sources(args.target, args.corpus, args.domain, args.limit, args.clone_code)
    elif args.verify_links:
        verify_links(args.limit)
    elif args.rebuild_graph:
        rebuild_graph()
    else:
        p.print_help()


if __name__ == "__main__":
    main()
