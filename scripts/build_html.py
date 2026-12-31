import gzip
import json
import math
import os
import shutil
from collections import Counter, defaultdict

import networkx as nx
import numpy as np

OUT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATALOG_JSON = os.path.join(OUT_ROOT, "unified_literature_catalog.json")
CATALOG_JSON_GZ = os.path.join(OUT_ROOT, "unified_literature_catalog.json.gz")
EXTRACT_JSON = os.path.join(OUT_ROOT, ".graphify_extract.json")
ANALYSIS_JSON = os.path.join(OUT_ROOT, ".graphify_analysis.json")
OUT_HTML = os.path.join(OUT_ROOT, "graph.html")
MED_HTML_SYNC = r"C:\Users\animeshs\GD\Medicine\graphify-out\graph.html"


def pack_circles(centers: dict, radii: dict, pad: float = 160.0, steps: int = 240):
    cids = list(centers.keys())
    pos = np.array([centers[c] for c in cids], dtype=float)
    rads = np.array([radii[c] for c in cids], dtype=float)
    n = len(cids)
    for _ in range(steps):
        moved = False
        pos *= 0.992
        for i in range(n):
            diff = pos[i] - pos
            dist = np.linalg.norm(diff, axis=1)
            min_d = rads[i] + rads + pad
            mask = (dist < min_d) & (np.arange(n) != i)
            if np.any(mask):
                moved = True
                for j in np.where(mask)[0]:
                    d = dist[j]
                    if d < 1e-3:
                        ang = (i * 2.39996 + j) % (2 * math.pi)
                        vec = np.array([math.cos(ang), math.sin(ang)])
                        overlap = min_d[j]
                    else:
                        vec = diff[j] / d
                        overlap = min_d[j] - d
                    shift = vec * (overlap * 0.52)
                    pos[i] += shift
                    pos[j] -= shift
        if not moved:
            break
    return {cids[i]: (float(pos[i, 0]), float(pos[i, 1])) for i in range(n)}


def trim_authors(s: str) -> str:
    if not s:
        return ""
    parts = [p.strip() for p in s.split(";") if p.strip()]
    return "; ".join(parts) if len(parts) <= 3 else "; ".join(parts[:3]) + f" et al. ({len(parts)})"


def clip(s: str, max_len: int) -> str:
    s = " ".join((s or "").split())
    return s if len(s) <= max_len else s[: max_len - 1].rstrip() + "…"


def compute_cluster_layout(G, node_meta, raw_nodes, clusters_info, group_of_node, landmark_ids, scale=2750.0, pad=205.0):
    cluster_members = defaultdict(list)
    for n in raw_nodes:
        cluster_members[group_of_node[n["id"]]].append(n["id"])

    M = nx.Graph()
    for c in clusters_info:
        M.add_node(c["idx"])
    cross_w = Counter()
    for u, v in G.edges():
        gu, gv = group_of_node[u], group_of_node[v]
        if gu != gv:
            cross_w[(min(gu, gv), max(gu, gv))] += 1
    for (gu, gv), w in cross_w.items():
        M.add_edge(gu, gv, weight=math.log1p(w))

    meta_pos = nx.spring_layout(M, seed=7, k=2.1, iterations=150, scale=scale)
    radii = {
        c["idx"]: max(260.0, 26.0 * math.sqrt(max(len(cluster_members[c["idx"]]), 1)) + 95.0)
        for c in clusters_info
    }
    packed_centers = pack_circles(meta_pos, radii, pad=pad, steps=260)

    xy = {}
    for c in clusters_info:
        cidx = c["idx"]
        cx, cy = packed_centers[cidx]
        r_c = radii[cidx]
        members = cluster_members[cidx]

        anchors = [nid for nid in members if node_meta[nid].get("kind") in ("idea", "dataset", "shared_code", "author")]
        anchors_set = set(anchors)
        landmarks = [nid for nid in members if nid in landmark_ids]
        landmarks_set = set(landmarks)
        others = [nid for nid in members if nid not in anchors_set and nid not in landmarks_set]

        for i, nid in enumerate(anchors):
            ang = (2 * math.pi * i) / max(len(anchors), 1) + cidx * 0.4
            rr = r_c * (0.24 if len(anchors) <= 7 else (0.20 + 0.14 * (i % 2)))
            xy[nid] = (int(round(cx + rr * math.cos(ang))), int(round(cy + rr * math.sin(ang))))
        for i, nid in enumerate(landmarks):
            nbr_angles = [
                math.atan2(xy[nb][1] - cy, xy[nb][0] - cx)
                for nb in G.neighbors(nid) if nb in xy
            ]
            ang = (sum(nbr_angles) / len(nbr_angles) + ((i % 5) - 2) * 0.12) if nbr_angles else ((2 * math.pi * i) / max(len(landmarks), 1))
            rr = r_c * (0.48 + 0.10 * (i % 2))
            xy[nid] = (int(round(cx + rr * math.cos(ang))), int(round(cy + rr * math.sin(ang))))
        for i, nid in enumerate(others):
            ang = i * 2.3999632 + cidx * 0.7
            frac = (i + 0.5) / max(len(others), 1)
            rr = r_c * (0.64 + 0.28 * math.sqrt(frac))
            xy[nid] = (int(round(cx + rr * math.cos(ang))), int(round(cy + rr * math.sin(ang))))

    return packed_centers, radii, xy


def compute_flow_and_web_layouts(raw_nodes, node_meta, axes_info, base_ideas_info, landmark_ids):
    """Compute crisp Two-Track First-Principles Blueprint (default) + 2-Pillar Web coordinates."""
    # 1. Default Two-Track Layout (Basics of Biology on top, Bridge Corridor in middle, Basics of ML on bottom)
    # Card size = 228x82; 5 Stage Columns spaced at 320px -> 92px clear horizontal gutter
    col_x = [-640, -320, 0, 320, 640]
    by_pillar_col = defaultdict(list)
    for b in base_ideas_info:
        by_pillar_col[(b["pillar"], int(b["stage_col"]))].append(b)

    flow_xy = {}
    for (pillar, sc), grp in by_pillar_col.items():
        grp.sort(key=lambda x: int(x["row"]))
        cx = col_x[sc]
        n_g = len(grp)
        if pillar == "biology":
            ys = [-195, -75] if n_g == 2 else ([-245, -135, -25] if n_g == 3 else [-135])
        else:
            ys = [302] if n_g == 1 else ([245, 360] if n_g == 2 else [235, 330, 425])
        for b, py in zip(grp, ys):
            flow_xy[b["id"]] = (int(cx), int(py))

    # 2. Alternate Clean 2-Pillar Stage Web Layout (Top wide arc for Biology, Bottom wide arc for ML)
    web_xy = {}
    bio_list = [b for b in base_ideas_info if b["pillar"] == "biology"]
    ml_list = [b for b in base_ideas_info if b["pillar"] == "ml"]
    for i, b in enumerate(bio_list):
        ang = math.pi + (math.pi * (i + 0.5)) / max(len(bio_list), 1)
        # Wide flattened oval top arch + subtle radial stagger to prevent overlap
        rx = 920.0 + 180.0 * (i % 2)
        ry = 480.0 + 120.0 * ((i + 1) % 2)
        web_xy[b["id"]] = (int(round(rx * math.cos(ang))), int(round(-160.0 + ry * math.sin(ang))))
    for i, b in enumerate(ml_list):
        ang = (math.pi * (i + 0.5)) / max(len(ml_list), 1)
        rx = 820.0 + 170.0 * (i % 2)
        ry = 390.0 + 110.0 * ((i + 1) % 2)
        web_xy[b["id"]] = (int(round(rx * math.cos(ang))), int(round(190.0 + ry * math.sin(ang))))

    # Stage zone rects for Web backdrop labels
    ax_zones = [
        {"key": "bio", "short": "BASICS OF BIOLOGY (DNA → CELL → DISEASE)", "color": "#10B981", "x0": -1180, "x1": 1180, "y0": -790, "y1": -50, "cx": 0, "cy": -420},
        {"key": "ml", "short": "BASICS OF MACHINE LEARNING (DATA → CAUSAL → CLINICAL AI)", "color": "#8B5CF6", "x0": -1060, "x1": 1060, "y0": 80, "y1": 740, "cx": 0, "cy": 410},
    ]

    # Anchor Datasets + Items + Shared Code + Authors neatly around their primary concept
    attach_by_idea = defaultdict(list)
    for n in raw_nodes:
        if n.get("kind") != "idea":
            pid = n.get("primary_idea") or base_ideas_info[0]["id"]
            if pid not in flow_xy:
                pid = base_ideas_info[0]["id"]
            attach_by_idea[pid].append(n["id"])

    for pid, mems in attach_by_idea.items():
        mems.sort(key=lambda nid: (
            0 if node_meta[nid].get("kind") == "dataset" else (1 if nid in landmark_ids else 2),
            -int(node_meta[nid].get("citations") or 0),
            nid,
        ))
        bx_f, by_f = flow_xy[pid]
        bx_w, by_w = web_xy[pid]
        ds_mems = [nid for nid in mems if node_meta[nid].get("kind") == "dataset"]
        other_mems = [nid for nid in mems if node_meta[nid].get("kind") != "dataset"]

        for i, nid in enumerate(ds_mems):
            ang = (2 * math.pi * i) / max(len(ds_mems), 1) - math.pi * 0.35
            rr = 54.0 + 12.0 * (i % 2)
            flow_xy[nid] = (int(round(bx_f + rr * math.cos(ang))), int(round(by_f + rr * math.sin(ang))))
            web_xy[nid] = (int(round(bx_w + (rr + 12) * math.cos(ang))), int(round(by_w + (rr + 12) * math.sin(ang))))

        for i, nid in enumerate(other_mems):
            ang = i * 2.3999632
            rr_f = min(68.0 + 5.2 * math.sqrt(i + 1), 135.0)
            flow_xy[nid] = (int(round(bx_f + rr_f * math.cos(ang))), int(round(by_f + rr_f * math.sin(ang))))
            rr_w = min(88.0 + 8.5 * math.sqrt(i + 1), 210.0)
            web_xy[nid] = (int(round(bx_w + rr_w * math.cos(ang))), int(round(by_w + rr_w * math.sin(ang))))

    return flow_xy, web_xy, ax_zones


def main():
    ext = json.load(open(EXTRACT_JSON, "r", encoding="utf-8"))
    ana = json.load(open(ANALYSIS_JSON, "r", encoding="utf-8"))
    if os.path.exists(CATALOG_JSON):
        records = json.load(open(CATALOG_JSON, "r", encoding="utf-8"))["records"]
    elif os.path.exists(CATALOG_JSON_GZ):
        with gzip.open(CATALOG_JSON_GZ, "rt", encoding="utf-8") as f:
            records = json.load(f)["records"]
    else:
        raise FileNotFoundError(f"Neither {CATALOG_JSON} nor {CATALOG_JSON_GZ} found.")
    cindex_path = os.path.join(OUT_ROOT, "concepts_index.json")
    cindex_list = json.load(open(cindex_path, "r", encoding="utf-8"))["concepts"] if os.path.exists(cindex_path) else []

    rec_by_gnid = {r["id"].lower().replace("-", "_"): r for r in records}
    raw_nodes = ext["nodes"]
    raw_edges = ext["edges"]
    axes_info = ana.get("axes", ana.get("domains", []))
    axis_idx_by_key = {a["key"]: a["idx"] for a in axes_info}
    base_ideas_info = ana.get("base_ideas", [])
    idea_links_raw = ana.get("idea_links", [])
    trails_raw = ana.get("trails", [])
    leiden_info = ana.get("leiden_clusters", [])
    node_metrics = ana.get("node_metrics", {})

    G = nx.Graph()
    node_meta = {n["id"]: n for n in raw_nodes}
    for nid in node_meta:
        G.add_node(nid)
    for e in raw_edges:
        s, t = e["source"], e["target"]
        if s in node_meta and t in node_meta and s != t:
            G.add_edge(s, t, relation=e["relation"])

    degrees = dict(G.degree())
    node_to_axis_idx = {
        n["id"]: axis_idx_by_key.get(n.get("axis", "ml_s5_clinical"), max(0, len(axes_info) - 1))
        for n in raw_nodes
    }

    items_by_idea = defaultdict(list)
    for n in raw_nodes:
        if n.get("kind") == "item":
            items_by_idea[n.get("primary_idea", "")].append(n["id"])
    landmark_ids = set()
    for b in base_ideas_info:
        scored = []
        for nid in items_by_idea[b["id"]]:
            m = node_meta[nid]
            r = rec_by_gnid.get(nid, {})
            sc = int(m.get("citations") or 0) + degrees.get(nid, 0) * 12 + (20 if r.get("code_links") else 0)
            scored.append((sc, nid))
        scored.sort(reverse=True)
        for _, nid in scored[:12]:
            landmark_ids.add(nid)

    if leiden_info:
        node_to_leiden = {n["id"]: int((node_metrics.get(n["id"]) or {}).get("leiden", 0)) for n in raw_nodes}
        l_centers, l_radii, node_lxy = compute_cluster_layout(
            G, node_meta, raw_nodes, leiden_info, node_to_leiden, landmark_ids, scale=2750.0, pad=205.0
        )
    else:
        node_to_leiden = {n["id"]: 0 for n in raw_nodes}
        l_centers, l_radii, node_lxy = {0: (0.0, 0.0)}, {0: 400.0}, {}

    flow_xy, web_xy, ax_zones = compute_flow_and_web_layouts(
        raw_nodes, node_meta, axes_info, base_ideas_info, landmark_ids
    )

    kinds_list = ["idea", "dataset", "shared_code", "author", "paper", "code", "document", "image"]
    kind_map = {k: i for i, k in enumerate(kinds_list)}
    rels_list = sorted({e.get("relation", "related") for e in raw_edges})
    repro_list = ["high_code_and_data", "medium_code_only", "medium_data_only", "low_methods_only", "not_applicable", ""]
    repro_map = {r: i for i, r in enumerate(repro_list)}

    corpus_defs = [
        ("Medicine", "Med", "#38bdf8"),
        ("variants", "Var", "#a78bfa"),
        ("Pathology", "Path", "#fb7185"),
        ("GWAS", "GWAS", "#fbbf24"),
        ("Oncology", "Onc", "#fb923c"),
        ("Proteomics & MS", "Prot/MS", "#14b8a6"),
        ("Single-Cell & Omics", "scOmics", "#10b981"),
        ("Neuro, Immuno & Bio", "Bio/Neuro", "#60a5fa"),
        ("ML, DL & Foundation AI", "ML/AI", "#a855f7"),
        ("Biostats, Causal & BioAI", "BioStats/AI", "#e879f9"),
    ]
    seen_cnames = {c[0] for c in corpus_defs}
    for r in records:
        if r["corpus"] not in seen_cnames:
            corpus_defs.append((r["corpus"], r["corpus"][:10], "#94a3b8"))
            seen_cnames.add(r["corpus"])
    corpus_idx_by_name = {c[0]: i for i, c in enumerate(corpus_defs)}
    theme_corpus_idx = len(corpus_defs)

    nid_to_idx = {n["id"]: idx for idx, n in enumerate(raw_nodes)}
    max_pr = max((float(v.get("pr", 0.0)) for v in node_metrics.values()), default=1e-6) or 1e-6
    max_btw = max((float(v.get("btw", 0.0)) for v in node_metrics.values()), default=1e-6) or 1e-6

    nodes_out = []
    web_xy_flat = []
    corpus_node_cnt = Counter()
    vstatus_list = [""]
    vstatus_map = {"": 0}
    qsrc_list = [""]
    qsrc_map = {"": 0}
    for idx, n in enumerate(raw_nodes):
        nid = n["id"]
        fx, fy = flow_xy.get(nid, (0, 0))
        wx, wy = web_xy.get(nid, (fx, fy))
        web_xy_flat.extend((int(wx), int(wy)))
        lx, ly = node_lxy.get(nid, (fx, fy))
        nm = node_metrics.get(nid, {})
        pr_s = round((float(nm.get("pr", 0.0)) / max_pr) * 100, 1)
        btw_s = round((float(nm.get("btw", 0.0)) / max_btw) * 100, 1)
        kc = int(nm.get("kcore", 0))
        lidx = int(node_to_leiden.get(nid, 0))
        deg = degrees.get(nid, 0)
        nkind = n.get("kind", "item")
        eff_kind = n.get("file_type", "document") if nkind == "item" else nkind
        if eff_kind not in kind_map:
            eff_kind = "document"

        p_idea_id = nid if nkind == "idea" else n.get("primary_idea", "")
        p_idea_nidx = nid_to_idx.get(p_idea_id, -1)

        if nkind == "idea":
            sz = round(min(20.0, 13.5 + 0.22 * math.sqrt(max(deg, 1))), 1)
        elif nkind == "dataset":
            sz = round(min(12.5, 7.0 + 0.50 * math.sqrt(max(deg, 1))), 1)
        elif nkind in ("shared_code", "author"):
            sz = 7.0
        elif nid in landmark_ids:
            sz = round(min(10.0, 4.8 + 0.30 * math.sqrt(max(int(n.get("citations") or 0), deg))), 1)
        else:
            sz = round(min(6.8, 3.0 + 0.65 * math.sqrt(max(deg, 1))), 1)

        r = rec_by_gnid.get(nid, {})
        sf = n.get("source_file", "")
        if nkind != "item":
            corpus_idx = theme_corpus_idx
            yr = ""
            cites = 0
            venue = ""
            authors = ""
            doi = ""
            orig_url = ""
            oa_url = ""
            pub_url = ""
            vstatus = ""
            summ = clip(n.get("summary", ""), 260)
            repro_steps = ""
            repro_idx = repro_map[""]
            clinks = ["https://" + n["label"]] if (nkind == "shared_code" and "." in n["label"]) else []
            dlinks = []
            k_ideas = ""
            q_txt = clip(n.get("summary", ""), 220)
            q_src = "Concept Summary" if nkind == "idea" else "Benchmark"
            b_url = ""
        else:
            cname = r.get("corpus") or n.get("corpus") or "Medicine"
            corpus_idx = corpus_idx_by_name.get(cname, 0)
            yr = str(r.get("year") or "")
            cites = int(r.get("cited_by_count") or 0)
            venue = clip(r.get("venue_or_source", ""), 42)
            authors = trim_authors(r.get("authors", ""))
            doi = r.get("doi_or_id", "")
            orig_url = r.get("article_url", "")
            oa_url = r.get("open_access_url", "")
            pub_url = r.get("published_journal_url", "")
            vstatus = r.get("article_verification_status", "")
            summ = clip(r.get("full_summary") or r.get("summary", ""), 240)
            repro_steps = clip(r.get("how_to_reproduce", ""), 180)
            repro_idx = repro_map.get(r.get("reproducibility_tier", ""), repro_map[""])
            clinks = (r.get("code_links") or [])[:3]
            dlinks = (r.get("dataset_links") or [])[:3]
            k_ideas = clip(" | ".join(r.get("key_ideas") or []), 220)
            q_txt = clip(r.get("relevant_quote") or summ or n.get("label", nid), 220)
            q_src = r.get("quote_source") or "Summary"
            b_url = r.get("best_url") or orig_url or oa_url or pub_url or ""

        corpus_node_cnt[corpus_idx] += 1
        is_map = 1 if (nkind in ("idea", "dataset", "shared_code") or nid in landmark_ids) else 0
        vs_idx = vstatus_map.get(vstatus)
        if vs_idx is None:
            vs_idx = len(vstatus_list)
            vstatus_map[vstatus] = vs_idx
            vstatus_list.append(vstatus)
        qs_idx = qsrc_map.get(q_src)
        if qs_idx is None:
            qs_idx = len(qsrc_list)
            qsrc_map[q_src] = qs_idx
            qsrc_list.append(q_src)
        n_label = n.get("label", nid)
        short_lbl = n.get("short_label", n_label)
        short_enc = "" if short_lbl == n_label else short_lbl
        if q_txt and q_txt == summ:
            q_enc = 0
        elif q_txt and summ and summ.startswith(q_txt):
            q_enc = len(q_txt.encode("utf-16-le")) // 2
        else:
            q_enc = q_txt
        if doi.startswith("10."):
            doi_u = "https://doi.org/" + doi
        elif doi.lower().startswith("arxiv:"):
            doi_u = "https://arxiv.org/abs/" + doi.split(":", 1)[1]
        else:
            doi_u = ""
        if not b_url:
            b_enc = ""
        elif b_url == orig_url:
            b_enc = 0
        elif doi_u and b_url == doi_u:
            b_enc = 1
        elif b_url == oa_url:
            b_enc = 2
        elif b_url == pub_url:
            b_enc = 3
        else:
            b_enc = b_url
        nodes_out.append([
            nid, n_label, fx, fy, sz, node_to_axis_idx[nid], kind_map[eff_kind], corpus_idx, deg,
            is_map, yr, cites, venue, authors, doi, orig_url, "", oa_url, pub_url, sf,
            repro_idx, vs_idx, summ, repro_steps, clinks, dlinks,
            lx, ly, lidx, pr_s, btw_s, kc, k_ideas, p_idea_nidx, short_enc,
            q_enc, qs_idx, b_enc,
        ])

    corpora_out = [
        {"idx": i, "name": cname, "short": cshort, "color": ccol, "cnt": corpus_node_cnt[i]}
        for i, (cname, cshort, ccol) in enumerate(corpus_defs)
    ] + [{"idx": theme_corpus_idx, "name": "Concept / Benchmark", "short": "concept", "color": "#34d399", "cnt": corpus_node_cnt[theme_corpus_idx]}]

    base_ideas_out = []
    for b in base_ideas_info:
        b_nidx = nid_to_idx.get(b["id"], -1)
        base_ideas_out.append({
            "idx": b["idx"],
            "id": b["id"],
            "nidx": b_nidx,
            "pillar": b["pillar"],
            "stageCol": int(b["stage_col"]),
            "row": int(b["row"]),
            "label": b["label"],
            "short": b["short"],
            "axisIdx": b["axis_idx"],
            "axis": b["axis"],
            "color": b["color"],
            "problem": b["problem"],
            "mechanism": b["mechanism"],
            "cnt": b["total_items"],
            "prim": b["primary_items"],
        })

    idea_links_out = []
    for il in idea_links_raw:
        si = nid_to_idx.get(il["source"], -1)
        ti = nid_to_idx.get(il["target"], -1)
        if si >= 0 and ti >= 0 and si != ti:
            idea_links_out.append({
                "s": si,
                "t": ti,
                "sid": il["source"],
                "tid": il["target"],
                "verb": il["verb"],
                "rat": il["rationale"],
                "sh": il["shared_papers"],
                "ci": il["cross_cites"],
                "br": [nid_to_idx[x] for x in il.get("bridge_ids", []) if x in nid_to_idx],
                "k": il.get("kind", "mechanistic"),
                "bb": int(il.get("backbone", 0)),
                "cp": int(il.get("cross_pillar", 0)),
            })

    trails_out = []
    for tr in trails_raw:
        step_nidxs = [nid_to_idx[sid] for sid in tr.get("steps", []) if sid in nid_to_idx]
        if len(step_nidxs) >= 2:
            trails_out.append({
                "id": tr["id"],
                "label": tr["label"],
                "summary": tr["summary"],
                "steps": step_nidxs,
            })

    concepts_out = []
    for c in cindex_list:
        c_nidx = nid_to_idx.get(c["id"], -1)
        top_nidxs = [nid_to_idx[it["id"].lower().replace("-", "_")] for it in c.get("top_items", [])[:10] if it["id"].lower().replace("-", "_") in nid_to_idx]
        c_quotes = []
        for it in c.get("top_items", [])[:10]:
            q_nidx = nid_to_idx.get(it["id"].lower().replace("-", "_"), -1)
            q_txt = (it.get("relevant_quote") or "").strip()
            if q_nidx >= 0 and q_txt:
                c_quotes.append({
                    "nidx": q_nidx,
                    "title": clip(it.get("title", ""), 95),
                    "url": it.get("best_url") or it.get("doi_url") or it.get("original_source_url") or it.get("open_access_url") or "",
                    "quote": clip(q_txt, 240),
                    "src": it.get("quote_source") or "Summary",
                    "year": it.get("year") or "",
                    "authors": trim_authors(it.get("authors", "")),
                })
            if len(c_quotes) >= 6:
                break
        concepts_out.append({
            "id": c["id"],
            "nidx": c_nidx,
            "pillar": c.get("pillar", "biology"),
            "label": c["label"],
            "short": c.get("short_label", c["label"]),
            "k": c["kind"],
            "ax": axis_idx_by_key.get(c.get("axis", "ml_s5_clinical"), max(0, len(axes_info) - 1)),
            "problem": c.get("problem", ""),
            "mechanism": c.get("mechanism", ""),
            "cnt": c["item_count"],
            "folders": list(c.get("top_source_folders", {}).items())[:5],
            "up": c.get("upstream_ideas", []),
            "dn": c.get("downstream_ideas", []),
            "ideas": c.get("key_ideas", [])[:5],
            "top": top_nidxs,
            "quotes": c_quotes,
        })

    leiden_out = []
    for lc in leiden_info:
        lidx = lc["idx"]
        lcx, lcy = l_centers.get(lidx, (0.0, 0.0))
        leiden_out.append({
            "idx": lidx,
            "label": lc["label"],
            "color": lc["color"],
            "cx": int(round(lcx)),
            "cy": int(round(lcy)),
            "r": int(round(l_radii.get(lidx, 300.0))),
            "total": lc["count"],
        })

    hyperedges_out = []
    for h in ana.get("hyperedges", []):
        m_idxs = [nid_to_idx[nid] for nid in h.get("nodes", []) if nid in nid_to_idx]
        if m_idxs:
            hyperedges_out.append({
                "id": h["id"],
                "label": h["label"],
                "axisIdx": axis_idx_by_key.get(h.get("domain", "ml_s5_clinical"), max(0, len(axes_info) - 1)),
                "summary": h.get("summary", ""),
                "nodes": m_idxs,
            })

    pillars_out = [
        {"idx": nid_to_idx[p["id"]], "label": p["label"], "cites": p.get("cites", 0), "pr": p.get("pr", 0)}
        for p in ana.get("top_pillars", []) if p["id"] in nid_to_idx
    ]
    bridges_out = [
        {"idx": nid_to_idx[b["id"]], "label": b["label"], "btw": b.get("btw", 0)}
        for b in ana.get("top_bridges", []) if b["id"] in nid_to_idx
    ]

    rel_map = {r: i for i, r in enumerate(rels_list)}
    edges_out = []
    seen_e = set()
    for e in raw_edges:
        si = nid_to_idx.get(e["source"])
        ti = nid_to_idx.get(e["target"])
        if si is None or ti is None or si == ti:
            continue
        ri = rel_map.get(e.get("relation", "related"), 0)
        key = (si, ti, ri)
        if key not in seen_e:
            seen_e.add(key)
            edges_out.extend((si, ti, ri))

    tl_raw = ana.get("timeline") or {}
    tl_eras = tl_raw.get("eras") or []
    tl_ms_raw = tl_raw.get("milestones") or []
    tl_lin_raw = tl_raw.get("lineage") or []

    era_x = [-1080, -720, -360, 0, 360, 720, 1080]
    bio_rows = defaultdict(list)
    ml_rows = defaultdict(list)
    for m in tl_ms_raw:
        ei = int(m.get("eraIdx", 0))
        if m.get("pillar") == "biology":
            bio_rows[ei].append(m["mid"])
        else:
            ml_rows[ei].append(m["mid"])

    ms_coords = {}
    for ei in range(7):
        bx = era_x[ei] if ei < len(era_x) else (ei - 3) * 360
        b_ids = bio_rows.get(ei, [])
        nb = len(b_ids)
        for r, mid in enumerate(b_ids):
            ms_coords[mid] = (bx, -48 - (nb - 1 - r) * 96, r, nb)
        m_ids = ml_rows.get(ei, [])
        nm = len(m_ids)
        for r, mid in enumerate(m_ids):
            ms_coords[mid] = (bx, 144 + r * 96, r, nm)

    tl_milestones = []
    mid_to_out = {}
    for m in tl_ms_raw:
        nidx = nid_to_idx.get(m["nid"], -1)
        if nidx < 0:
            continue
        tx, ty, row_idx, col_tot = ms_coords.get(m["mid"], (0, 0, 0, 1))
        idea_nidx = nid_to_idx.get(m.get("primaryIdea", ""), -1)
        out_idx = len(tl_milestones)
        mid_to_out[m["mid"]] = out_idx
        tl_milestones.append({
            "idx": out_idx,
            "mid": m["mid"],
            "nidx": nidx,
            "ideaNidx": idea_nidx,
            "eraIdx": int(m.get("eraIdx", 0)),
            "pillar": m.get("pillar", "biology"),
            "kindTag": m.get("kindTag", "Discovery"),
            "shortTitle": clip(m.get("shortTitle") or m.get("title") or "", 46),
            "title": m.get("title") or "",
            "year": int(m.get("year") or 2020),
            "cites": int(m.get("cites") or 0),
            "impact": m.get("impact") or "",
            "primaryConcept": m.get("primaryConcept") or "",
            "bestUrl": m.get("bestUrl") or "",
            "quote": clip(m.get("quote") or "", 220),
            "quoteSource": m.get("quoteSource") or "Summary",
            "tx": int(tx),
            "ty": int(ty),
            "row": int(row_idx),
            "colTot": int(col_tot),
        })

    tl_lineage = []
    for ln in tl_lin_raw:
        s_idx = mid_to_out.get(ln.get("srcMid"))
        t_idx = mid_to_out.get(ln.get("tgtMid"))
        if s_idx is None or t_idx is None or s_idx == t_idx:
            continue
        tl_lineage.append({
            "sIdx": s_idx,
            "tIdx": t_idx,
            "sNidx": tl_milestones[s_idx]["nidx"],
            "tNidx": tl_milestones[t_idx]["nidx"],
            "verb": ln.get("verb") or "evolves into",
        })

    concept_years_out = {}
    for idea_id, ymap in (tl_raw.get("concept_years") or {}).items():
        ci = nid_to_idx.get(idea_id, -1)
        if ci >= 0:
            concept_years_out[str(ci)] = ymap

    timeline_out = {
        "eras": tl_eras,
        "milestones": tl_milestones,
        "lineage": tl_lineage,
        "yearHistogram": tl_raw.get("year_histogram") or {},
        "conceptYears": concept_years_out,
    }

    payload = {
        "kinds": kinds_list,
        "rels": rels_list,
        "repros": repro_list,
        "verifyStatuses": vstatus_list,
        "quoteSources": qsrc_list,
        "corpora": corpora_out,
        "axes": axes_info,
        "axZones": ax_zones,
        "baseIdeas": base_ideas_out,
        "ideaLinks": idea_links_out,
        "trails": trails_out,
        "leiden": leiden_out,
        "hyperedges": hyperedges_out,
        "concepts": concepts_out,
        "pillars": pillars_out,
        "bridges": bridges_out,
        "timeline": timeline_out,
        "webXY": web_xy_flat,
        "nodes": nodes_out,
        "edges": edges_out,
        "stats": ana["stats"],
    }
    payload_json = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))

    html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Biology × Machine Learning Blueprint ({len(base_ideas_out)} Concepts · {len(nodes_out):,} nodes)</title>
<style>
  :root {{
    --bg: #0a0d16;
    --canvas-bg: radial-gradient(circle at center, #111827 0%, #070a12 100%);
    --panel: #111827;
    --panel-alt: #0f172a;
    --surface: #0f172a;
    --surface-hover: #1e293b;
    --hud-bg: rgba(15, 23, 42, 0.94);
    --border: #1f2937;
    --border-strong: #334155;
    --text: #f8fafc;
    --text-secondary: #cbd5e1;
    --text-muted: #94a3b8;
    --accent: #2563eb;
    --accent-soft: rgba(37, 99, 235, 0.22);
    --accent-text: #93c5fd;
    --cyan-bg: rgba(6, 182, 212, 0.16);
    --cyan-text: #22d3ee;
    --cyan-border: rgba(6, 182, 212, 0.42);
    --chip-bg: #1e293b;
    --chip-hover: #263248;
    --chip-text: #93c5fd;
    --oa-bg: rgba(16, 185, 129, 0.18);
    --oa-border: #10b981;
    --oa-text: #6ee7b7;
    --badge-low-bg: rgba(148, 163, 184, 0.16);
    --badge-low-text: #cbd5e1;
    --badge-hi-bg: rgba(16, 185, 129, 0.18);
    --badge-hi-text: #34d399;
    --badge-mid-bg: rgba(250, 204, 21, 0.16);
    --badge-mid-text: #facc15;
    --shadow: 0 6px 20px rgba(0, 0, 0, 0.45);
    --input-bg: #0b0e17;
  }}
  body.light {{
    --bg: #f8fafc;
    --canvas-bg: radial-gradient(circle at center, #ffffff 0%, #f1f5f9 100%);
    --panel: #ffffff;
    --panel-alt: #f8fafc;
    --surface: #ffffff;
    --surface-hover: #f1f5f9;
    --hud-bg: rgba(255, 255, 255, 0.96);
    --border: #e2e8f0;
    --border-strong: #cbd5e1;
    --text: #0f172a;
    --text-secondary: #334155;
    --text-muted: #475569;
    --accent: #2563eb;
    --accent-soft: rgba(37, 99, 235, 0.12);
    --accent-text: #1d4ed8;
    --cyan-bg: rgba(14, 116, 144, 0.10);
    --cyan-text: #0e7490;
    --cyan-border: rgba(14, 116, 144, 0.35);
    --chip-bg: #f1f5f9;
    --chip-hover: #e2e8f0;
    --chip-text: #1d4ed8;
    --oa-bg: rgba(5, 150, 105, 0.10);
    --oa-border: #059669;
    --oa-text: #047857;
    --badge-low-bg: rgba(15, 23, 42, 0.06);
    --badge-low-text: #334155;
    --badge-hi-bg: rgba(5, 150, 105, 0.12);
    --badge-hi-text: #047857;
    --badge-mid-bg: rgba(217, 119, 6, 0.12);
    --badge-mid-text: #b45309;
    --shadow: 0 4px 16px rgba(15, 23, 42, 0.10);
    --input-bg: #f8fafc;
  }}

  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ background: var(--bg); color: var(--text); font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; display: flex; height: 100vh; overflow: hidden; }}
  #canvas-wrap {{ flex: 1; position: relative; overflow: hidden; background: var(--canvas-bg); user-select: none; min-width: 0; }}
  canvas {{ display: block; width: 100%; height: 100%; cursor: grab; }}
  canvas.dragging {{ cursor: grabbing; }}

  #hud-top {{ position: absolute; top: 10px; left: 12px; right: 12px; display: flex; gap: 6px; flex-wrap: wrap; align-items: center; z-index: 10; pointer-events: none; }}
  .pill-bar {{ pointer-events: auto; display: flex; flex-wrap: wrap; gap: 4px; max-width: 100%; background: var(--hud-bg); backdrop-filter: blur(8px); border: 1px solid var(--border-strong); padding: 4px; border-radius: 8px; box-shadow: var(--shadow); align-items: center; }}
  .btn {{ background: transparent; border: 1px solid transparent; color: var(--text-secondary); font-size: 11.5px; font-weight: 500; padding: 4px 8px; border-radius: 5px; cursor: pointer; transition: 0.12s; white-space: nowrap; }}
  .btn:hover {{ background: var(--surface-hover); color: var(--text); }}
  .btn.active {{ background: var(--accent); color: #ffffff; border-color: var(--accent); }}
  .btn.green.active {{ background: #059669; color: #ffffff; border-color: #10b981; }}
  .btn.outline {{ border-color: var(--border-strong); }}
  select.ctrl {{ background: var(--surface); color: var(--text); border: 1px solid var(--border-strong); border-radius: 5px; padding: 4px 7px; font-size: 11.5px; outline: none; cursor: pointer; max-width: 225px; }}

  #filters-popover {{ position: absolute; top: 54px; right: 12px; z-index: 15; display: none; width: 295px; background: var(--hud-bg); backdrop-filter: blur(10px); border: 1px solid var(--border-strong); border-radius: 9px; padding: 10px 12px; box-shadow: var(--shadow); flex-direction: column; gap: 8px; }}
  #filters-popover.open {{ display: flex; }}
  .pop-row {{ display: flex; flex-direction: column; gap: 3px; font-size: 11px; color: var(--text-muted); }}
  .pop-row select {{ max-width: 100%; width: 100%; }}
  .pop-actions {{ display: flex; flex-wrap: wrap; gap: 5px; margin-top: 2px; }}

  #focus-banner {{ position: absolute; top: 54px; left: 12px; z-index: 11; display: none; pointer-events: auto; flex-wrap: wrap; gap: 6px; align-items: center; max-width: calc(100% - 24px); background: var(--hud-bg); backdrop-filter: blur(8px); border: 1px solid var(--cyan-border); padding: 6px 10px; border-radius: 8px; box-shadow: var(--shadow); font-size: 12px; color: var(--text); }}
  #focus-banner.visible {{ display: flex; }}
  .focus-name {{ font-weight: 700; max-width: 310px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; color: var(--text); }}
  .focus-meta {{ font-size: 11px; color: var(--text-muted); margin-right: 4px; }}

  #bottom-hud {{ position: absolute; bottom: 12px; left: 12px; right: 12px; display: flex; flex-direction: column; gap: 6px; align-items: flex-start; pointer-events: none; z-index: 9; }}
  #timeline-bar {{ pointer-events: auto; display: flex; align-items: center; gap: 8px; flex-wrap: wrap; background: var(--hud-bg); backdrop-filter: blur(8px); border: 1px solid var(--border-strong); padding: 5px 10px; border-radius: 8px; box-shadow: var(--shadow); font-size: 11.5px; color: var(--text); max-width: min(560px, 100%); }}
  #time-slider {{ width: 170px; accent-color: var(--accent); cursor: pointer; }}
  #time-lbl {{ font-weight: 700; min-width: 132px; color: var(--accent-text); }}
  .era-strip {{ display: flex; flex-wrap: wrap; gap: 4px; margin-bottom: 8px; }}
  .era-pill {{ font-size: 10.5px; font-weight: 600; padding: 3px 7px; border-radius: 6px; border: 1px solid var(--border-strong); background: var(--surface); color: var(--text); cursor: pointer; }}
  .era-pill:hover {{ background: var(--surface-hover); border-color: var(--accent); }}
  .tl-filter-row {{ display: flex; gap: 5px; margin-bottom: 8px; flex-wrap: wrap; align-items: center; }}
  .ms-card {{ background: var(--surface); border: 1px solid var(--border); border-left: 4px solid var(--accent); border-radius: 7px; padding: 8px 10px; margin-bottom: 7px; cursor: pointer; transition: opacity 0.15s; }}
  .ms-card:hover {{ background: var(--surface-hover); }}
  .ms-card.sel-card {{ border-color: var(--accent); background: var(--accent-soft); }}
  .ms-card.ms-future {{ opacity: 0.45; }}
  .ms-quote {{ font-size: 11px; font-style: italic; color: var(--text-secondary); margin-top: 5px; padding-left: 7px; border-left: 2px solid var(--cyan-border); line-height: 1.4; }}

  #legend-box {{ background: var(--hud-bg); backdrop-filter: blur(8px); border: 1px solid var(--border-strong); padding: 6px 11px; border-radius: 8px; font-size: 11px; color: var(--text-secondary); pointer-events: none; line-height: 1.5; max-width: min(780px, 100%); box-shadow: var(--shadow); }}
  #legend-box.hidden-legend .leg-details {{ display: none; }}
  .leg-row {{ display: flex; flex-wrap: wrap; gap: 10px; align-items: center; }}
  .leg-item {{ display: inline-flex; align-items: center; gap: 5px; }}
  .line-sw {{ display: inline-block; width: 14px; height: 2px; border-radius: 2px; }}

  #tooltip {{ position: absolute; display: none; pointer-events: none; background: var(--hud-bg); border: 1px solid var(--accent); color: var(--text); padding: 8px 11px; border-radius: 7px; font-size: 12px; max-width: 380px; box-shadow: var(--shadow); z-index: 20; line-height: 1.45; }}
  .tip-meta {{ color: var(--text-muted); font-size: 11px; }}
  .tip-sum {{ margin-top: 4px; color: var(--text-secondary); font-size: 11px; }}

  #sidebar {{ width: 430px; background: var(--panel); border-left: 1px solid var(--border); display: flex; flex-direction: column; overflow: hidden; flex-shrink: 0; transition: width 0.15s ease; }}
  #sidebar.collapsed {{ width: 0; border-left: none; }}
  #search-wrap {{ padding: 10px 12px; border-bottom: 1px solid var(--border); }}
  #search, .filter-input {{ width: 100%; background: var(--input-bg); border: 1px solid var(--border-strong); color: var(--text); padding: 7px 10px; border-radius: 6px; font-size: 12.5px; outline: none; }}
  #search:focus, .filter-input:focus {{ border-color: var(--accent); }}
  .filter-input {{ font-size: 12px; margin-bottom: 8px; }}
  #search-results {{ max-height: 240px; overflow-y: auto; border-bottom: 1px solid var(--border); display: none; background: var(--panel-alt); }}
  .search-item {{ padding: 7px 12px; cursor: pointer; font-size: 12px; border-bottom: 1px solid var(--border); display: flex; justify-content: space-between; gap: 8px; align-items: center; color: var(--text); }}
  .search-item:hover {{ background: var(--surface-hover); }}
  .search-title {{ white-space: nowrap; overflow: hidden; text-overflow: ellipsis; flex: 1; }}

  #tabs {{ display: flex; border-bottom: 1px solid var(--border); background: var(--panel-alt); }}
  .tab-btn {{ flex: 1; padding: 9px 8px; font-size: 12px; font-weight: 600; color: var(--text-muted); background: transparent; border: none; border-bottom: 2px solid transparent; cursor: pointer; }}
  .tab-btn.active {{ color: var(--text); border-bottom-color: var(--accent); background: var(--panel); }}

  .tab-pane {{ flex: 1; overflow-y: auto; padding: 12px 14px; display: none; }}
  .tab-pane.active {{ display: block; }}

  .stat-grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px; margin-bottom: 10px; }}
  .stat-card {{ background: var(--panel-alt); border: 1px solid var(--border); border-radius: 7px; padding: 7px 8px; text-align: center; }}
  .stat-val {{ font-size: 15px; font-weight: 700; color: var(--text); }}
  .stat-lbl {{ font-size: 10px; color: var(--text-muted); margin-top: 1px; }}

  .trail-box {{ background: var(--panel-alt); border: 1px solid var(--border-strong); border-radius: 8px; padding: 8px 10px; margin-bottom: 10px; }}
  .trail-hdr {{ font-size: 10.5px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; color: var(--text-muted); margin-bottom: 6px; display: flex; justify-content: space-between; align-items: center; }}
  .trail-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 5px; }}
  .trail-btn {{ text-align: left; background: var(--surface); border: 1px solid var(--border-strong); color: var(--text); font-size: 11px; font-weight: 600; padding: 5px 8px; border-radius: 6px; cursor: pointer; line-height: 1.3; }}
  .trail-btn:hover {{ background: var(--surface-hover); border-color: var(--accent); }}
  .trail-btn.active {{ background: var(--accent-soft); border-color: var(--accent); color: var(--accent-text); }}

  .pillar-banner {{ font-size: 12px; font-weight: 800; letter-spacing: 0.04em; text-transform: uppercase; padding: 6px 8px; border-radius: 6px; margin: 12px 0 6px; display: flex; justify-content: space-between; align-items: center; }}
  .pillar-bio {{ background: rgba(16, 185, 129, 0.14); color: #10b981; border: 1px solid rgba(16, 185, 129, 0.35); }}
  .pillar-ml {{ background: rgba(139, 92, 246, 0.14); color: #a78bfa; border: 1px solid rgba(139, 92, 246, 0.35); }}
  body.light .pillar-ml {{ color: #6d28d9; }}

  .ax-hdr {{ font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.04em; margin: 10px 0 3px; display: flex; align-items: center; gap: 6px; color: var(--text); }}
  .ax-q {{ font-size: 11px; color: var(--text-muted); margin-bottom: 6px; font-style: italic; }}
  .dom-card {{ background: var(--surface); border: 1px solid var(--border); border-left: 4px solid var(--accent); border-radius: 7px; padding: 8px 10px; margin-bottom: 7px; cursor: pointer; }}
  .dom-card:hover {{ background: var(--surface-hover); }}
  .dom-card.sel-card {{ border-color: var(--accent); background: var(--accent-soft); }}
  .dom-head {{ display: flex; align-items: center; gap: 6px; margin-bottom: 3px; }}
  .dom-title {{ font-size: 12px; font-weight: 600; color: var(--text); flex: 1; }}
  .dom-desc {{ font-size: 11px; color: var(--text-muted); line-height: 1.4; }}
  .dom-meta {{ font-size: 10.5px; color: var(--text-secondary); margin-top: 4px; display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }}
  .dom-lm {{ font-size: 11px; color: var(--accent-text); cursor: pointer; display: block; margin-top: 2px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
  .dom-lm:hover {{ text-decoration: underline; }}

  .badge {{ font-size: 10px; padding: 1px 6px; border-radius: 999px; font-weight: 600; display: inline-block; }}
  .b-cyan {{ background: var(--cyan-bg); color: var(--cyan-text); border: 1px solid var(--cyan-border); cursor: pointer; }}
  .b-hi {{ background: var(--badge-hi-bg); color: var(--badge-hi-text); }}
  .b-mid {{ background: var(--badge-mid-bg); color: var(--badge-mid-text); }}
  .b-low {{ background: var(--badge-low-bg); color: var(--badge-low-text); }}

  .box {{ background: var(--surface); border: 1px solid var(--border); border-radius: 7px; padding: 9px 10px; margin-top: 8px; font-size: 12px; line-height: 1.5; color: var(--text-secondary); }}
  .box h4 {{ font-size: 10.5px; text-transform: uppercase; letter-spacing: 0.05em; color: var(--text-muted); margin-bottom: 5px; display: flex; justify-content: space-between; align-items: center; }}
  .chip {{ display: inline-block; background: var(--chip-bg); border: 1px solid var(--border-strong); color: var(--chip-text); font-size: 11px; padding: 3px 8px; border-radius: 5px; margin: 2px 4px 2px 0; text-decoration: none; }}
  .chip:hover {{ background: var(--chip-hover); color: var(--text); }}
  .chip.primary {{ background: var(--accent-soft); border-color: var(--accent); color: var(--accent-text); font-weight: 600; }}
  .chip.oa {{ background: var(--oa-bg); border-color: var(--oa-border); color: var(--oa-text); font-weight: 600; }}
  .conn-card {{ background: var(--panel-alt); border: 1px solid var(--border); border-left: 3px solid var(--accent); border-radius: 6px; padding: 7px 9px; margin: 5px 0; font-size: 11.5px; }}
  .conn-head {{ display: flex; align-items: center; gap: 6px; justify-content: space-between; margin-bottom: 2px; cursor: pointer; }}
  .conn-target {{ font-weight: 600; color: var(--text); flex: 1; }}
  .conn-target:hover {{ color: var(--accent-text); text-decoration: underline; }}
  .conn-verb {{ font-size: 10px; font-weight: 700; text-transform: uppercase; color: var(--cyan-text); }}
  .conn-rat {{ font-size: 11px; color: var(--text-muted); line-height: 1.38; margin-bottom: 4px; }}
  .conn-foot {{ display: flex; gap: 6px; align-items: center; font-size: 10.5px; color: var(--text-secondary); }}
  .nb-group-title {{ font-size: 10.5px; color: var(--text-muted); text-transform: uppercase; letter-spacing: 0.05em; margin: 10px 0 4px; }}
  .neighbor-link {{ display: flex; justify-content: space-between; gap: 6px; padding: 5px 8px; margin: 3px 0; border-radius: 4px; cursor: pointer; font-size: 11.5px; background: var(--surface); border: 1px solid var(--border); border-left: 3px solid var(--border-strong); color: var(--text); }}
  .neighbor-link:hover {{ background: var(--surface-hover); }}
  .neighbor-name {{ overflow: hidden; text-overflow: ellipsis; white-space: nowrap; flex: 1; }}
  .neighbor-tag {{ color: var(--text-muted); font-size: 10px; flex-shrink: 0; }}
  .ins-title {{ font-size: 14px; font-weight: 700; color: var(--text); line-height: 1.35; margin-bottom: 6px; }}
  .ins-meta {{ font-size: 11.5px; color: var(--text-secondary); margin-bottom: 3px; }}
  .muted {{ color: var(--text-muted); font-size: 11.5px; }}
  .sec-hdr {{ font-size: 10.5px; color: var(--text-muted); margin: 6px 0 2px; font-weight: 600; }}
  .empty-msg {{ color: var(--text-muted); font-style: italic; font-size: 12.5px; margin-top: 12px; line-height: 1.5; }}
  .path-link {{ cursor: pointer; color: var(--cyan-text); font-weight: 600; }}
  .yr-pill {{ display: none; margin-left: 4px; background: linear-gradient(90deg, #3b82f6, #10b981, #f59e0b, #ef4444); padding: 0 7px; border-radius: 3px; color: #ffffff; font-weight: 700; }}
</style>
</head>
<body>
<div id="canvas-wrap">
  <canvas id="cv"></canvas>
  <div id="hud-top">
    <div class="pill-bar" id="view-bar">
      <button class="btn green active" data-view="ideas" title="21 First-Principles Biology &amp; ML Concepts">Concept Map ({len(base_ideas_out)})</button>
      <button class="btn green" data-view="benchmarks" title="Concepts + Canonical Benchmarks">+ Benchmarks</button>
      <button class="btn green" data-view="map" title="Concepts + Benchmarks + Landmark Papers">+ Landmarks</button>
      <button class="btn green" data-view="full" title="All {len(nodes_out):,} grounded nodes">Full ({len(nodes_out):,})</button>
    </div>
    <div class="pill-bar">
      <button class="btn green outline" id="btn-timeline" title="Switch to chronological 7-Era Timeline of Discoveries &amp; Inventions">⏳ Timeline ({len(tl_milestones)})</button>
      <select id="layout-mode" class="ctrl" title="Spatial arrangement">
        <option value="first_principles" selected>Biology × ML Blueprint</option>
        <option value="timeline">Timeline of Discoveries (1981 → 2026)</option>
        <option value="idea_web">2-Pillar Web</option>
        <option value="leiden">Leiden Clusters (Q={ana['stats'].get('leiden_modularity', 0.61):.2f})</option>
      </select>
      <select id="edge-mode" class="ctrl" title="Connection density">
        <option value="backbone" selected>Edges: Core Flow ({ana['stats'].get('backbone_links_count', 30)})</option>
        <option value="all_ideas">Edges: All Concept Links ({len(idea_links_out)})</option>
        <option value="focus">Edges: Hover/Selected Only</option>
        <option value="cites">Edges: Citations &amp; Refs</option>
        <option value="all">Edges: Full Web</option>
      </select>
    </div>
    <div class="pill-bar">
      <button class="btn" id="btn-fit" title="Fit blueprint to screen">Fit</button>
      <button class="btn" id="btn-reset" title="Reset view &amp; camera">Reset</button>
      <button class="btn outline" id="btn-theme" title="Toggle Dark / Light theme (T)">☀ Light</button>
      <button class="btn outline" id="btn-filters" title="More filters, zoom, isolate &amp; export">⚙ Filters</button>
      <button class="btn outline" id="btn-sidebar" title="Toggle right sidebar">◧</button>
    </div>
  </div>
  <div id="filters-popover">
    <div class="pop-row">
      <span>Corpus Group Filter</span>
      <select id="corpus-select" class="ctrl">
        <option value="all" selected>Corpus: All ({sum(c['cnt'] for c in corpora_out[:-1]):,})</option>
        {"".join(f'<option value="{c["idx"]}">{c["name"]} ({c["cnt"]})</option>' for c in corpora_out[:-1])}
      </select>
    </div>
    <div class="pop-row">
      <span>Color Overlay</span>
      <select id="color-mode" class="ctrl">
        <option value="axis" selected>Color: Stage / Pillar</option>
        <option value="leiden">Color: Leiden Cluster</option>
        <option value="year">Color: Year Overlay</option>
        <option value="corpus">Color: Corpus Group</option>
        <option value="centrality">Color: Pillars &amp; Bridges</option>
      </select>
    </div>
    <div class="pop-row">
      <span>Labels</span>
      <select id="label-mode" class="ctrl">
        <option value="smart" selected>Labels: Smart</option>
        <option value="hubs">Labels: Concepts Only</option>
        <option value="selected">Labels: Selected Only</option>
      </select>
    </div>
    <div class="pop-actions">
      <button class="btn outline green" id="btn-core">Core k≥8</button>
      <button class="btn outline green" id="btn-iso">Isolate</button>
      <button class="btn outline" id="btn-zin">+</button>
      <button class="btn outline" id="btn-zout">-</button>
      <button class="btn outline" id="btn-export">Export CSV</button>
      <button class="btn outline" id="btn-legend">Legend ?</button>
    </div>
  </div>
  <div id="focus-banner"></div>
  <div id="bottom-hud">
    <div id="timeline-bar">
      <button class="btn outline" id="btn-play-time" title="Play evolutionary chronology from 1999 to 2026">▶ Play</button>
      <input id="time-slider" type="range" min="1999" max="2026" value="2026" step="1" title="Scrub chronological discoveries up to year" />
      <span id="time-lbl">Timeline: All (1981–2026)</span>
      <button class="btn outline" id="btn-time-reset" title="Show all years up to 2026">All Years</button>
    </div>
    <div id="legend-box">
    <div class="leg-row leg-details">
      <span class="leg-item"><span class="line-sw" style="background:#10b981"></span>Biology Causal Flow</span>
      <span class="leg-item"><span class="line-sw" style="background:#8b5cf6"></span>ML Pipeline Flow</span>
      <span class="leg-item"><span class="line-sw" style="background:#38bdf8;border-bottom:1px dashed #38bdf8"></span>Bio ↔ ML Bridge</span>
      <span class="leg-item"><span class="line-sw" style="background:#f59e0b"></span>← Upstream</span>
      <span class="leg-item"><span class="line-sw" style="background:#22d3ee"></span>→ Downstream</span>
    </div>
    <div class="leg-row">
      <span class="leg-details" style="display:inline-flex;flex-wrap:wrap;gap:9px;align-items:center">
        <span class="leg-item">▢ Concept Card</span>
        <span class="leg-item">◆ Benchmark</span>
        <span class="leg-item">■ Code</span>
        <span class="leg-item">● Paper</span>
      </span>
      <span id="year-scale" class="yr-pill">≤2019 → 2026</span>
      <span id="stats-txt" style="margin-left:auto"></span>
    </div>
  </div>
  </div>
  <div id="tooltip"></div>
</div>

<div id="sidebar">
  <div id="search-wrap">
    <input id="search" type="text" placeholder="Search {len(nodes_out):,} nodes (concept, problem, paper, DOI, code)..." autocomplete="off" />
  </div>
  <div id="search-results"></div>
  <div id="tabs">
    <button class="tab-btn active" data-tab="ideas">Basics ({len(base_ideas_out)})</button>
    <button class="tab-btn" data-tab="timeline">Timeline ({len(tl_milestones)})</button>
    <button class="tab-btn" data-tab="benchmarks">Benchmarks &amp; Stats</button>
    <button class="tab-btn" data-tab="inspector">Inspector</button>
  </div>
  <div id="pane-ideas" class="tab-pane active">
    <div id="trails-bar"></div>
    <input id="idea-filter" class="filter-input" type="text" placeholder="Filter 21 Biology &amp; ML concepts by problem or mechanism..." />
    <div id="ideas-list"></div>
  </div>
  <div id="pane-timeline" class="tab-pane"></div>
  <div id="pane-benchmarks" class="tab-pane"></div>
  <div id="pane-inspector" class="tab-pane">
    <div class="empty-msg">Hover or click any <b>Concept Card</b> on the Biology (top) or Machine Learning (bottom) track to see how it connects across the bridge corridor, or start a <b>Guided Story</b> in the Basics tab.</div>
  </div>
</div>

<script>
const DATA = {payload_json};
const KINDS = DATA.kinds;
const RELS = DATA.rels;
const REPROS = DATA.repros;
const AXES = DATA.axes || [];
const AX_ZONES = DATA.axZones || [];
const BASE_IDEAS = DATA.baseIdeas || [];
const BASE_IDEA_BY_NIDX = new Map(BASE_IDEAS.map(b => [b.nidx, b]));
const IDEA_LINKS = DATA.ideaLinks || [];
const TRAILS = DATA.trails || [];
const CORPORA = DATA.corpora || [];
const THEME_IDX = Math.max(0, CORPORA.length - 1);
const LEIDEN = DATA.leiden || [];
const HYPEREDGES = DATA.hyperedges || [];
const CONCEPTS = DATA.concepts || [];
const CONCEPT_BY_NIDX = new Map(CONCEPTS.map((c, i) => [c.nidx, i]));
const PILLARS = DATA.pillars || [];
const BRIDGES = DATA.bridges || [];
const TIMELINE = DATA.timeline || {{ eras: [], milestones: [], lineage: [], yearHistogram: {{}}, conceptYears: {{}} }};
const TL_ERAS = TIMELINE.eras || [];
const MILESTONES = TIMELINE.milestones || [];
const MILESTONE_BY_NIDX = new Map(MILESTONES.map(m => [m.nidx, m]));
const LINEAGE = TIMELINE.lineage || [];
const LINEAGE_BY_MIDX = Array.from({{ length: MILESTONES.length }}, () => []);
LINEAGE.forEach((ln, li) => {{
  if (LINEAGE_BY_MIDX[ln.sIdx]) LINEAGE_BY_MIDX[ln.sIdx].push(li);
  if (LINEAGE_BY_MIDX[ln.tIdx]) LINEAGE_BY_MIDX[ln.tIdx].push(li);
}});
let timelineYear = 2026;
let timelineFilter = 'all';
let playTimer = null;
const WEB_XY = DATA.webXY || [];
const VERIFY_STATUSES = DATA.verifyStatuses || [];
const QUOTE_SOURCES = DATA.quoteSources || [];
const NODES = DATA.nodes;
const RAW_EDGES = DATA.edges;
const E_COUNT = (RAW_EDGES.length / 3) | 0;
const EDGE_U = new Int32Array(E_COUNT);
const EDGE_V = new Int32Array(E_COUNT);
const EDGE_R = new Uint8Array(E_COUNT);
const BASE_IDEA_NIDXS = BASE_IDEAS.map(b => b.nidx).filter(i => i >= 0);
const MILESTONE_NIDXS = MILESTONES.map(m => m.nidx).filter(i => i >= 0);
const STATS = DATA.stats;

function getNodeQuote(n) {{
  const q = n[35];
  if (q === 0) return n[22] || '';
  if (typeof q === 'number') return (n[22] || '').slice(0, q);
  return q || '';
}}
function getQuoteSource(n) {{
  return typeof n[36] === 'number' ? (QUOTE_SOURCES[n[36]] || '') : (n[36] || '');
}}
function getVerifyStatus(n) {{
  return typeof n[21] === 'number' ? (VERIFY_STATUSES[n[21]] || '') : (n[21] || '');
}}
function getBestUrl(n) {{
  const b = n[37];
  if (b === 0) return n[15] || '';
  if (b === 1) return deriveDoiUrl(n[14], '');
  if (b === 2) return n[17] || '';
  if (b === 3) return n[18] || '';
  return b || n[15] || deriveDoiUrl(n[14], '') || n[17] || n[18] || '';
}}

const CARD_W = 228;
const CARD_H = 82;

const THEMES = {{
  dark: {{
    bg: '#070a12',
    zoneFillAlpha: '0d',
    zoneStrokeAlpha: '38',
    corridorBg: 'rgba(15, 23, 42, 0.72)',
    corridorBorder: 'rgba(56, 189, 248, 0.28)',
    corridorText: '#7dd3fc',
    bannerBioText: '#34d399',
    bannerMlText: '#c4b5fd',
    discFillAlpha: '12',
    discStrokeAlpha: '48',
    cardBg: '#0f172a',
    cardBgSel: '#172554',
    cardBorder: '#334155',
    cardTitle: '#f8fafc',
    cardMeta: '#94a3b8',
    cardTagBioBg: 'rgba(16, 185, 129, 0.16)',
    cardTagBioText: '#6ee7b7',
    cardTagMlBg: 'rgba(139, 92, 246, 0.18)',
    cardTagMlText: '#c4b5fd',
    bioArc: 'rgba(16, 185, 129, 0.72)',
    mlArc: 'rgba(139, 92, 246, 0.76)',
    bridgeArc: 'rgba(56, 189, 248, 0.72)',
    secArc: 'rgba(148, 163, 184, 0.22)',
    upArc: '#f59e0b',
    dnArc: '#22d3ee',
    bridgeHiArc: '#c084fc',
    trailArc: '#fbbf24',
    edgeOther: 'rgba(148, 163, 184, 0.14)',
    edgePeers: 'rgba(167, 139, 250, 0.24)',
    edgeCode: 'rgba(56, 189, 248, 0.26)',
    edgeData: 'rgba(245, 158, 11, 0.26)',
    edgeCites: 'rgba(250, 204, 21, 0.45)',
    edgeCross: 'rgba(16, 185, 129, 0.72)',
    egoCites: '#facc15',
    egoPeers: '#a78bfa',
    egoCode: '#60a5fa',
    egoData: '#f59e0b',
    egoCross: '#10b981',
    pathStroke: '#22d3ee',
    selStroke: '#ffffff',
    pathSelStroke: '#ecfeff',
    hubStroke: 'rgba(255, 255, 255, 0.72)',
    dimNodeNeutral: '#334155',
    ringStroke: 'rgba(148, 163, 184, 0.24)',
    ringLabel: 'rgba(148, 163, 184, 0.85)',
    pillBg: 'rgba(15, 23, 42, 0.92)',
    pillBgFocus: 'rgba(30, 41, 59, 0.98)',
    pillBorder: 'rgba(148, 163, 184, 0.32)',
    pillText: '#e2e8f0',
    pillTextFocus: '#ffffff',
    edgePillBg: 'rgba(15, 23, 42, 0.96)',
    edgePillText: '#93c5fd',
    clusterPillBg: 'rgba(15, 23, 42, 0.92)'
  }},
  light: {{
    bg: '#f1f5f9',
    zoneFillAlpha: '12',
    zoneStrokeAlpha: '48',
    corridorBg: 'rgba(226, 232, 240, 0.55)',
    corridorBorder: 'rgba(2, 132, 199, 0.30)',
    corridorText: '#0369a1',
    bannerBioText: '#047857',
    bannerMlText: '#6d28d9',
    discFillAlpha: '14',
    discStrokeAlpha: '55',
    cardBg: '#ffffff',
    cardBgSel: '#eff6ff',
    cardBorder: '#cbd5e1',
    cardTitle: '#0f172a',
    cardMeta: '#475569',
    cardTagBioBg: 'rgba(5, 150, 105, 0.12)',
    cardTagBioText: '#047857',
    cardTagMlBg: 'rgba(109, 40, 217, 0.12)',
    cardTagMlText: '#6d28d9',
    bioArc: 'rgba(5, 150, 105, 0.68)',
    mlArc: 'rgba(109, 40, 217, 0.72)',
    bridgeArc: 'rgba(2, 132, 199, 0.70)',
    secArc: 'rgba(71, 85, 105, 0.22)',
    upArc: '#d97706',
    dnArc: '#0284c7',
    bridgeHiArc: '#7c3aed',
    trailArc: '#d97706',
    edgeOther: 'rgba(100, 116, 139, 0.16)',
    edgePeers: 'rgba(124, 58, 237, 0.22)',
    edgeCode: 'rgba(2, 132, 199, 0.26)',
    edgeData: 'rgba(217, 119, 6, 0.26)',
    edgeCites: 'rgba(202, 138, 4, 0.48)',
    edgeCross: 'rgba(5, 150, 105, 0.68)',
    egoCites: '#ca8a04',
    egoPeers: '#7c3aed',
    egoCode: '#0284c7',
    egoData: '#d97706',
    egoCross: '#059669',
    pathStroke: '#0891b2',
    selStroke: '#0f172a',
    pathSelStroke: '#0e7490',
    hubStroke: 'rgba(15, 23, 42, 0.50)',
    dimNodeNeutral: '#94a3b8',
    ringStroke: 'rgba(15, 23, 42, 0.16)',
    ringLabel: 'rgba(51, 65, 85, 0.85)',
    pillBg: 'rgba(255, 255, 255, 0.94)',
    pillBgFocus: 'rgba(255, 255, 255, 0.99)',
    pillBorder: 'rgba(148, 163, 184, 0.60)',
    pillText: '#1e293b',
    pillTextFocus: '#0f172a',
    edgePillBg: 'rgba(255, 255, 255, 0.97)',
    edgePillText: '#1d4ed8',
    clusterPillBg: 'rgba(255, 255, 255, 0.94)'
  }}
}};

let currentTheme = 'dark';
try {{
  const savedTheme = localStorage.getItem('bkg_theme');
  if (savedTheme === 'light' || savedTheme === 'dark') currentTheme = savedTheme;
}} catch (e) {{}}

const NODE_HYPER = Array.from({{ length: NODES.length }}, () => []);
HYPEREDGES.forEach((h, hIdx) => h.nodes.forEach(nIdx => NODE_HYPER[nIdx].push(hIdx)));
const FLOW_COORDS = NODES.map(n => [n[2], n[3]]);
const CORPUS_COLORS = CORPORA.map(c => c.color);

const REL_LABELS = {{
  idea_connects: 'connects',
  addresses_idea: 'addresses concept',
  resource_for: 'benchmark for',
  cites: 'cites',
  shared_references: 'shared refs',
  related_work: 'related work',
  same_work_across_folders: 'same work (cross-folder)',
  same_work_version: 'version/dup',
  has_code: 'uses code',
  uses_dataset: 'uses dataset',
  authored_by: 'authored by'
}};

const REL_IDEACONN = RELS.indexOf('idea_connects');
const REL_CITES = RELS.indexOf('cites');
const REL_SHARED_REF = RELS.indexOf('shared_references');
const REL_RELATED = RELS.indexOf('related_work');
const REL_CROSS = RELS.indexOf('same_work_across_folders');
const REL_CODE = RELS.indexOf('has_code');
const REL_DATA = RELS.indexOf('uses_dataset');
const REL_RES = RELS.indexOf('resource_for');

const KIND_IDEA = KINDS.indexOf('idea');
const KIND_DATASET = KINDS.indexOf('dataset');
const KIND_SCODE = KINDS.indexOf('shared_code');
const KIND_CODE = KINDS.indexOf('code');
const KIND_AUTHOR = KINDS.indexOf('author');

const ADJ_DEG = new Int32Array(NODES.length);
for (let i = 0, j = 0; i < E_COUNT; i++, j += 3) {{
  const u = RAW_EDGES[j], v = RAW_EDGES[j + 1], r = RAW_EDGES[j + 2];
  EDGE_U[i] = u; EDGE_V[i] = v; EDGE_R[i] = r;
  ADJ_DEG[u]++; ADJ_DEG[v]++;
}}
const ADJ_OFF = new Int32Array(NODES.length + 1);
for (let i = 0; i < NODES.length; i++) ADJ_OFF[i + 1] = ADJ_OFF[i] + ADJ_DEG[i];
const ADJ_NBR = new Int32Array(E_COUNT * 2);
const ADJ_REL = new Uint8Array(E_COUNT * 2);
const ADJ_DIR = new Uint8Array(E_COUNT * 2);
const _adjCur = ADJ_OFF.slice(0, NODES.length);
for (let i = 0; i < E_COUNT; i++) {{
  const u = EDGE_U[i], v = EDGE_V[i], r = EDGE_R[i];
  const pu = _adjCur[u]++; ADJ_NBR[pu] = v; ADJ_REL[pu] = r; ADJ_DIR[pu] = 1;
  const pv = _adjCur[v]++; ADJ_NBR[pv] = u; ADJ_REL[pv] = r; ADJ_DIR[pv] = 0;
}}
const BFS_Q = new Int32Array(NODES.length);
const BFS_PREV = new Int32Array(NODES.length);
const BFS_REL = new Uint8Array(NODES.length);

const IDEA_LINKS_BY_NODE = Array.from({{ length: NODES.length }}, () => []);
const LINK_BY_PAIR = new Map();
IDEA_LINKS.forEach((il, li) => {{
  IDEA_LINKS_BY_NODE[il.s].push(li);
  IDEA_LINKS_BY_NODE[il.t].push(li);
  LINK_BY_PAIR.set(il.s + ':' + il.t, li);
  LINK_BY_PAIR.set(il.t + ':' + il.s, li);
}});

const CELL = 80;
const GRID = new Map();
function gridKey(gx, gy) {{ return ((gx + 32768) << 16) | ((gy + 32768) & 0xffff); }}
let minX = Infinity, maxX = -Infinity, minY = Infinity, maxY = -Infinity;
function rebuildSpatialIndex() {{
  GRID.clear();
  minX = Infinity; maxX = -Infinity; minY = Infinity; maxY = -Infinity;
  for (let i = 0; i < NODES.length; i++) {{
    const x = NODES[i][2], y = NODES[i][3];
    if (x < minX) minX = x; if (x > maxX) maxX = x;
    if (y < minY) minY = y; if (y > maxY) maxY = y;
    const k = gridKey(Math.floor(x / CELL), Math.floor(y / CELL));
    let arr = GRID.get(k);
    if (!arr) {{ arr = []; GRID.set(k, arr); }}
    arr.push(i);
  }}
}}
rebuildSpatialIndex();

const visibleAxes = new Uint8Array(AXES.length).fill(1);
let viewMode = 'ideas';
let layoutMode = 'first_principles';
let colorMode = 'axis';
let coreOnly = false;
let corpusFilter = 'all';
let edgeMode = 'backbone';
let labelMode = 'smart';
let selectedIdx = -1;
let hoveredIdx = -1;
let activeTrailIdx = -1;
let isolateMode = 0;
let isoSet = null;
let focusCenterIdx = -1;
let focusHyperIdx = -1;
let focusLimit = 36;
let focusRadial = true;
let focusTotalNeighbors = 0;
let focusTitle = '';
let preFocusCoords = null;
let pathPickSource = -1;
let activePath = null;
let isDragging = false;

const nodeVisible = new Uint8Array(NODES.length).fill(1);
let visibleCount = 0;

const canvas = document.getElementById('cv');
const ctx = canvas.getContext('2d', {{ alpha: false }});
let W = 1, H = 1, DPR = 1;
let camX = 0, camY = 55, camScale = 0.55;

function esc(s) {{
  return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;').replace(/'/g,'&#39;');
}}
function badgeTint(color) {{
  return currentTheme === 'light'
    ? `background:${{color}}1a;color:${{color}};border:1px solid ${{color}}66`
    : `background:${{color}}22;color:${{color}};border:1px solid ${{color}}55`;
}}
function applyTheme(mode) {{
  currentTheme = (mode === 'light') ? 'light' : 'dark';
  document.body.classList.toggle('light', currentTheme === 'light');
  const btn = document.getElementById('btn-theme');
  if (btn) btn.textContent = currentTheme === 'light' ? '🌙 Dark' : '☀ Light';
  try {{ localStorage.setItem('bkg_theme', currentTheme); }} catch (e) {{}}
  if (selectedIdx >= 0) showInspector(selectedIdx);
  renderTrailsBar();
  renderIdeasList(document.getElementById('idea-filter')?.value || '');
  renderTimelinePane(timelineFilter);
  renderBenchmarksPane();
  scheduleDraw();
}}
function switchTab(name) {{
  document.querySelectorAll('.tab-btn').forEach(b => b.classList.toggle('active', b.dataset.tab === name));
  document.getElementById('pane-ideas').classList.toggle('active', name === 'ideas');
  document.getElementById('pane-timeline')?.classList.toggle('active', name === 'timeline');
  document.getElementById('pane-benchmarks').classList.toggle('active', name === 'benchmarks');
  document.getElementById('pane-inspector').classList.toggle('active', name === 'inspector');
}}
document.querySelectorAll('.tab-btn').forEach(b => b.onclick = () => switchTab(b.dataset.tab));

function resize() {{
  const rect = canvas.parentElement.getBoundingClientRect();
  DPR = Math.min(window.devicePixelRatio || 1, 2);
  W = Math.max(1, rect.width); H = Math.max(1, rect.height);
  canvas.width = Math.floor(W * DPR); canvas.height = Math.floor(H * DPR);
  scheduleDraw();
}}

function isCardMode() {{
  return !isoSet && ((viewMode === 'ideas' && layoutMode !== 'leiden') || layoutMode === 'timeline');
}}

function getVisibleIndices() {{
  const res = [];
  for (let i = 0; i < NODES.length; i++) if (nodeVisible[i]) res.push(i);
  return res;
}}

function fitView(indices) {{
  const list = (indices && indices.length) ? indices : getVisibleIndices();
  let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
  const padCardX = isCardMode() ? CARD_W * 0.65 : 60;
  const padCardY = isCardMode() ? CARD_H * 0.90 : 60;
  if (list.length) {{
    for (const i of list) {{
      const x = NODES[i][2], y = NODES[i][3];
      if (x - padCardX < x0) x0 = x - padCardX;
      if (x + padCardX > x1) x1 = x + padCardX;
      if (y - padCardY < y0) y0 = y - padCardY;
      if (y + padCardY > y1) y1 = y + padCardY;
    }}
    if (isCardMode() && layoutMode === 'first_principles' && !isoSet) {{
      if (-395 < y0) y0 = -395;
      if (480 > y1) y1 = 480;
    }} else if (layoutMode === 'timeline' && !isoSet) {{
      if (-425 < y0) y0 = -425;
    }}
  }} else {{
    x0 = minX; x1 = maxX; y0 = minY; y1 = maxY;
  }}
  camX = (x0 + x1) / 2; camY = (y0 + y1) / 2;
  camScale = Math.min(W / Math.max(x1 - x0 + 130, 320), H / Math.max(y1 - y0 + 140, 260)) * 0.90;
  updateStatsText(); scheduleDraw();
}}

function yearColor(yrStr) {{
  const y = parseInt(yrStr, 10);
  if (!y) return currentTheme === 'light' ? '#94a3b8' : '#64748b';
  const t = Math.max(0, Math.min(1, (y - 2018) / 8));
  if (t < 0.35) return '#3b82f6';
  if (t < 0.65) return '#10b981';
  if (t < 0.88) return '#f59e0b';
  return '#e11d48';
}}

function getNodeColor(n) {{
  if (colorMode === 'leiden') return (LEIDEN[n[28]] || AXES[n[5]]).color;
  if (colorMode === 'year') return yearColor(n[10]);
  if (colorMode === 'corpus') return CORPUS_COLORS[n[7]] || '#64748b';
  if (colorMode === 'centrality') {{
    if (n[30] >= 25) return '#e11d48';
    if (n[29] >= 25) return '#d97706';
    return THEMES[currentTheme].dimNodeNeutral;
  }}
  return (AXES[n[5]] || AXES[0]).color;
}}

function rebuildVisibility() {{
  visibleCount = 0;
  if (layoutMode === 'timeline' && !isoSet) {{
    nodeVisible.fill(0);
    for (let k = 0; k < MILESTONES.length; k++) {{
      const m = MILESTONES[k], n = NODES[m.nidx];
      if (!n || visibleAxes[n[5]] !== 1) continue;
      if (timelineFilter !== 'all' && m.pillar !== timelineFilter) continue;
      if (corpusFilter !== 'all' && n[7] !== THEME_IDX && n[7] !== Number(corpusFilter)) continue;
      nodeVisible[m.nidx] = 1; visibleCount++;
    }}
  }} else {{
    for (let i = 0; i < NODES.length; i++) {{
      const n = NODES[i], kidx = n[6];
      let ok = visibleAxes[n[5]] === 1;
      if (ok && isoSet !== null) {{
        ok = isoSet.has(i);
      }} else if (ok) {{
        if (coreOnly && (n[31] || 0) < 8 && kidx !== KIND_IDEA) ok = false;
        else if (viewMode === 'ideas' && !coreOnly) ok = (kidx === KIND_IDEA);
        else if (viewMode === 'benchmarks' && !coreOnly) ok = (kidx === KIND_IDEA || kidx === KIND_DATASET);
        else if (viewMode === 'map' && !coreOnly && n[9] === 0) ok = false;
        if (ok && corpusFilter !== 'all' && n[7] !== THEME_IDX) ok = (n[7] === Number(corpusFilter));
      }}
      nodeVisible[i] = ok ? 1 : 0;
      if (ok) visibleCount++;
    }}
  }}
  updateStatsText(); updateFocusBanner(); scheduleDraw();
}}

function applyLayoutCoords(mode) {{
  for (let i = 0; i < NODES.length; i++) {{
    if (mode === 'idea_web') {{
      NODES[i][2] = WEB_XY[i * 2] ?? FLOW_COORDS[i][0];
      NODES[i][3] = WEB_XY[i * 2 + 1] ?? FLOW_COORDS[i][1];
    }} else if (mode === 'leiden') {{
      NODES[i][2] = NODES[i][26]; NODES[i][3] = NODES[i][27];
    }} else {{
      NODES[i][2] = FLOW_COORDS[i][0]; NODES[i][3] = FLOW_COORDS[i][1];
    }}
  }}
  if (mode === 'timeline') {{
    for (let k = 0; k < MILESTONES.length; k++) {{
      const m = MILESTONES[k];
      if (NODES[m.nidx]) {{ NODES[m.nidx][2] = m.tx; NODES[m.nidx][3] = m.ty; }}
    }}
  }}
  rebuildSpatialIndex();
}}

function restoreBaseCoords() {{
  if (!preFocusCoords) return;
  applyLayoutCoords(layoutMode);
  preFocusCoords = null;
}}
function snapshotCoordsOnce() {{ if (preFocusCoords === null) preFocusCoords = true; }}

function neighborScore(i) {{
  const n = NODES[i];
  const hasCode = (n[24] && n[24].length) ? 25 : 0;
  const isLm = n[9] === 1 ? 30 : 0;
  return (n[11] || 0) * 2 + (n[8] || 0) * 5 + hasCode + isLm;
}}

function buildFocusedIso(centerIdx, hops, limit) {{
  const all = new Set([centerIdx]);
  let frontier = [centerIdx];
  for (let h = 0; h < hops; h++) {{
    const next = [];
    for (const u of frontier) {{
      for (let e = ADJ_OFF[u], end = ADJ_OFF[u + 1]; e < end; e++) {{
        const v = ADJ_NBR[e];
        if (!all.has(v)) {{ all.add(v); next.push(v); }}
      }}
    }}
    frontier = next;
  }}
  all.delete(centerIdx);
  const semAll = [], itemAll = [];
  for (const idx of all) {{
    const k = NODES[idx][6];
    if (k === KIND_IDEA || k === KIND_DATASET || k === KIND_SCODE) semAll.push(idx);
    else itemAll.push(idx);
  }}
  semAll.sort((a, b) => neighborScore(b) - neighborScore(a));
  itemAll.sort((a, b) => neighborScore(b) - neighborScore(a));

  const totalCount = all.size;
  const effLimit = (limit === 0 || limit === Infinity) ? totalCount : limit;
  const semKeep = limit === 0 ? semAll : semAll.slice(0, Math.min(semAll.length, Math.max(10, Math.floor(effLimit * 0.35))));
  const rem = Math.max(0, effLimit - semKeep.length);
  const itemKeep = itemAll.slice(0, rem);

  const s = new Set([centerIdx]);
  semKeep.forEach(x => s.add(x));
  itemKeep.forEach(x => s.add(x));
  return {{ set: s, semList: semKeep, itemList: itemKeep, totalCount }};
}}

function applyRadialFocus(centerIdx, semList, itemList) {{
  snapshotCoordsOnce();
  NODES[centerIdx][2] = 0; NODES[centerIdx][3] = 0;
  for (let i = 0; i < semList.length; i++) {{
    const idx = semList[i];
    const ang = (2 * Math.PI * i) / Math.max(semList.length, 1) - Math.PI / 2;
    const r = semList.length > 10 ? (205 + 32 * (i % 2)) : 220;
    NODES[idx][2] = Math.round(r * Math.cos(ang));
    NODES[idx][3] = Math.round(r * Math.sin(ang));
  }}
  const ring2Cnt = Math.min(itemList.length, 28);
  for (let i = 0; i < ring2Cnt; i++) {{
    const idx = itemList[i];
    const ang = (2 * Math.PI * i) / Math.max(ring2Cnt, 1) - Math.PI / 2;
    NODES[idx][2] = Math.round(430 * Math.cos(ang));
    NODES[idx][3] = Math.round(430 * Math.sin(ang));
  }}
  const ring3End = Math.min(itemList.length, ring2Cnt + 44);
  const ring3Cnt = ring3End - ring2Cnt;
  for (let i = ring2Cnt; i < ring3End; i++) {{
    const idx = itemList[i];
    const k = i - ring2Cnt;
    const ang = (2 * Math.PI * k) / Math.max(ring3Cnt, 1) - Math.PI / 2 + 0.08;
    NODES[idx][2] = Math.round(650 * Math.cos(ang));
    NODES[idx][3] = Math.round(650 * Math.sin(ang));
  }}
  for (let i = ring3End; i < itemList.length; i++) {{
    const idx = itemList[i];
    const k = i - ring3End;
    const ang = k * 2.3999632;
    const r = 820 + 28 * Math.sqrt(k + 1);
    NODES[idx][2] = Math.round(r * Math.cos(ang));
    NODES[idx][3] = Math.round(r * Math.sin(ang));
  }}
  rebuildSpatialIndex();
}}

function applyHyperRadialFocus(nodeList) {{
  snapshotCoordsOnce();
  const sems = [], items = [];
  for (const idx of nodeList) {{
    const k = NODES[idx][6];
    if (k === KIND_IDEA || k === KIND_DATASET || k === KIND_SCODE) sems.push(idx);
    else items.push(idx);
  }}
  for (let i = 0; i < sems.length; i++) {{
    const ang = (2 * Math.PI * i) / Math.max(sems.length, 1) - Math.PI / 2;
    NODES[sems[i]][2] = Math.round(210 * Math.cos(ang));
    NODES[sems[i]][3] = Math.round(210 * Math.sin(ang));
  }}
  for (let i = 0; i < items.length; i++) {{
    const ang = (2 * Math.PI * i) / Math.max(items.length, 1) - Math.PI / 2;
    const r = items.length > 26 ? (390 + 60 * (i % 2)) : 410;
    NODES[items[i]][2] = Math.round(r * Math.cos(ang));
    NODES[items[i]][3] = Math.round(r * Math.sin(ang));
  }}
  rebuildSpatialIndex();
}}

function enterNodeFocus(centerIdx, hops = 1) {{
  activeTrailIdx = -1;
  focusCenterIdx = centerIdx;
  focusHyperIdx = -1;
  isolateMode = hops;
  selectedIdx = centerIdx;
  visibleAxes.fill(1);
  const res = buildFocusedIso(centerIdx, hops, focusLimit);
  isoSet = res.set;
  focusTotalNeighbors = res.totalCount;
  focusTitle = NODES[centerIdx][1];
  if (focusRadial) applyRadialFocus(centerIdx, res.semList, res.itemList);
  else restoreBaseCoords();
  document.getElementById('btn-iso').classList.add('active');
  rebuildVisibility();
  fitView(Array.from(isoSet));
  showInspector(centerIdx);
}}

window.focusIdeaBridge = function(linkIdx) {{
  const il = IDEA_LINKS[linkIdx];
  if (!il) return;
  activeTrailIdx = -1;
  const members = [il.s, il.t, ...(il.br || [])];
  visibleAxes.fill(1);
  focusCenterIdx = -1;
  focusHyperIdx = -1;
  isoSet = new Set(members);
  isolateMode = 1;
  focusTotalNeighbors = members.length;
  focusTitle = `${{NODES[il.s][34] || NODES[il.s][1]}} → [${{il.verb}}] → ${{NODES[il.t][34] || NODES[il.t][1]}}`;
  snapshotCoordsOnce();
  NODES[il.s][2] = -320; NODES[il.s][3] = 0;
  NODES[il.t][2] = 320; NODES[il.t][3] = 0;
  const brs = il.br || [];
  brs.forEach((bIdx, k) => {{
    NODES[bIdx][2] = 0;
    NODES[bIdx][3] = Math.round((k - (brs.length - 1) / 2) * 115);
  }});
  rebuildSpatialIndex();
  document.getElementById('btn-iso').classList.add('active');
  selectedIdx = il.s;
  rebuildVisibility(); fitView(members); showInspector(il.s); switchTab('inspector');
}};

window.activateTrail = function(tIdx) {{
  const tr = TRAILS[tIdx];
  if (!tr) return;
  if (isoSet) {{
    isoSet = null; isolateMode = 0; focusCenterIdx = -1; focusHyperIdx = -1;
    document.getElementById('btn-iso').classList.remove('active');
    restoreBaseCoords();
  }}
  activeTrailIdx = tIdx;
  visibleAxes.fill(1);
  viewMode = 'ideas'; syncViewBarButtons();
  selectedIdx = tr.steps[0];
  renderTrailsBar();
  rebuildVisibility();
  fitView(tr.steps);
  showInspector(tr.steps[0]);
}};
window.clearTrail = function() {{
  activeTrailIdx = -1;
  renderTrailsBar();
  updateFocusBanner();
  scheduleDraw();
}};

function updateFocusBanner() {{
  const el = document.getElementById('focus-banner');
  if (!el) return;
  if (!isoSet && activeTrailIdx >= 0 && TRAILS[activeTrailIdx]) {{
    const tr = TRAILS[activeTrailIdx];
    const chain = tr.steps.map((ni, idx) => `<span class="path-link" onclick="selectNode(${{ni}}, false)">${{idx+1}}. ${{esc(NODES[ni][34] || NODES[ni][1])}}</span>`).join(' → ');
    el.innerHTML = `
      <span class="focus-name">Story: ${{esc(tr.label)}}</span>
      <span class="focus-meta">${{chain}}</span>
      <button class="btn outline" onclick="clearTrail()">✕ Exit Story</button>
    `;
    el.classList.add('visible');
    return;
  }}
  if (!isoSet) {{ el.classList.remove('visible'); return; }}
  const shown = Math.max(0, isoSet.size - (focusCenterIdx >= 0 ? 1 : 0));
  const totalTxt = focusCenterIdx >= 0 ? `Showing ${{shown}} of ${{focusTotalNeighbors}} connected nodes` : `${{isoSet.size}} connected bridge nodes`;
  const limBtns = focusCenterIdx >= 0 ? [25, 50, 100, 0].map(v => {{
    const lbl = v === 0 ? 'All' : `Top ${{v}}`;
    const act = focusLimit === v ? 'active' : 'outline';
    return `<button class="btn ${{act}}" onclick="setFocusLimit(${{v}})">${{lbl}}</button>`;
  }}).join('') : '';
  const layLbl = focusRadial ? 'Layout: Radial' : 'Layout: Blueprint';
  el.innerHTML = `
    <span class="focus-name" title="${{esc(focusTitle)}}">${{esc(focusTitle)}}</span>
    <span class="focus-meta">${{totalTxt}}</span>
    ${{limBtns}}
    <button class="btn outline" onclick="toggleFocusRadial()">${{layLbl}}</button>
    <button class="btn outline" onclick="setIsolate(0)">✕ Exit Focus</button>
  `;
  el.classList.add('visible');
}}

window.setFocusLimit = function(lim) {{
  focusLimit = lim;
  if (focusCenterIdx >= 0 && isolateMode > 0) enterNodeFocus(focusCenterIdx, isolateMode);
}};
window.toggleFocusRadial = function() {{
  focusRadial = !focusRadial;
  if (focusCenterIdx >= 0 && isolateMode > 0) enterNodeFocus(focusCenterIdx, isolateMode);
  else if (focusHyperIdx >= 0) {{
    const h = HYPEREDGES[focusHyperIdx];
    if (h) {{
      if (focusRadial) applyHyperRadialFocus(h.nodes);
      else restoreBaseCoords();
      rebuildVisibility(); fitView(h.nodes);
    }}
  }}
}};

function updateStatsText() {{
  const iso = isolateMode ? ` · Focus ${{isolateMode}}-hop` : '';
  document.getElementById('stats-txt').textContent = `Showing ${{visibleCount.toLocaleString()}} / ${{NODES.length.toLocaleString()}} · Zoom ${{camScale.toFixed(2)}}x${{iso}}`;
}}

function drawHex(x, y, r) {{
  ctx.beginPath();
  for (let k = 0; k < 6; k++) {{
    const a = Math.PI / 6 + (k * Math.PI) / 3;
    const px = x + r * Math.cos(a), py = y + r * Math.sin(a);
    if (k === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
  }}
  ctx.closePath();
}}
function drawDiamond(x, y, r) {{
  ctx.beginPath();
  ctx.moveTo(x, y - r); ctx.lineTo(x + r, y); ctx.lineTo(x, y + r); ctx.lineTo(x - r, y);
  ctx.closePath();
}}
function drawTri(x, y, r) {{
  ctx.beginPath();
  ctx.moveTo(x, y - r); ctx.lineTo(x + r * 0.9, y + r * 0.75); ctx.lineTo(x - r * 0.9, y + r * 0.75);
  ctx.closePath();
}}
function roundRectPath(x, y, w, h, r) {{
  if (ctx.roundRect) {{ ctx.beginPath(); ctx.roundRect(x, y, w, h, r); return; }}
  ctx.beginPath();
  ctx.moveTo(x + r, y); ctx.lineTo(x + w - r, y); ctx.quadraticCurveTo(x + w, y, x + w, y + r);
  ctx.lineTo(x + w, y + h - r); ctx.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
  ctx.lineTo(x + r, y + h); ctx.quadraticCurveTo(x, y + h, x, y + h - r);
  ctx.lineTo(x, y + r); ctx.quadraticCurveTo(x, y, x + r, y);
  ctx.closePath();
}}
function worldToScreen(wx, wy) {{
  return [(wx - camX) * camScale + W / 2, (wy - camY) * camScale + H / 2];
}}

function wrapCanvasText(text, maxW, maxLines) {{
  const words = String(text).split(/\\s+/);
  const lines = [];
  let cur = '';
  for (const w of words) {{
    const cand = cur ? (cur + ' ' + w) : w;
    if (ctx.measureText(cand).width <= maxW) cur = cand;
    else {{
      if (cur) lines.push(cur);
      cur = w;
      if (lines.length === maxLines - 1) break;
    }}
  }}
  if (cur && lines.length < maxLines) lines.push(cur);
  if (lines.length === maxLines && words.join(' ') !== lines.join(' ')) {{
    let last = lines[maxLines - 1];
    while (last.length > 4 && ctx.measureText(last + '…').width > maxW) last = last.slice(0, -1);
    lines[maxLines - 1] = last.trimEnd() + '…';
  }}
  return lines;
}}

function drawArrowHead(x1, y1, ang, headLen, col) {{
  if (headLen <= 0) return;
  ctx.beginPath();
  ctx.moveTo(x1, y1);
  ctx.lineTo(x1 - headLen * Math.cos(ang - 0.38), y1 - headLen * Math.sin(ang - 0.38));
  ctx.lineTo(x1 - headLen * Math.cos(ang + 0.38), y1 - headLen * Math.sin(ang + 0.38));
  ctx.closePath();
  ctx.fillStyle = col;
  ctx.fill();
}}

// Corridor-aware cubic Bezier edge router — prevents arrows from cutting across cards
function drawRoutedArc(sIdx, tIdx, col, lw, headLen, laneSlot, isDashed = false) {{
  const sx = NODES[sIdx][2], sy = NODES[sIdx][3];
  const tx = NODES[tIdx][2], ty = NODES[tIdx][3];
  const cardsActive = isCardMode() && layoutMode === 'first_principles';
  const sMeta = BASE_IDEA_BY_NIDX.get(sIdx);
  const tMeta = BASE_IDEA_BY_NIDX.get(tIdx);

  if (!cardsActive || !sMeta || !tMeta) {{
    const dx = tx - sx, dy = ty - sy;
    const sgn = (laneSlot % 2 === 0 ? 1 : -1);
    const mx = (sx + tx) * 0.5 - dy * 0.12 * sgn;
    const my = (sy + ty) * 0.5 + dx * 0.12 * sgn;
    ctx.save();
    if (isDashed) ctx.setLineDash([6 / camScale, 4 / camScale]);
    ctx.beginPath(); ctx.moveTo(sx, sy); ctx.quadraticCurveTo(mx, my, tx, ty);
    ctx.strokeStyle = col; ctx.lineWidth = lw; ctx.stroke();
    ctx.restore();
    drawArrowHead(tx, ty, Math.atan2(ty - my, tx - mx), headLen, col);
    return [(sx + 2 * mx + tx) * 0.25, (sy + 2 * my + ty) * 0.25];
  }}

  const hw = CARD_W * 0.5, hh = CARD_H * 0.5;
  const xOff = ((laneSlot % 5) - 2) * 14;
  let x0, y0, cx1, cy1, cx2, cy2, x1, y1;

  if (sMeta.pillar !== tMeta.pillar) {{
    // Case A: Cross-pillar Biology <-> ML edge cleanly routed through Middle Bridge Corridor (y = 42..158)
    const sIsBio = (sMeta.pillar === 'biology');
    x0 = sx + xOff;
    y0 = sIsBio ? (sy + hh) : (sy - hh);
    x1 = tx + xOff;
    y1 = sIsBio ? (ty - hh) : (ty + hh);
    const corrY = 100 + ((laneSlot % 5) - 2) * 10;
    cx1 = x0; cy1 = corrY;
    cx2 = x1; cy2 = corrY;
  }} else {{
    const dc = tMeta.stageCol - sMeta.stageCol;
    const dr = tMeta.row - sMeta.row;
    if (Math.abs(dc) === 1) {{
      // Case B: Adjacent stage column in same pillar — smooth S-curve across the 92px gutter
      const goRight = dc > 0;
      const yShift = ((laneSlot % 3) - 1) * 10;
      x0 = sx + (goRight ? hw : -hw);
      y0 = sy + yShift;
      x1 = tx + (goRight ? -hw : hw);
      y1 = ty + yShift;
      const midX = (x0 + x1) * 0.5;
      cx1 = midX; cy1 = y0;
      cx2 = midX; cy2 = y1;
    }} else if (dc === 0) {{
      // Case C: Same column & same pillar
      if (Math.abs(dr) === 1) {{
        const goDown = ty > sy;
        x0 = sx + xOff;
        y0 = sy + (goDown ? hh : -hh);
        x1 = tx + xOff;
        y1 = ty + (goDown ? -hh : hh);
        const midY = (y0 + y1) * 0.5;
        cx1 = x0; cy1 = midY; cx2 = x1; cy2 = midY;
      }} else {{
        // Skips middle card in same column: arc cleanly around outer side edge
        const sideX = sx + hw + 22 + Math.abs(laneSlot % 3) * 10;
        x0 = sx + hw; y0 = sy + 10;
        x1 = tx + hw; y1 = ty - 10;
        cx1 = sideX; cy1 = y0; cx2 = sideX; cy2 = y1;
      }}
    }} else {{
      // Case D: Long jump (>= 2 columns) in same pillar: sweep cleanly outside top (Bio) or bottom (ML) track
      const isBio = (sMeta.pillar === 'biology');
      const archY = isBio
        ? (-348 - Math.abs(dc) * 18 - (laneSlot % 3) * 12)
        : (454 + Math.abs(dc) * 18 + (laneSlot % 3) * 12);
      x0 = sx + xOff;
      y0 = isBio ? (sy - hh) : (sy + hh);
      x1 = tx + xOff;
      y1 = isBio ? (ty - hh) : (ty + hh);
      cx1 = x0; cy1 = archY;
      cx2 = x1; cy2 = archY;
    }}
  }}

  ctx.save();
  if (isDashed) ctx.setLineDash([6 / camScale, 4 / camScale]);
  ctx.beginPath();
  ctx.moveTo(x0, y0);
  ctx.bezierCurveTo(cx1, cy1, cx2, cy2, x1, y1);
  ctx.strokeStyle = col;
  ctx.lineWidth = lw;
  ctx.stroke();
  ctx.restore();

  const ang = Math.atan2(y1 - cy2, x1 - cx2);
  drawArrowHead(x1, y1, ang, headLen, col);
  return [
    0.125 * x0 + 0.375 * cx1 + 0.375 * cx2 + 0.125 * x1,
    0.125 * y0 + 0.375 * cy1 + 0.375 * cy2 + 0.125 * y1,
  ];
}}

function drawTimelineLineage(sMs, tMs, col, lw, headLen, laneSlot, isDashed, minBioY, maxMlY) {{
  const sx = sMs.tx, sy = sMs.ty, tx = tMs.tx, ty = tMs.ty;
  const hw = CARD_W * 0.5, hh = CARD_H * 0.5;
  const xOff = ((laneSlot % 5) - 2) * 14;
  let x0, y0, cx1, cy1, cx2, cy2, x1, y1;

  if (sMs.pillar !== tMs.pillar) {{
    const sBio = (sMs.pillar === 'biology');
    x0 = sx + xOff;
    y0 = sBio ? (sy + hh) : (sy - hh);
    x1 = tx + xOff;
    y1 = sBio ? (ty - hh) : (ty + hh);
    const spineY = 48 + ((laneSlot % 5) - 2) * 7;
    cx1 = x0; cy1 = spineY; cx2 = x1; cy2 = spineY;
  }} else {{
    const dc = tMs.eraIdx - sMs.eraIdx;
    const dr = tMs.row - sMs.row;
    if (dc === 1 || dc === -1) {{
      const goRight = dc > 0;
      const yShift = ((laneSlot % 3) - 1) * 10;
      x0 = sx + (goRight ? hw : -hw); y0 = sy + yShift;
      x1 = tx + (goRight ? -hw : hw); y1 = ty + yShift;
      const midX = (x0 + x1) * 0.5;
      cx1 = midX; cy1 = y0; cx2 = midX; cy2 = y1;
    }} else if (dc === 0) {{
      if (Math.abs(dr) === 1) {{
        const goDown = ty > sy;
        x0 = sx + xOff; y0 = sy + (goDown ? hh : -hh);
        x1 = tx + xOff; y1 = ty + (goDown ? -hh : hh);
        const midY = (y0 + y1) * 0.5;
        cx1 = x0; cy1 = midY; cx2 = x1; cy2 = midY;
      }} else {{
        const sideX = sx + hw + 20 + (laneSlot % 3) * 9;
        x0 = sx + hw; y0 = sy + 8; x1 = tx + hw; y1 = ty - 8;
        cx1 = sideX; cy1 = y0; cx2 = sideX; cy2 = y1;
      }}
    }} else {{
      const isBio = (sMs.pillar === 'biology');
      const archY = isBio
        ? (minBioY - 26 - Math.abs(dc) * 12 - (laneSlot % 3) * 10)
        : (maxMlY + 26 + Math.abs(dc) * 12 + (laneSlot % 3) * 10);
      x0 = sx + xOff; y0 = isBio ? (sy - hh) : (sy + hh);
      x1 = tx + xOff; y1 = isBio ? (ty - hh) : (ty + hh);
      cx1 = x0; cy1 = archY; cx2 = x1; cy2 = archY;
    }}
  }}

  ctx.save();
  if (isDashed) ctx.setLineDash([6 / camScale, 4 / camScale]);
  ctx.beginPath();
  ctx.moveTo(x0, y0);
  ctx.bezierCurveTo(cx1, cy1, cx2, cy2, x1, y1);
  ctx.strokeStyle = col;
  ctx.lineWidth = lw;
  ctx.stroke();
  ctx.restore();

  drawArrowHead(x1, y1, Math.atan2(y1 - cy2, x1 - cx2), headLen, col);
  return [
    0.125 * x0 + 0.375 * cx1 + 0.375 * cx2 + 0.125 * x1,
    0.125 * y0 + 0.375 * cy1 + 0.375 * cy2 + 0.125 * y1,
  ];
}}

let rafPending = false;
function scheduleDraw() {{ if (!rafPending) {{ rafPending = true; requestAnimationFrame(draw); }} }}

function draw() {{
  rafPending = false;
  const th = THEMES[currentTheme];
  ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
  ctx.fillStyle = th.bg;
  ctx.fillRect(0, 0, W, H);

  ctx.save();
  ctx.translate(W / 2, H / 2);
  ctx.scale(camScale, camScale);
  ctx.translate(-camX, -camY);

  const halfW = (W / 2) / camScale + 280, halfH = (H / 2) / camScale + 280;
  const vx0 = camX - halfW, vx1 = camX + halfW, vy0 = camY - halfH, vy1 = camY + halfH;

  let tlMinBioY = -390, tlMaxMlY = 580;
  // Stage / Blueprint / Timeline Backdrops
  if (!isoSet && layoutMode === 'first_principles') {{
    const colX = [-640, -320, 0, 320, 640];
    // Top Track (Biology) Stages
    for (let s = 0; s < 5; s++) {{
      const ax = AXES[s];
      roundRectPath(colX[s] - 134, -322, 268, 358, 12);
      ctx.fillStyle = ax.color + th.zoneFillAlpha; ctx.fill();
      ctx.lineWidth = 1.2 / camScale; ctx.strokeStyle = ax.color + th.zoneStrokeAlpha; ctx.stroke();
    }}
    // Bottom Track (Machine Learning) Stages
    for (let s = 0; s < 5; s++) {{
      const ax = AXES[5 + s];
      roundRectPath(colX[s] - 134, 162, 268, 272, 12);
      ctx.fillStyle = ax.color + th.zoneFillAlpha; ctx.fill();
      ctx.lineWidth = 1.2 / camScale; ctx.strokeStyle = ax.color + th.zoneStrokeAlpha; ctx.stroke();
    }}
    // Middle Open Bridge Corridor
    roundRectPath(-774, 58, 1548, 84, 10);
    ctx.fillStyle = th.corridorBg; ctx.fill();
    ctx.save();
    ctx.setLineDash([7 / camScale, 6 / camScale]);
    ctx.strokeStyle = th.corridorBorder;
    ctx.lineWidth = 1.2 / camScale;
    ctx.stroke();
    ctx.restore();
  }} else if (!isoSet && layoutMode === 'timeline') {{
    const eraX = [-1080, -720, -360, 0, 360, 720, 1080];
    let bMin = -180, mMax = 240;
    for (const m of MILESTONES) {{
      if (m.pillar === 'biology') bMin = Math.min(bMin, m.ty - CARD_H * 0.5 - 32);
      else mMax = Math.max(mMax, m.ty + CARD_H * 0.5 + 28);
    }}
    tlMinBioY = bMin; tlMaxMlY = mMax;
    for (let e = 0; e < TL_ERAS.length; e++) {{
      const era = TL_ERAS[e], cxE = eraX[e] ?? (e - 3) * 360;
      const ePast = era.min_y <= timelineYear;
      ctx.globalAlpha = ePast ? 1.0 : 0.32;
      roundRectPath(cxE - 134, tlMinBioY, 268, 12 - tlMinBioY, 12);
      ctx.fillStyle = era.color + th.zoneFillAlpha; ctx.fill();
      ctx.lineWidth = 1.2 / camScale; ctx.strokeStyle = era.color + th.zoneStrokeAlpha; ctx.stroke();

      roundRectPath(cxE - 134, 84, 268, tlMaxMlY - 84, 12);
      ctx.fillStyle = era.color + th.zoneFillAlpha; ctx.fill();
      ctx.lineWidth = 1.2 / camScale; ctx.strokeStyle = era.color + th.zoneStrokeAlpha; ctx.stroke();
    }}
    ctx.globalAlpha = 1.0;
    roundRectPath(-1214, 20, 2428, 56, 10);
    ctx.fillStyle = th.corridorBg; ctx.fill();
    ctx.save();
    ctx.setLineDash([7 / camScale, 6 / camScale]);
    ctx.strokeStyle = th.corridorBorder;
    ctx.lineWidth = 1.2 / camScale;
    ctx.stroke();
    ctx.restore();
  }} else if (!isoSet && layoutMode === 'idea_web') {{
    for (const z of AX_ZONES) {{
      roundRectPath(z.x0, z.y0, z.x1 - z.x0, z.y1 - z.y0, 22);
      ctx.fillStyle = z.color + th.zoneFillAlpha; ctx.fill();
      ctx.lineWidth = 1.5 / camScale; ctx.strokeStyle = z.color + th.zoneStrokeAlpha; ctx.stroke();
    }}
  }} else if (!isoSet && layoutMode === 'leiden') {{
    ctx.lineWidth = 1.4 / camScale;
    for (const dm of LEIDEN) {{
      if (dm.cx + dm.r < vx0 || dm.cx - dm.r > vx1 || dm.cy + dm.r < vy0 || dm.cy - dm.r > vy1) continue;
      ctx.beginPath(); ctx.arc(dm.cx, dm.cy, dm.r, 0, Math.PI * 2);
      ctx.fillStyle = dm.color + th.discFillAlpha; ctx.fill();
      ctx.strokeStyle = dm.color + th.discStrokeAlpha; ctx.stroke();
    }}
  }} else if (isoSet && focusRadial && focusCenterIdx >= 0) {{
    ctx.save();
    ctx.setLineDash([7 / camScale, 7 / camScale]);
    ctx.strokeStyle = th.ringStroke;
    ctx.lineWidth = 1.2 / camScale;
    for (const rr of [220, 430]) {{ ctx.beginPath(); ctx.arc(0, 0, rr, 0, Math.PI * 2); ctx.stroke(); }}
    ctx.restore();
    ctx.fillStyle = th.ringLabel;
    ctx.font = `600 ${{(10.5 / camScale).toFixed(1)}}px -apple-system, sans-serif`;
    ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
    ctx.fillText('Connected Concepts & Benchmarks', 0, -226);
    ctx.fillText('Top Grounded Literature & Code', 0, -436);
  }}

  const focusIdx = hoveredIdx >= 0 ? hoveredIdx : selectedIdx;
  const focusEdgePills = [];
  const egoSet = new Set();
  const trailObj = (activeTrailIdx >= 0 && TRAILS[activeTrailIdx]) ? TRAILS[activeTrailIdx] : null;
  const trailSet = trailObj ? new Set(trailObj.steps) : null;
  const trailStepMap = new Map();
  const trailLinkSet = new Set();
  if (trailObj) {{
    trailObj.steps.forEach((ni, k) => trailStepMap.set(ni, k + 1));
    for (let k = 0; k < trailObj.steps.length - 1; k++) {{
      const u = trailObj.steps[k], v = trailObj.steps[k + 1];
      const li = LINK_BY_PAIR.get(u + ':' + v);
      if (li !== undefined) trailLinkSet.add(li);
    }}
  }}

  const focusIdeaConn = new Set();
  if (focusIdx >= 0 && NODES[focusIdx][6] === KIND_IDEA) {{
    for (const li of IDEA_LINKS_BY_NODE[focusIdx]) focusIdeaConn.add(li);
  }}

  // Concept OR Timeline Connection Drawing
  if (!isDragging && layoutMode === 'timeline' && !isoSet) {{
    const focusMs = focusIdx >= 0 ? MILESTONE_BY_NIDX.get(focusIdx) : null;
    for (let li = 0; li < LINEAGE.length; li++) {{
      const ln = LINEAGE[li];
      const sMs = MILESTONES[ln.sIdx], tMs = MILESTONES[ln.tIdx];
      if (!sMs || !tMs || !nodeVisible[ln.sNidx] || !nodeVisible[ln.tNidx]) continue;
      const isHi = focusMs && (ln.sIdx === focusMs.idx || ln.tIdx === focusMs.idx);
      const isFuture = (sMs.year > timelineYear || tMs.year > timelineYear);
      const isCross = (sMs.pillar !== tMs.pillar);
      let col = th.secArc;
      if (isHi) {{
        egoSet.add(ln.sNidx); egoSet.add(ln.tNidx);
        col = isCross ? th.bridgeHiArc : (focusMs.idx === ln.tIdx ? th.upArc : th.dnArc);
      }} else {{
        col = isCross ? th.bridgeArc : (sMs.pillar === 'biology' ? th.bioArc : th.mlArc);
      }}
      ctx.globalAlpha = isFuture ? 0.14 : (focusMs && !isHi ? 0.25 : 0.92);
      const lw = isHi ? Math.max(2.1, 2.5 / camScale) : Math.max(1.1, 1.4 / camScale);
      const hl = isHi ? 12 / camScale : 8.5 / camScale;
      const [mx, my] = drawTimelineLineage(sMs, tMs, col, lw, hl, li, isCross, tlMinBioY, tlMaxMlY);
      if (isHi && focusEdgePills.length < 10) {{
        const pre = isCross ? '↕ ' : (focusMs.idx === ln.tIdx ? '← ' : '→ ');
        focusEdgePills.push([mx, my, pre + ln.verb]);
      }}
    }}
    ctx.globalAlpha = 1.0;
  }} else if (!isDragging && edgeMode !== 'focus') {{
    if ((edgeMode === 'backbone' || edgeMode === 'all_ideas') && !isoSet) {{
      // Draw idle backbone / concept arrows (or illuminated focus / trail arrows)
      for (let li = 0; li < IDEA_LINKS.length; li++) {{
        const il = IDEA_LINKS[li];
        if (!nodeVisible[il.s] || !nodeVisible[il.t]) continue;
        const isTrailEdge = trailLinkSet.has(li);
        const isHi = focusIdeaConn.has(li);
        if (trailSet) {{
          if (!isTrailEdge && !isHi) continue;
        }} else {{
          if (edgeMode === 'backbone' && il.bb !== 1 && !isHi) continue;
          if (focusIdx >= 0 && NODES[focusIdx][6] === KIND_IDEA && !isHi) continue;
        }}
        const sMeta = BASE_IDEA_BY_NIDX.get(il.s);
        let col = th.secArc, isDashed = (il.cp === 1);
        if (isTrailEdge) {{
          col = th.trailArc; isDashed = false;
        }} else if (isHi) {{
          const isUp = (focusIdx >= 0 && il.t === focusIdx);
          col = il.cp === 1 ? th.bridgeHiArc : (isUp ? th.upArc : th.dnArc);
        }} else {{
          if (il.cp === 1) col = th.bridgeArc;
          else if (sMeta && sMeta.pillar === 'biology') col = th.bioArc;
          else if (sMeta && sMeta.pillar === 'ml') col = th.mlArc;
        }}
        const lw = (isTrailEdge || isHi) ? Math.max(2.0, 2.5 / camScale) : (il.bb === 1 ? Math.max(1.2, 1.5 / camScale) : Math.max(0.8, 1.0 / camScale));
        const hl = (isTrailEdge || isHi) ? 13 / camScale : 9 / camScale;
        const [mx, my] = drawRoutedArc(il.s, il.t, col, lw, hl, li, isDashed);
        if ((isTrailEdge || isHi) && focusEdgePills.length < 12) {{
          const prefix = il.cp === 1 ? '↕ ' : (focusIdx >= 0 && il.t === focusIdx ? '← ' : '→ ');
          focusEdgePills.push([mx, my, `${{prefix}}${{il.verb}} (${{il.sh + il.ci}})`]);
        }}
      }}
      // If active trail has consecutive pair not in IDEA_LINKS, draw synthetic trail arc
      if (trailObj) {{
        for (let k = 0; k < trailObj.steps.length - 1; k++) {{
          const u = trailObj.steps[k], v = trailObj.steps[k + 1];
          if (!LINK_BY_PAIR.has(u + ':' + v)) {{
            const [mx, my] = drawRoutedArc(u, v, th.trailArc, Math.max(2.2, 2.6 / camScale), 13 / camScale, k, false);
            focusEdgePills.push([mx, my, `step ${{k + 1}} → ${{k + 2}}`]);
          }}
        }}
      }}
      if (viewMode === 'benchmarks') {{
        ctx.lineWidth = Math.max(0.6, 0.9 / camScale);
        ctx.strokeStyle = th.edgeData;
        ctx.beginPath();
        for (let i = 0; i < E_COUNT; i++) {{
          const r = EDGE_R[i];
          if (r === REL_RES) {{
            const u = EDGE_U[i], v = EDGE_V[i];
            if (nodeVisible[u] && nodeVisible[v]) {{
              ctx.moveTo(NODES[u][2], NODES[u][3]); ctx.lineTo(NODES[v][2], NODES[v][3]);
            }}
          }}
        }}
        ctx.stroke();
      }}
    }} else if (!(isoSet && focusRadial)) {{
      const pCites = new Path2D(), pPeers = new Path2D(), pCross = new Path2D(), pCode = new Path2D(), pData = new Path2D(), pOther = new Path2D();
      for (let i = 0; i < E_COUNT; i++) {{
        const u = EDGE_U[i], v = EDGE_V[i];
        if (!nodeVisible[u] || !nodeVisible[v]) continue;
        const r = EDGE_R[i];
        if (edgeMode === 'cites' && r !== REL_CITES && r !== REL_CROSS && r !== REL_SHARED_REF) continue;
        const ux = NODES[u][2], uy = NODES[u][3], vx = NODES[v][2], vy = NODES[v][3];
        if ((ux < vx0 && vx < vx0) || (ux > vx1 && vx > vx1) || (uy < vy0 && vy < vy0) || (uy > vy1 && vy > vy1)) continue;
        if (r === REL_CROSS) {{ pCross.moveTo(ux, uy); pCross.lineTo(vx, vy); }}
        else if (r === REL_CITES) {{ pCites.moveTo(ux, uy); pCites.lineTo(vx, vy); }}
        else if (r === REL_SHARED_REF || r === REL_RELATED) {{ pPeers.moveTo(ux, uy); pPeers.lineTo(vx, vy); }}
        else if (r === REL_CODE) {{ pCode.moveTo(ux, uy); pCode.lineTo(vx, vy); }}
        else if (r === REL_DATA || r === REL_RES) {{ pData.moveTo(ux, uy); pData.lineTo(vx, vy); }}
        else if (edgeMode === 'all') {{ pOther.moveTo(ux, uy); pOther.lineTo(vx, vy); }}
      }}
      ctx.lineWidth = Math.max(0.6, 0.9 / camScale);
      if (edgeMode === 'all') {{ ctx.strokeStyle = th.edgeOther; ctx.stroke(pOther); }}
      ctx.strokeStyle = th.edgePeers; ctx.stroke(pPeers);
      ctx.strokeStyle = th.edgeCode; ctx.stroke(pCode);
      ctx.strokeStyle = th.edgeData; ctx.stroke(pData);
      ctx.strokeStyle = th.edgeCites; ctx.stroke(pCites);
      ctx.strokeStyle = th.edgeCross; ctx.lineWidth = Math.max(1.1, 1.4 / camScale); ctx.stroke(pCross);
    }} else if (isoSet && focusRadial) {{
      const pFocus = new Path2D();
      for (let i = 0; i < E_COUNT; i++) {{
        const u = EDGE_U[i], v = EDGE_V[i];
        if (!nodeVisible[u] || !nodeVisible[v]) continue;
        const r = EDGE_R[i];
        if (u === focusCenterIdx || v === focusCenterIdx) {{
          pFocus.moveTo(NODES[u][2], NODES[u][3]); pFocus.lineTo(NODES[v][2], NODES[v][3]);
        }} else if (r === REL_CITES || r === REL_CROSS || r === REL_IDEACONN) {{
          ctx.beginPath(); ctx.moveTo(NODES[u][2], NODES[u][3]); ctx.lineTo(NODES[v][2], NODES[v][3]);
          ctx.strokeStyle = r === REL_CROSS ? th.edgeCross : (r === REL_CITES ? th.edgeCites : th.bioArc);
          ctx.lineWidth = Math.max(0.8, 1.0 / camScale); ctx.stroke();
        }}
      }}
      ctx.strokeStyle = th.edgeOther; ctx.lineWidth = Math.max(0.8, 1.0 / camScale); ctx.stroke(pFocus);
    }}
  }}

  if (focusIdx >= 0 && nodeVisible[focusIdx]) {{
    egoSet.add(focusIdx);
    if (NODES[focusIdx][6] === KIND_IDEA && !isoSet) {{
      for (const li of IDEA_LINKS_BY_NODE[focusIdx]) {{
        const il = IDEA_LINKS[li];
        egoSet.add(il.s); egoSet.add(il.t);
        if (edgeMode === 'focus' || edgeMode === 'all' || edgeMode === 'cites') {{
          const isUp = il.t === focusIdx;
          const col = il.cp === 1 ? th.bridgeHiArc : (isUp ? th.upArc : th.dnArc);
          const [mx, my] = drawRoutedArc(il.s, il.t, col, Math.max(1.8, 2.3 / camScale), 13 / camScale, li, il.cp === 1);
          if (focusEdgePills.length < 12) focusEdgePills.push([mx, my, `${{il.cp===1?'↕ ':(isUp?'← ':'→ ')}}${{il.verb}} (${{il.sh + il.ci}})`]);
        }}
      }}
    }}
    const fx = NODES[focusIdx][2], fy = NODES[focusIdx][3];
    for (let e = ADJ_OFF[focusIdx], end = ADJ_OFF[focusIdx + 1]; e < end; e++) {{
      const nb = ADJ_NBR[e], r = ADJ_REL[e];
      if (!nodeVisible[nb]) continue;
      egoSet.add(nb);
      if (r === REL_IDEACONN) continue;
      const nx = NODES[nb][2], ny = NODES[nb][3];
      ctx.beginPath(); ctx.moveTo(fx, fy); ctx.lineTo(nx, ny);
      ctx.strokeStyle = r === REL_CROSS ? th.egoCross : (r === REL_CITES ? th.egoCites : (r === REL_SHARED_REF || r === REL_RELATED ? th.egoPeers : (r === REL_DATA || r === REL_RES ? th.egoData : th.egoCode)));
      ctx.lineWidth = Math.max(1.4, 2.0 / camScale); ctx.stroke();
      if (focusEdgePills.length < 10) focusEdgePills.push([(fx + nx) / 2, (fy + ny) / 2, REL_LABELS[RELS[r]] || RELS[r]]);
    }}
  }}

  const pathSet = activePath ? new Set(activePath.nodes) : null;
  if (activePath && activePath.nodes.length > 1) {{
    ctx.lineWidth = Math.max(2.6, 3.4 / camScale);
    ctx.strokeStyle = th.pathStroke;
    ctx.beginPath();
    for (let k = 0; k < activePath.nodes.length - 1; k++) {{
      const u = activePath.nodes[k], v = activePath.nodes[k + 1];
      ctx.moveTo(NODES[u][2], NODES[u][3]); ctx.lineTo(NODES[v][2], NODES[v][3]);
      if (focusEdgePills.length < 14) focusEdgePills.push([(NODES[u][2]+NODES[v][2])/2, (NODES[u][3]+NODES[v][3])/2, activePath.rels[k] || 'link']);
    }}
    ctx.stroke();
  }}

  const dimBg = ((focusIdx >= 0 && !(trailSet && trailSet.has(focusIdx) === false && hoveredIdx < 0)) || pathSet !== null || trailSet !== null)
    && !isDragging && !(isoSet && focusIdx === focusCenterIdx);
  const drawCards = isCardMode();

  // Draw Concept Cards OR Compact Nodes
  const fastCardIdxs = (drawCards && !isoSet && (layoutMode === 'timeline' || viewMode === 'ideas'))
    ? (layoutMode === 'timeline' ? MILESTONE_NIDXS : BASE_IDEA_NIDXS)
    : null;
  const nodeLoopLen = fastCardIdxs ? fastCardIdxs.length : NODES.length;
  for (let loopI = 0; loopI < nodeLoopLen; loopI++) {{
    const i = fastCardIdxs ? fastCardIdxs[loopI] : loopI;
    if (!nodeVisible[i]) continue;
    const n = NODES[i], x = n[2], y = n[3], sz = n[4], kidx = n[6];
    const isPath = pathSet !== null && pathSet.has(i);
    const stepNum = trailStepMap.get(i) || 0;
    const isSel = (i === selectedIdx || i === hoveredIdx || isPath || stepNum > 0);
    let isHighlight = false;
    if (trailSet) isHighlight = trailSet.has(i) || i === hoveredIdx || egoSet.has(i);
    else isHighlight = egoSet.has(i) || isPath;

    if (drawCards && layoutMode === 'timeline' && MILESTONE_BY_NIDX.has(i)) {{
      const ms = MILESTONE_BY_NIDX.get(i);
      const x0 = x - CARD_W * 0.5, y0 = y - CARD_H * 0.5;
      if (x0 + CARD_W < vx0 || x0 > vx1 || y0 + CARD_H < vy0 || y0 > vy1) continue;
      const isFuture = ms.year > timelineYear;
      const isBio = ms.pillar === 'biology';
      const eraCol = (TL_ERAS[ms.eraIdx] && TL_ERAS[ms.eraIdx].color) || getNodeColor(n);
      ctx.globalAlpha = isFuture ? 0.16 : (dimBg && !isHighlight ? 0.28 : 1.0);

      roundRectPath(x0, y0, CARD_W, CARD_H, 10);
      ctx.fillStyle = isSel ? th.cardBgSel : th.cardBg; ctx.fill();
      ctx.lineWidth = (isSel ? 2.6 : 1.3) / camScale;
      ctx.strokeStyle = isSel ? eraCol : th.cardBorder;
      ctx.stroke();

      roundRectPath(x0, y0, 6, CARD_H, 4);
      ctx.fillStyle = eraCol; ctx.fill();

      const msBadge = `${{isBio ? 'BIO' : 'ML'}} · ${{ms.year}}`;
      ctx.font = '700 9.5px -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif';
      const bW = ctx.measureText(msBadge).width + 10;
      roundRectPath(x0 + 13, y0 + 7, bW, 15, 4);
      ctx.fillStyle = isBio ? th.cardTagBioBg : th.cardTagMlBg; ctx.fill();
      ctx.fillStyle = isBio ? th.cardTagBioText : th.cardTagMlText;
      ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
      ctx.fillText(msBadge, x0 + 18, y0 + 14.5);

      ctx.font = '600 9px -apple-system, sans-serif';
      ctx.fillStyle = th.cardMeta;
      ctx.textAlign = 'right';
      ctx.fillText(ms.kindTag, x0 + CARD_W - 10, y0 + 14.5);

      ctx.font = '600 12.5px -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif';
      ctx.fillStyle = th.cardTitle;
      ctx.textAlign = 'left'; ctx.textBaseline = 'top';
      const lines = wrapCanvasText(ms.shortTitle || ms.title, CARD_W - 24, 2);
      lines.forEach((ln, li) => ctx.fillText(ln, x0 + 13, y0 + 25 + li * 15.5));

      ctx.font = '500 10.5px -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif';
      ctx.fillStyle = th.cardMeta;
      const pCon = ms.primaryConcept ? ms.primaryConcept.slice(0, 21) : 'Concept';
      const cStr = ms.cites > 0 ? `${{ms.cites.toLocaleString()}} cites` : ms.kindTag;
      ctx.fillText(`${{pCon}} · ${{cStr}}`, x0 + 13, y0 + CARD_H - 17);
      continue;
    }}

    if (drawCards && layoutMode !== 'timeline' && kidx === KIND_IDEA) {{
      const x0 = x - CARD_W * 0.5, y0 = y - CARD_H * 0.5;
      if (x0 + CARD_W < vx0 || x0 > vx1 || y0 + CARD_H < vy0 || y0 > vy1) continue;
      ctx.globalAlpha = dimBg && !isHighlight ? 0.22 : 1.0;
      const col = getNodeColor(n);
      const bMeta = BASE_IDEA_BY_NIDX.get(i);
      const isBio = !bMeta || bMeta.pillar === 'biology';

      roundRectPath(x0, y0, CARD_W, CARD_H, 10);
      ctx.fillStyle = isSel ? th.cardBgSel : th.cardBg; ctx.fill();
      ctx.lineWidth = (isSel ? 2.6 : 1.3) / camScale;
      ctx.strokeStyle = stepNum > 0 ? th.trailArc : (isSel ? col : th.cardBorder);
      ctx.stroke();

      // Left pillar/stage stripe
      roundRectPath(x0, y0, 6, CARD_H, 4);
      ctx.fillStyle = col; ctx.fill();

      // Top micro-badge: BIO · S1 or ML · S3
      const stgLbl = `${{isBio ? 'BIO' : 'ML'}} · S${{(bMeta ? bMeta.stageCol + 1 : 1)}}`;
      ctx.font = '700 9.5px -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif';
      const bW = ctx.measureText(stgLbl).width + 10;
      roundRectPath(x0 + 13, y0 + 7, bW, 15, 4);
      ctx.fillStyle = isBio ? th.cardTagBioBg : th.cardTagMlBg; ctx.fill();
      ctx.fillStyle = isBio ? th.cardTagBioText : th.cardTagMlText;
      ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
      ctx.fillText(stgLbl, x0 + 18, y0 + 14.5);

      // Optional Trail Step Circle Badge in top-right
      if (stepNum > 0) {{
        ctx.beginPath();
        ctx.arc(x0 + CARD_W - 15, y0 + 14.5, 9, 0, Math.PI * 2);
        ctx.fillStyle = th.trailArc; ctx.fill();
        ctx.fillStyle = '#0f172a';
        ctx.font = '800 10.5px -apple-system, sans-serif';
        ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        ctx.fillText(String(stepNum), x0 + CARD_W - 15, y0 + 15);
      }}

      // Card Title + Works/Links Metadata
      const cIdx = CONCEPT_BY_NIDX.get(i);
      const cObj = cIdx !== undefined ? CONCEPTS[cIdx] : null;
      let worksCnt = cObj ? cObj.cnt : n[8];
      let metaStr = '';
      if (timelineYear < 2026) {{
        const yMap = TIMELINE.conceptYears[String(i)] || {{}};
        let cum = 0;
        for (const [ys, cnt] of Object.entries(yMap)) {{ if (Number(ys) <= timelineYear) cum += cnt; }}
        metaStr = `${{cum.toLocaleString()}} dated (≤${{timelineYear}}) · ${{IDEA_LINKS_BY_NODE[i].length}} links`;
        if (cum === 0) ctx.globalAlpha = 0.42;
      }} else {{
        metaStr = `${{worksCnt.toLocaleString()}} works · ${{IDEA_LINKS_BY_NODE[i].length}} links`;
      }}

      ctx.font = '600 13.5px -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif';
      ctx.fillStyle = th.cardTitle;
      ctx.textAlign = 'left'; ctx.textBaseline = 'top';
      const lines = wrapCanvasText(n[1], CARD_W - 26, 2);
      lines.forEach((ln, li) => ctx.fillText(ln, x0 + 13, y0 + 25 + li * 16.5));

      ctx.font = '500 11px -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif';
      ctx.fillStyle = th.cardMeta;
      ctx.fillText(metaStr, x0 + 13, y0 + CARD_H - 18);
      continue;
    }}

    const minPx = kidx === KIND_IDEA ? 9.0 : (kidx === KIND_DATASET ? 5.0 : 0);
    let rDraw = isSel ? sz * 1.28 : (isoSet && focusRadial ? Math.max(sz, 6.2) : sz);
    if (minPx > 0) rDraw = Math.max(rDraw, minPx / camScale);
    if (x + rDraw < vx0 || x - rDraw > vx1 || y + rDraw < vy0 || y - rDraw > vy1) continue;

    ctx.globalAlpha = dimBg && !isHighlight ? 0.22 : 0.96;
    const col = isPath ? th.pathStroke : getNodeColor(n);

    if (kidx === KIND_IDEA) drawHex(x, y, rDraw);
    else if (kidx === KIND_DATASET) drawDiamond(x, y, rDraw * 1.12);
    else if (kidx === KIND_AUTHOR) drawTri(x, y, rDraw * 1.1);
    else if (kidx === KIND_CODE || kidx === KIND_SCODE) {{ ctx.beginPath(); ctx.rect(x - rDraw, y - rDraw, rDraw * 2, rDraw * 2); }}
    else {{ ctx.beginPath(); ctx.arc(x, y, rDraw, 0, Math.PI * 2); }}

    ctx.fillStyle = col; ctx.fill();
    if (isSel) {{ ctx.lineWidth = 2.6 / camScale; ctx.strokeStyle = isPath ? th.pathSelStroke : th.selStroke; ctx.stroke(); }}
    else if (kidx === KIND_IDEA || kidx === KIND_DATASET || currentTheme === 'light') {{
      ctx.lineWidth = (kidx === KIND_IDEA ? 1.8 : 1.1) / camScale; ctx.strokeStyle = th.hubStroke; ctx.stroke();
    }}
  }}
  ctx.globalAlpha = 1.0;
  ctx.restore();

  // --- SCREEN-SPACE NON-OVERLAPPING BANNERS, STAGE HEADERS & LABELS ---
  const placedBoxes = [];
  function tryPlaceBox(bx, by, bw, bh, padX = 5, padY = 3) {{
    if (bx + bw < 4 || bx > W - 4 || by + bh < 4 || by > H - 4) return false;
    const ax0 = bx - padX, ay0 = by - padY, ax1 = bx + bw + padX, ay1 = by + bh + padY;
    for (let j = 0; j < placedBoxes.length; j++) {{
      const b = placedBoxes[j];
      if (ax0 < b[2] && ax1 > b[0] && ay0 < b[3] && ay1 > b[1]) return false;
    }}
    placedBoxes.push([ax0, ay0, ax1, ay1]);
    return true;
  }}

  if (drawCards) {{
    const cardList = (layoutMode === 'timeline') ? MILESTONE_NIDXS : BASE_IDEA_NIDXS;
    for (let k = 0; k < cardList.length; k++) {{
      const i = cardList[k];
      if (!nodeVisible[i]) continue;
      const [sx0, sy0] = worldToScreen(NODES[i][2] - CARD_W * 0.5, NODES[i][3] - CARD_H * 0.5);
      const [sx1, sy1] = worldToScreen(NODES[i][2] + CARD_W * 0.5, NODES[i][3] + CARD_H * 0.5);
      placedBoxes.push([sx0 - 4, sy0 - 4, sx1 + 4, sy1 + 4]);
    }}
  }}

  // 1. Two-Track Headers + Bridge Corridor Label
  if (!isoSet && layoutMode === 'first_principles') {{
    const colX = [-640, -320, 0, 320, 640];
    // Top & Bottom Pillar Track Banners
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    const banners = [
      [0, -372, 'BASICS OF BIOLOGY — HOW LIFE ENCODES & EXECUTES INFORMATION', th.bannerBioText, '#10b981'],
      [0, 464, 'BASICS OF MACHINE LEARNING — HOW AI CLEANS, MODELS & ACTS ON DATA', th.bannerMlText, '#8b5cf6'],
      [0, 100, '↕  BIOLOGY ↔ MACHINE LEARNING BRIDGE CORRIDOR  ↕', th.corridorText, '#38bdf8'],
    ];
    for (const [bxW, byW, txt, txtCol, brCol] of banners) {{
      const [sx, sy] = worldToScreen(bxW, byW);
      ctx.font = '800 11.5px -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif';
      const tw = ctx.measureText(txt).width + 18, thH = 22;
      const bx = sx - tw / 2, by = sy - thH / 2;
      if (tryPlaceBox(bx, by, tw, thH, 4, 3)) {{
        roundRectPath(bx, by, tw, thH, 6);
        ctx.fillStyle = th.clusterPillBg; ctx.fill();
        ctx.lineWidth = 1.2; ctx.strokeStyle = brCol + '88'; ctx.stroke();
        ctx.fillStyle = txtCol; ctx.fillText(txt, sx, sy + 0.5);
      }}
    }}

    // 10 Stage Column Headers (5 Biology top, 5 ML bottom) + directional chevrons
    ctx.font = '700 10.5px -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif';
    for (let s = 0; s < 5; s++) {{
      for (const [axIdx, hyW] of [[s, -304], [5 + s, 180]]) {{
        const ax = AXES[axIdx];
        const [sx, sy] = worldToScreen(colX[s], hyW);
        const txt = ax.short.toUpperCase();
        const tw = ctx.measureText(txt).width + 12, thH = 19;
        const bx = sx - tw / 2, by = sy - thH / 2;
        if (tryPlaceBox(bx, by, tw, thH, 3, 2)) {{
          roundRectPath(bx, by, tw, thH, 5);
          ctx.fillStyle = th.clusterPillBg; ctx.fill();
          ctx.lineWidth = 1.1; ctx.strokeStyle = ax.color + '88'; ctx.stroke();
          ctx.fillStyle = ax.color; ctx.fillText(txt, sx, sy + 0.5);
        }}
      }}
      if (s < 4) {{
        for (const [hyW, chCol] of [[-304, th.bannerBioText], [180, th.bannerMlText]]) {{
          const [cxS, cyS] = worldToScreen((colX[s] + colX[s + 1]) * 0.5, hyW);
          ctx.fillStyle = chCol;
          ctx.fillText('──▶', cxS, cyS + 0.5);
        }}
      }}
    }}
  }} else if (!isoSet && layoutMode === 'timeline') {{
    const eraX = [-1080, -720, -360, 0, 360, 720, 1080];
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    const yrTag = timelineYear < 2026 ? `1981 → ${{timelineYear}}` : '1981 → 2026';
    const tlBanners = [
      [0, tlMinBioY - 38, 'PILLAR I · BASICS OF BIOLOGY — HISTORICAL DISCOVERIES & LANDMARKS', th.bannerBioText, '#10b981'],
      [0, 48, `CHRONOLOGY OF DISCOVERIES & INVENTIONS (${{yrTag}}) · 7 ERAS · ${{MILESTONES.length}} LANDMARKS`, th.corridorText, '#38bdf8'],
      [0, tlMaxMlY + 26, 'PILLAR II · BASICS OF MACHINE LEARNING — ARCHITECTURES & ALGORITHMS', th.bannerMlText, '#8b5cf6'],
    ];
    for (const [wx, wy, txt, txtCol, brCol] of tlBanners) {{
      const [sx, sy] = worldToScreen(wx, wy);
      ctx.font = '800 11px -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif';
      const tw = ctx.measureText(txt).width + 18, thH = 22;
      const bx = sx - tw / 2, by = sy - thH / 2;
      if (tryPlaceBox(bx, by, tw, thH, 4, 3)) {{
        roundRectPath(bx, by, tw, thH, 6);
        ctx.fillStyle = th.clusterPillBg; ctx.fill();
        ctx.lineWidth = 1.2; ctx.strokeStyle = brCol + '88'; ctx.stroke();
        ctx.fillStyle = txtCol; ctx.fillText(txt, sx, sy + 0.5);
      }}
    }}
    ctx.font = '700 10.5px -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif';
    for (let e = 0; e < TL_ERAS.length; e++) {{
      const era = TL_ERAS[e], cxE = eraX[e] ?? (e - 3) * 360;
      const [sx, sy] = worldToScreen(cxE, tlMinBioY - 12);
      const txt = `${{era.label}} (${{era.span}})`;
      const tw = ctx.measureText(txt).width + 12, thH = 19;
      const bx = sx - tw / 2, by = sy - thH / 2;
      if (tryPlaceBox(bx, by, tw, thH, 3, 2)) {{
        roundRectPath(bx, by, tw, thH, 5);
        ctx.fillStyle = th.clusterPillBg; ctx.fill();
        ctx.lineWidth = 1.1; ctx.strokeStyle = era.color + '88'; ctx.stroke();
        ctx.fillStyle = era.color; ctx.fillText(txt, sx, sy + 0.5);
      }}
    }}
  }} else if (!isoSet && layoutMode === 'idea_web') {{
    ctx.font = '700 11.5px -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif';
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    for (const z of AX_ZONES) {{
      const [sx, sy] = worldToScreen(z.cx, z.y0 + 18);
      const txt = z.short;
      const tw = ctx.measureText(txt).width + 16, thH = 22;
      const bx = sx - tw / 2, by = sy - thH / 2;
      if (tryPlaceBox(bx, by, tw, thH, 4, 3)) {{
        roundRectPath(bx, by, tw, thH, 5);
        ctx.fillStyle = th.clusterPillBg; ctx.fill();
        ctx.lineWidth = 1.1; ctx.strokeStyle = z.color + '88'; ctx.stroke();
        ctx.fillStyle = z.color; ctx.fillText(txt, sx, sy + 0.5);
      }}
    }}
  }} else if (!isoSet && layoutMode === 'leiden') {{
    ctx.font = '700 12px -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif';
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    for (const dm of LEIDEN.slice().sort((a, b) => b.total - a.total)) {{
      const [sx, sy] = worldToScreen(dm.cx, dm.cy - dm.r - 12 / camScale);
      const txt = `${{dm.label}} (${{dm.total}})`;
      const tw = ctx.measureText(txt).width + 14, thH = 20;
      const bx = sx - tw / 2, by = sy - thH / 2;
      if (tryPlaceBox(bx, by, tw, thH, 4, 3)) {{
        roundRectPath(bx, by, tw, thH, 5);
        ctx.fillStyle = th.clusterPillBg; ctx.fill();
        ctx.lineWidth = 1; ctx.strokeStyle = dm.color + '88'; ctx.stroke();
        ctx.fillStyle = dm.color; ctx.fillText(txt, sx, sy + 0.5);
      }}
    }}
  }}

  // 2. Active Edge Verb Pills (hovered/selected concept or active trail)
  if (focusEdgePills.length && (camScale > 0.16 || isoSet)) {{
    ctx.font = '700 10px -apple-system, sans-serif';
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    let epDrawn = 0;
    for (const [px, py, txt] of focusEdgePills) {{
      if (epDrawn >= 10) break;
      const [sx, sy] = worldToScreen(px, py);
      const tw = ctx.measureText(txt).width + 10, thH = 16;
      const bx = sx - tw / 2, by = sy - thH / 2;
      if (tryPlaceBox(bx, by, tw, thH, 4, 3)) {{
        epDrawn++;
        roundRectPath(bx, by, tw, thH, 4);
        ctx.fillStyle = th.edgePillBg; ctx.fill();
        ctx.lineWidth = 0.8; ctx.strokeStyle = th.pillBorder; ctx.stroke();
        ctx.fillStyle = th.edgePillText; ctx.fillText(txt, sx, sy + 0.5);
      }}
    }}
  }}

  // 3. Node Labels (non-card nodes / Leiden / Radial Focus)
  const cand = [];
  for (let i = 0; i < NODES.length; i++) {{
    if (!nodeVisible[i]) continue;
    const n = NODES[i], kidx = n[6];
    if (drawCards && (layoutMode === 'timeline' ? MILESTONE_BY_NIDX.has(i) : kidx === KIND_IDEA)) continue;
    const isFocus = (i === selectedIdx || i === hoveredIdx || i === focusCenterIdx);
    const isPath = pathSet !== null && pathSet.has(i);
    const isIdea = (kidx === KIND_IDEA);
    const isData = (kidx === KIND_DATASET);
    const isEgo = egoSet.has(i);

    if (labelMode === 'selected' && !isFocus && !isPath) continue;
    if (labelMode === 'hubs' && !isFocus && !isPath && !isIdea) continue;
    if (labelMode === 'smart') {{
      const allow = isFocus || isPath || isIdea || (isData && (viewMode === 'benchmarks' || camScale > 0.40 || isEgo)) || (isoSet && isEgo) || (n[9] === 1 && camScale > 0.48) || (camScale > 1.0);
      if (!allow) continue;
    }}

    const [sx, sy] = worldToScreen(n[2], n[3]);
    if (sx < -60 || sx > W + 60 || sy < -30 || sy > H + 30) continue;

    let prio = (n[11] || 0) * 2 + (n[8] || 0);
    if (isFocus) prio += 200000;
    else if (isPath) prio += 100000;
    else if (isIdea) prio += 50000;
    else if (isData) prio += 10000;
    else if (isEgo) prio += 3000;
    else if (n[9] === 1) prio += 500;
    cand.push([prio, i, sx, sy, isFocus || isPath, isIdea || isData]);
  }}
  cand.sort((a, b) => b[0] - a[0]);

  const maxLabels = isoSet ? 48 : 65;
  let lblDrawn = 0;
  ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  for (let k = 0; k < cand.length && lblDrawn < maxLabels; k++) {{
    const [, idx, sx, sy, isHi] = cand[k];
    const n = NODES[idx], kidx = n[6];
    const useShort = (kidx === KIND_IDEA && !isHi && camScale < 0.55);
    const rawLbl = useShort ? (n[34] || n[1]) : n[1];
    const maxCh = isHi ? 48 : (kidx === KIND_IDEA ? 34 : 30);
    const lbl = rawLbl.length > maxCh ? rawLbl.slice(0, maxCh - 1) + '…' : rawLbl;
    ctx.font = (isHi || kidx === KIND_IDEA)
      ? '600 12px -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif'
      : '500 11px -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif';
    const tw = ctx.measureText(lbl).width + 12;
    const thH = (isHi || kidx === KIND_IDEA) ? 20 : 18;
    const rPx = Math.max(kidx === KIND_IDEA ? 11 : 5, n[4] * camScale);
    const bx = sx + rPx + 5, by = sy - thH / 2;
    if (tryPlaceBox(bx, by, tw, thH, 4, 3)) {{
      lblDrawn++;
      roundRectPath(bx, by, tw, thH, 4);
      ctx.fillStyle = isHi ? th.pillBgFocus : th.pillBg; ctx.fill();
      ctx.lineWidth = isHi ? 1.5 : 0.9;
      ctx.strokeStyle = isHi ? getNodeColor(n) : th.pillBorder; ctx.stroke();
      ctx.fillStyle = isHi ? th.pillTextFocus : th.pillText;
      ctx.fillText(lbl, bx + 6, by + thH / 2 + 0.5);
    }}
  }}
}}

function screenToWorld(sx, sy) {{ return [(sx - W / 2) / camScale + camX, (sy - H / 2) / camScale + camY]; }}
function hitTest(sx, sy) {{
  const [wx, wy] = screenToWorld(sx, sy);
  if (isCardMode()) {{
    const hw = CARD_W * 0.5, hh = CARD_H * 0.5;
    const cardList = (layoutMode === 'timeline') ? MILESTONE_NIDXS : BASE_IDEA_NIDXS;
    for (let k = 0; k < cardList.length; k++) {{
      const i = cardList[k];
      if (!nodeVisible[i]) continue;
      if (Math.abs(wx - NODES[i][2]) <= hw && Math.abs(wy - NODES[i][3]) <= hh) return i;
    }}
  }}
  const gx = Math.floor(wx / CELL), gy = Math.floor(wy / CELL), pad = 8 / camScale;
  const cr = Math.max(1, Math.min(3, Math.ceil((18 / Math.max(camScale, 0.03)) / CELL)));
  let best = -1, bestD2 = Infinity;
  for (let dx = -cr; dx <= cr; dx++) {{
    for (let dy = -cr; dy <= cr; dy++) {{
      const bucket = GRID.get(gridKey(gx + dx, gy + dy));
      if (!bucket) continue;
      for (const idx of bucket) {{
        if (!nodeVisible[idx]) continue;
        const n = NODES[idx], rx = n[2] - wx, ry = n[3] - wy, d2 = rx * rx + ry * ry;
        const r = Math.max(n[4], (n[6] === KIND_IDEA ? 10 : 5) / camScale) + pad;
        if (d2 <= r * r && d2 < bestD2) {{ bestD2 = d2; best = idx; }}
      }}
    }}
  }}
  return best;
}}

let dragStart = null, movedDist = 0;
canvas.addEventListener('mousedown', e => {{
  dragStart = {{ x: e.clientX, y: e.clientY, cx: camX, cy: camY }}; movedDist = 0; isDragging = true;
  canvas.classList.add('dragging');
}});
window.addEventListener('mousemove', e => {{
  const rect = canvas.getBoundingClientRect(), sx = e.clientX - rect.left, sy = e.clientY - rect.top;
  if (dragStart) {{
    const dx = e.clientX - dragStart.x, dy = e.clientY - dragStart.y;
    movedDist = Math.hypot(dx, dy); camX = dragStart.cx - dx / camScale; camY = dragStart.cy - dy / camScale;
    scheduleDraw(); return;
  }}
  if (sx >= 0 && sy >= 0 && sx <= W && sy <= H) {{
    const hit = hitTest(sx, sy);
    if (hit !== hoveredIdx) {{ hoveredIdx = hit; canvas.style.cursor = hit >= 0 ? 'pointer' : 'grab'; scheduleDraw(); }}
    const tip = document.getElementById('tooltip');
    if (hit >= 0) {{
      const n = NODES[hit], ax = AXES[n[5]] || AXES[0], cObj = CORPORA[n[7]] || {{ name: 'Concept' }};
      const bMeta = BASE_IDEA_BY_NIDX.get(hit);
      const msMeta = MILESTONE_BY_NIDX.get(hit);
      const pilTag = bMeta ? (bMeta.pillar === 'biology' ? 'Basics of Biology' : 'Basics of Machine Learning') + ' · ' : (msMeta ? `Era: ${{(TL_ERAS[msMeta.eraIdx]||{{}}).label || ''}} (${{msMeta.year}}) · ` : '');
      const sumTxt = msMeta && layoutMode === 'timeline' ? (msMeta.impact || msMeta.quote || n[22]) : n[22];
      tip.innerHTML = `<b>${{esc(n[1])}}</b><br><span class="tip-meta">${{esc(pilTag)}}${{esc(ax.short)}} · ${{esc(KINDS[n[6]])}} · ${{esc(cObj.name)}}${{n[10]?' · '+n[10]:''}}${{n[11]?' · '+n[11]+' cites':''}}</span>` +
        (sumTxt ? `<div class="tip-sum">${{esc(sumTxt.slice(0, 160))}}${{sumTxt.length>160?'…':''}}</div>` : '');
      tip.style.left = Math.min(sx + 14, W - 390) + 'px'; tip.style.top = Math.min(sy + 14, H - 120) + 'px';
      tip.style.display = 'block';
    }} else tip.style.display = 'none';
  }}
}});
window.addEventListener('mouseup', e => {{
  if (dragStart) {{
    const wasClick = movedDist < 4; dragStart = null; isDragging = false; canvas.classList.remove('dragging');
    if (wasClick) {{
      const rect = canvas.getBoundingClientRect();
      const hit = hitTest(e.clientX - rect.left, e.clientY - rect.top);
      if (hit >= 0) selectNode(hit, false);
      else {{ selectedIdx = -1; scheduleDraw(); }}
    }} else scheduleDraw();
  }}
}});
canvas.addEventListener('wheel', e => {{
  e.preventDefault();
  const rect = canvas.getBoundingClientRect(), sx = e.clientX - rect.left, sy = e.clientY - rect.top;
  const [wx, wy] = screenToWorld(sx, sy);
  camScale = Math.max(0.03, Math.min(10, camScale * (e.deltaY < 0 ? 1.18 : 1 / 1.18)));
  camX = wx - (sx - W / 2) / camScale; camY = wy - (sy - H / 2) / camScale;
  updateStatsText(); scheduleDraw();
}}, {{ passive: false }});

function findShortestPath(srcIdx, dstIdx) {{
  if (srcIdx === dstIdx) return {{ nodes: [srcIdx], rels: [] }};
  BFS_PREV.fill(-1);
  BFS_PREV[srcIdx] = srcIdx;
  let head = 0, tail = 0, found = false;
  BFS_Q[tail++] = srcIdx;
  while (head < tail && !found) {{
    const u = BFS_Q[head++];
    for (let e = ADJ_OFF[u], end = ADJ_OFF[u + 1]; e < end; e++) {{
      const v = ADJ_NBR[e];
      if (BFS_PREV[v] !== -1) continue;
      BFS_PREV[v] = u;
      BFS_REL[v] = ADJ_REL[e];
      if (v === dstIdx) {{ found = true; break; }}
      BFS_Q[tail++] = v;
    }}
  }}
  if (!found) return null;
  const pNodes = [], pRels = [];
  let cur = dstIdx;
  while (cur !== srcIdx) {{
    pNodes.push(cur);
    const rName = RELS[BFS_REL[cur]];
    pRels.push(REL_LABELS[rName] || rName);
    cur = BFS_PREV[cur];
  }}
  pNodes.push(srcIdx); pNodes.reverse(); pRels.reverse();
  return {{ nodes: pNodes, rels: pRels }};
}}

function syncViewBarButtons() {{
  document.querySelectorAll('#view-bar .btn').forEach(b => b.classList.toggle('active', b.dataset.view === viewMode));
}}

function selectNode(idx, panTo = true) {{
  if (pathPickSource >= 0 && idx !== pathPickSource) {{
    const src = pathPickSource;
    pathPickSource = -1;
    activePath = findShortestPath(src, idx);
    if (activePath) {{
      activePath.nodes.forEach(ni => visibleAxes[NODES[ni][5]] = 1);
      if (isoSet) {{ isoSet = null; isolateMode = 0; focusCenterIdx = -1; focusHyperIdx = -1; restoreBaseCoords(); document.getElementById('btn-iso').classList.remove('active'); }}
      viewMode = 'full'; syncViewBarButtons();
      selectedIdx = idx;
      rebuildVisibility(); fitView(activePath.nodes); showInspector(idx); switchTab('inspector');
      return;
    }}
  }}
  selectedIdx = idx;
  if (isoSet && isoSet.has(idx)) {{
    showInspector(idx); switchTab('inspector'); scheduleDraw();
    return;
  }}
  if (isoSet && !isoSet.has(idx)) {{
    if (isolateMode > 0) {{ enterNodeFocus(idx, isolateMode); switchTab('inspector'); return; }}
    isoSet = null; focusCenterIdx = -1; focusHyperIdx = -1; restoreBaseCoords(); document.getElementById('btn-iso').classList.remove('active');
  }}
  if (!visibleAxes[NODES[idx][5]]) visibleAxes[NODES[idx][5]] = 1;
  if (layoutMode === 'timeline' && !MILESTONE_BY_NIDX.has(idx)) {{
    layoutMode = 'first_principles';
    applyLayoutCoords('first_principles');
    const lm = document.getElementById('layout-mode'); if (lm) lm.value = 'first_principles';
    document.getElementById('btn-timeline')?.classList.remove('active');
  }}
  const kidx = NODES[idx][6];
  if (viewMode === 'ideas' && kidx !== KIND_IDEA) {{
    viewMode = (kidx === KIND_DATASET) ? 'benchmarks' : (NODES[idx][9] === 1 ? 'map' : 'full');
    syncViewBarButtons();
  }} else if (viewMode === 'benchmarks' && kidx !== KIND_IDEA && kidx !== KIND_DATASET) {{
    viewMode = NODES[idx][9] === 1 ? 'map' : 'full';
    syncViewBarButtons();
  }} else if (viewMode === 'map' && NODES[idx][9] === 0) {{
    viewMode = 'full'; syncViewBarButtons();
  }}
  if (panTo) {{ camX = NODES[idx][2]; camY = NODES[idx][3]; if (camScale < 0.55) camScale = 0.62; }}
  rebuildVisibility(); showInspector(idx); switchTab('inspector');
  renderIdeasList(document.getElementById('idea-filter')?.value || '');
}}

function copyText(txt, btn) {{
  navigator.clipboard?.writeText(txt).then(() => {{
    const old = btn.textContent; btn.textContent = 'Copied!';
    setTimeout(() => btn.textContent = old, 1200);
  }});
}}
window.copyRepro = function(idx, btn) {{ copyText(NODES[idx][23] || '', btn); }};
window.copyCitation = function(idx, btn) {{
  const n = NODES[idx];
  if (!n) return;
  const q = getNodeQuote(n) || n[22] || n[1] || '';
  const who = [n[13], n[10]].filter(Boolean).join(', ');
  const loc = getBestUrl(n) || n[19] || '';
  const citeTxt = `"${{q}}" — ${{n[1] || ''}}${{who ? ' (' + who + ')' : ''}}.${{loc ? ' ' + loc : ''}}`;
  copyText(citeTxt, btn);
}};

function deriveDoiUrl(doi, fallback) {{
  if (!doi) return fallback || '';
  if (doi.startsWith('10.')) return 'https://doi.org/' + doi;
  if (doi.toLowerCase().startsWith('arxiv:')) return 'https://arxiv.org/abs/' + doi.split(':', 2)[1];
  return fallback || '';
}}

function showIdeaInspector(idx) {{
  const cIdx = CONCEPT_BY_NIDX.get(idx);
  const c = cIdx !== undefined ? CONCEPTS[cIdx] : null;
  const bMeta = BASE_IDEA_BY_NIDX.get(idx);
  const n = NODES[idx], ax = AXES[n[5]] || AXES[0];
  const pilName = (bMeta && bMeta.pillar === 'ml') ? 'Basics of Machine Learning' : 'Basics of Biology';
  const linksForNode = IDEA_LINKS_BY_NODE[idx].map(li => [li, IDEA_LINKS[li]]);
  const bridgeConns = linksForNode.filter(([, l]) => l.cp === 1).sort((a, b) => (b[1].sh + b[1].ci) - (a[1].sh + a[1].ci));
  const upConns = linksForNode.filter(([, l]) => l.cp !== 1 && l.t === idx).sort((a, b) => (b[1].sh + b[1].ci) - (a[1].sh + a[1].ci));
  const dnConns = linksForNode.filter(([, l]) => l.cp !== 1 && l.s === idx).sort((a, b) => (b[1].sh + b[1].ci) - (a[1].sh + a[1].ci));

  const renderConn = (li, il, isUp, isBridge = false) => {{
    const other = (il.t === idx) ? il.s : il.t;
    const oAx = AXES[NODES[other][5]] || AXES[0];
    const arrowTag = isBridge ? '↕ ' + esc(il.verb) : (isUp ? '← ' + esc(il.verb) : '→ ' + esc(il.verb));
    return `<div class="conn-card" style="border-left-color:${{oAx.color}}">
      <div class="conn-head">
        <span class="conn-verb">${{arrowTag}}</span>
        <span class="conn-target" onclick="selectNode(${{other}}, true)">${{esc(NODES[other][1])}}</span>
      </div>
      <div class="conn-rat">${{esc(il.rat)}}</div>
      <div class="conn-foot">
        <span><b>${{il.sh}}</b> co-addressed · <b>${{il.ci}}</b> cross-cites</span>
        ${{(il.br && il.br.length) ? `<button class="btn outline" style="margin-left:auto;padding:1px 6px;font-size:10px" onclick="focusIdeaBridge(${{li}})">Show ${{il.br.length}} Bridges</button>` : ''}}
      </div>
    </div>`;
  }};

  const folderHtml = c ? (c.folders || []).map(([f, cnt]) => `<span class="badge b-low">${{esc(f)}}: ${{cnt}}</span>`).join(' ') : '';
  const dsArr = [];
  for (let e = ADJ_OFF[idx], end = ADJ_OFF[idx + 1]; e < end; e++) {{
    const nb = ADJ_NBR[e];
    if (NODES[nb][6] === KIND_DATASET) dsArr.push(`<span class="badge b-cyan" style="margin:2px 3px 2px 0" onclick="selectNode(${{nb}}, true)">◆ ${{esc(NODES[nb][1])}}</span>`);
  }}
  const dsNeighbors = dsArr.join('');
  const itemsHtml = c ? (c.top || []).map(ni => {{
    const nn = NODES[ni];
    const u = nn[15] || deriveDoiUrl(nn[14], '');
    return `<div class="neighbor-link" style="border-left-color:${{(AXES[nn[5]]||AXES[0]).color}}" onclick="selectNode(${{ni}}, true)">
      <span class="neighbor-name">${{esc(nn[1])}}</span>
      <span class="neighbor-tag">${{nn[10] || ''}} · ${{nn[11] || 0}} cites · ${{u ? 'link' : 'local'}}</span>
    </div>`;
  }}).join('') : '';

  const quotesHtml = (c && c.quotes && c.quotes.length) ? `<div class="nb-group-title">Verbatim Evidence &amp; Sources (${{c.quotes.length}})</div>` + c.quotes.map(q => `
    <div class="conn-card" style="border-left-color:#22d3ee">
      <div style="font-style:italic;color:var(--text);font-size:11.5px;line-height:1.42;margin-bottom:4px">&ldquo;${{esc(q.quote)}}&rdquo;</div>
      <div class="conn-head" style="margin-bottom:0">
        <span class="conn-target" onclick="selectNode(${{q.nidx}}, true)">${{esc(q.title)}}</span>
        <span class="badge b-low">${{esc(q.src)}}</span>
      </div>
      <div class="conn-foot" style="margin-top:3px">
        <span>${{[q.authors, q.year].filter(Boolean).map(esc).join(', ') || 'Source'}}</span>
        ${{q.url ? `<a class="chip primary" style="margin-left:auto;padding:1px 6px;font-size:10px" href="${{esc(q.url)}}" target="_blank">Source / DOI ↗</a>` : ''}}
      </div>
    </div>
  `).join('') : '';

  document.getElementById('pane-inspector').innerHTML = `
    <div class="ins-title">${{esc(n[1])}}</div>
    <div style="display:flex;flex-wrap:wrap;gap:5px;align-items:center;margin-bottom:6px">
      <span class="badge b-cyan">${{esc(pilName)}}</span>
      <span class="badge" style="${{badgeTint(ax.color)}}">${{esc(ax.short)}}</span>
      <span class="badge b-low"><b>${{c ? c.cnt : n[8]}}</b> grounded works</span>
    </div>
    ${{c && c.problem ? `<div class="box" style="border-left:3px solid #f59e0b"><h4>What Problem It Addresses</h4>${{esc(c.problem)}}</div>` : ''}}
    ${{c && c.mechanism ? `<div class="box" style="border-left:3px solid #10b981"><h4>First-Principles Mechanism</h4>${{esc(c.mechanism)}}</div>` : ''}}
    ${{folderHtml ? `<div class="box"><h4>Top Source Folders</h4><div style="display:flex;flex-wrap:wrap;gap:4px">${{folderHtml}}</div></div>` : ''}}
    ${{dsNeighbors ? `<div class="box"><h4>Canonical Benchmarks &amp; Atlases</h4><div style="display:flex;flex-wrap:wrap">${{dsNeighbors}}</div></div>` : ''}}
    <div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:9px">
      <button class="btn green outline ${{isolateMode===1?'active':''}}" onclick="setIsolate(1)">Explore Papers (Radial Focus)</button>
      ${{isolateMode ? `<button class="btn outline" onclick="setIsolate(0)">Exit Focus</button>` : ''}}
    </div>
    ${{quotesHtml}}
    ${{bridgeConns.length ? `<div class="nb-group-title">Biology ↔ Machine Learning Bridges (${{bridgeConns.length}})</div>${{bridgeConns.map(([li, il]) => renderConn(li, il, false, true)).join('')}}` : ''}}
    ${{dnConns.length ? `<div class="nb-group-title">Downstream Pipeline &amp; Effects (${{dnConns.length}})</div>${{dnConns.map(([li, il]) => renderConn(li, il, false, false)).join('')}}` : ''}}
    ${{upConns.length ? `<div class="nb-group-title">Upstream Inputs &amp; Dependencies (${{upConns.length}})</div>${{upConns.map(([li, il]) => renderConn(li, il, true, false)).join('')}}` : ''}}
    ${{itemsHtml ? `<div class="nb-group-title">Top Grounded Literature &amp; Code (${{c.top.length}})</div>${{itemsHtml}}` : ''}}
  `;
}}

function showInspector(idx) {{
  const n = NODES[idx];
  if (n[6] === KIND_IDEA) {{ showIdeaInspector(idx); return; }}
  const ax = AXES[n[5]] || AXES[0], kind = KINDS[n[6]], cObj = CORPORA[n[7]] || {{ name: 'Benchmark', color: '#10b981' }};
  const corpusBadge = `<span class="badge" style="${{badgeTint(cObj.color)}}">${{esc(cObj.name)}}</span>`;
  const repro = REPROS[n[20]] || '';
  const reproCls = repro === 'high_code_and_data' ? 'b-hi' : (repro.startsWith('medium') ? 'b-mid' : 'b-low');
  const sf = n[19] || '';
  const fileUrl = (typeof window !== 'undefined' && window.location && window.location.protocol === 'file:' && n[7] !== THEME_IDX && sf && !sf.endsWith('/')) ? `file:///C:/Users/animeshs/GD/${{sf.split('/').map(encodeURIComponent).join('/')}}` : '';
  const doiUrl = deriveDoiUrl(n[14], n[16]);

  const links = [];
  if (n[15]) links.push(`<a class="chip primary" href="${{esc(n[15])}}" target="_blank">Original Source ↗</a>`);
  if (doiUrl && doiUrl !== n[15]) links.push(`<a class="chip" href="${{esc(doiUrl)}}" target="_blank">DOI / arXiv ↗</a>`);
  if (n[17]) links.push(`<a class="chip oa" href="${{esc(n[17])}}" target="_blank">Open-Access PDF ↗</a>`);
  if (n[18] && n[18] !== n[16]) links.push(`<a class="chip" href="${{esc(n[18])}}" target="_blank">Published Journal ↗</a>`);
  if (fileUrl) links.push(`<a class="chip" href="${{fileUrl}}" target="_blank">Local File</a>`);
  (n[24] || []).forEach((u, i) => links.push(`<a class="chip" href="${{esc(u)}}" target="_blank">Code${{n[24].length>1?' #'+(i+1):''}} ↗</a>`));
  (n[25] || []).forEach((u, i) => links.push(`<a class="chip" href="${{esc(u)}}" target="_blank">Dataset${{n[25].length>1?' #'+(i+1):''}} ↗</a>`));

  const groups = new Map();
  for (let e = ADJ_OFF[idx], end = ADJ_OFF[idx + 1]; e < end; e++) {{
    const nbIdx = ADJ_NBR[e], rIdx = ADJ_REL[e], isOut = ADJ_DIR[e] === 1;
    const rName = RELS[rIdx];
    let gLabel = REL_LABELS[rName] || rName;
    if (rName === 'cites') gLabel = isOut ? 'Cites' : 'Cited by';
    if (!groups.has(gLabel)) groups.set(gLabel, []);
    groups.get(gLabel).push(nbIdx);
  }}
  const order = ['addresses concept', 'benchmark for', 'Cites', 'Cited by', 'shared refs', 'related work', 'same work (cross-folder)', 'uses code', 'uses dataset', 'authored by', 'version/dup'];
  const keys = Array.from(groups.keys()).sort((a, b) => (order.indexOf(a)===-1?99:order.indexOf(a)) - (order.indexOf(b)===-1?99:order.indexOf(b)));
  let nbHtml = '';
  for (const gk of keys) {{
    const lst = groups.get(gk).slice().sort((a, b) => (NODES[b][11] + NODES[b][8]) - (NODES[a][11] + NODES[a][8]));
    nbHtml += `<div class="nb-group-title">${{esc(gk)}} (${{lst.length}})</div>`;
    for (const nbIdx of lst.slice(0, 28)) {{
      const nb = NODES[nbIdx], col = (AXES[nb[5]] || AXES[0]).color;
      nbHtml += `<div class="neighbor-link" style="border-left-color:${{col}}" onclick="selectNode(${{nbIdx}}, true)">
        <span class="neighbor-name">${{esc(nb[1])}}</span>
        <span class="neighbor-tag">${{esc(KINDS[nb[6]])}}</span>
      </div>`;
    }}
    if (lst.length > 28) nbHtml += `<div class="muted">…and ${{lst.length - 28}} more</div>`;
  }}

  const pIdx = n[33];
  const pHtml = pIdx >= 0 ? `<div style="margin-bottom:6px"><span class="badge b-cyan" onclick="selectNode(${{pIdx}}, true)">⬢ Primary Concept: ${{esc(NODES[pIdx][1])}}</span></div>` : '';
  const lc = LEIDEN[n[28]];
  const hChips = (NODE_HYPER[idx] || []).map(hIdx => `<span class="badge b-cyan" onclick="isolateHyperedge(${{hIdx}})">⬢ ${{esc(HYPEREDGES[hIdx].label)}}</span>`).join(' ');
  let pathBoxHtml = '';
  if (pathPickSource === idx) {{
    pathBoxHtml = `<div class="box" style="border-color:var(--cyan-border)"><h4>Shortest-Path Mode Active</h4><div class="muted">Click any destination node on the canvas or via Search to trace the shortest path.</div><button class="btn outline" style="margin-top:5px" onclick="clearPath()">Cancel Path Pick</button></div>`;
  }} else if (activePath) {{
    const chain = activePath.nodes.map((ni, k) => `<span class="path-link" onclick="selectNode(${{ni}}, true)">${{esc(NODES[ni][1].slice(0, 48))}}</span>` + (k < activePath.rels.length ? ` <span class="muted">—[${{esc(activePath.rels[k])}}]→</span> ` : '')).join('');
    pathBoxHtml = `<div class="box" style="border-color:var(--cyan-border)"><h4>Shortest Path (${{activePath.nodes.length - 1}} hops) <button class="btn outline" style="padding:1px 6px;font-size:10px" onclick="clearPath()">Clear</button></h4><div style="font-size:11.5px;line-height:1.5">${{chain}}</div></div>`;
  }}

  const bestUrl = getBestUrl(n);
  const msInfo = MILESTONE_BY_NIDX.get(idx);
  const msBoxHtml = msInfo ? `
    <div class="box" style="border-left:3px solid ${{(TL_ERAS[msInfo.eraIdx]||{{}}).color || '#38bdf8'}};margin-bottom:6px">
      <h4>⏳ Historical Milestone (${{esc((TL_ERAS[msInfo.eraIdx]||{{}}).label || 'Timeline')}} · ${{msInfo.year}})</h4>
      <div style="font-size:11.5px;color:var(--text);line-height:1.45">${{esc(msInfo.impact || msInfo.shortTitle)}}</div>
      <div class="muted" style="margin-top:3px">Role: <b>${{esc(msInfo.kindTag)}}</b> · Pillar: <b>${{msInfo.pillar === 'biology' ? 'Basics of Biology' : 'Basics of ML'}}</b></div>
    </div>` : '';
  const quoteTxt = getNodeQuote(n);
  const quoteSrc = getQuoteSource(n) || 'Summary';
  const vStat = getVerifyStatus(n);
  const quoteBoxHtml = quoteTxt ? `
    <div class="box" style="border-left:3px solid #22d3ee">
      <h4>Relevant Excerpt (Quote &amp; Cite) <button class="btn outline" style="padding:1px 6px;font-size:10px" onclick="copyCitation(${{idx}}, this)">Copy Quote &amp; Citation</button></h4>
      <div style="font-style:italic;color:var(--text);line-height:1.45;margin-bottom:5px">&ldquo;${{esc(quoteTxt)}}&rdquo;</div>
      <div class="muted">${{esc(quoteSrc)}} · ${{esc(n[1])}}${{bestUrl ? ` · <a href="${{esc(bestUrl)}}" target="_blank" style="color:var(--accent-text)">Open Verified Source / DOI ↗</a>` : ''}}</div>
    </div>` : '';

  document.getElementById('pane-inspector').innerHTML = `
    <div class="ins-title">${{esc(n[1])}}</div>
    ${{msBoxHtml}}
    ${{pHtml}}
    <div style="display:flex;flex-wrap:wrap;gap:5px;align-items:center;margin-bottom:6px">
      ${{corpusBadge}}
      <span class="badge" style="${{badgeTint(ax.color)}}">${{esc(ax.short)}}</span>
      <span class="badge b-low">${{esc(kind)}}</span>
      ${{repro ? `<span class="badge ${{reproCls}}">${{esc(repro.replace(/_/g, ' '))}}</span>` : ''}}
      ${{vStat ? `<span class="badge b-low">${{esc(vStat)}}</span>` : ''}}
    </div>
    <div style="display:flex;flex-wrap:wrap;gap:5px;align-items:center;margin-bottom:6px;font-size:11px">
      <span class="badge b-low">k-core: <b>${{n[31] || 0}}</b></span>
      <span class="badge b-low">PageRank: <b>${{n[29] || 0}}</b>/100</span>
      <span class="badge b-low">Bridge: <b>${{n[30] || 0}}</b>/100</span>
      ${{lc ? `<span class="badge" style="${{badgeTint(lc.color)}}">${{esc(lc.label.slice(0, 36))}}</span>` : ''}}
    </div>
    ${{hChips ? `<div style="display:flex;flex-wrap:wrap;gap:4px;margin-bottom:6px">${{hChips}}</div>` : ''}}
    ${{pathBoxHtml}}
    ${{n[13] ? `<div class="ins-meta"><b>Authors:</b> ${{esc(n[13])}}</div>` : ''}}
    ${{(n[10] || n[12] || n[14]) ? `<div class="muted" style="margin-bottom:4px">${{[n[10], n[12], n[14]].filter(Boolean).map(esc).join(' · ')}} · <b>${{n[11]}}</b> citations · deg <b>${{n[8]}}</b></div>` : ''}}
    ${{links.length ? `<div class="box"><h4>Original Sources, Code &amp; Data</h4><div style="display:flex;flex-wrap:wrap">${{links.join('')}}</div></div>` : ''}}
    ${{quoteBoxHtml}}
    ${{n[32] ? `<div class="box" style="border-left:3px solid #fb923c"><h4>Key Ideas &amp; Takeaways</h4>${{esc(n[32])}}</div>` : ''}}
    ${{n[22] ? `<div class="box"><h4>Scientific Summary</h4>${{esc(n[22])}}</div>` : ''}}
    ${{n[23] ? `<div class="box"><h4>How to Reproduce <button class="btn outline" style="padding:1px 6px;font-size:10px" onclick="copyRepro(${{idx}}, this)">Copy</button></h4>${{esc(n[23])}}</div>` : ''}}
    <div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:9px">
      <button class="btn green outline ${{isolateMode===1?'active':''}}" onclick="setIsolate(1)">1-hop Focus</button>
      <button class="btn green outline ${{isolateMode===2?'active':''}}" onclick="setIsolate(2)">2-hop Focus</button>
      <button class="btn outline" style="color:var(--cyan-text);border-color:var(--cyan-border)" onclick="startPathPick(${{idx}})">Find Path from Here →</button>
      ${{isolateMode ? `<button class="btn outline" onclick="setIsolate(0)">Exit Focus</button>` : ''}}
    </div>
    ${{nbHtml}}
  `;
}}

function renderTrailsBar() {{
  const el = document.getElementById('trails-bar');
  if (!el) return;
  const btns = TRAILS.map((tr, ti) =>
    `<button class="trail-btn ${{activeTrailIdx === ti ? 'active' : ''}}" title="${{esc(tr.summary)}}" onclick="activateTrail(${{ti}})">${{esc(tr.label)}}</button>`
  ).join('');
  el.innerHTML = `<div class="trail-box">
    <div class="trail-hdr"><span>Guided Stories (First Principles)</span>${{activeTrailIdx >= 0 ? `<button class="btn outline" style="padding:1px 6px;font-size:10px" onclick="clearTrail()">Clear</button>` : ''}}</div>
    <div class="trail-grid">${{btns}}</div>
  </div>`;
}}

function renderIdeasList(q = '') {{
  const el = document.getElementById('ideas-list');
  if (!el) return;
  const ql = q.trim().toLowerCase();
  let html = '';
  const pillars = [
    ['biology', 'Pillar I · Basics of Biology (13)', 'pillar-bio'],
    ['ml', 'Pillar II · Basics of Machine Learning (8)', 'pillar-ml'],
  ];
  for (const [pKey, pLabel, pCls] of pillars) {{
    let pHtml = '';
    for (const ax of AXES) {{
      if (ax.pillar !== pKey) continue;
      const grp = BASE_IDEAS.filter(b => b.axisIdx === ax.idx && (!ql || b.label.toLowerCase().includes(ql) || b.problem.toLowerCase().includes(ql) || b.mechanism.toLowerCase().includes(ql)));
      if (!grp.length) continue;
      pHtml += `<div class="ax-hdr"><input type="checkbox" ${{visibleAxes[ax.idx]?'checked':''}} onchange="toggleAxis(${{ax.idx}}, this.checked)" /><span style="display:inline-block;width:9px;height:9px;border-radius:99px;background:${{ax.color}}"></span><span>${{esc(ax.short)}}</span><span class="badge b-low" style="margin-left:auto">${{ax.item_count}}</span></div>
        <div class="ax-q">${{esc(ax.question)}}</div>`;
      for (const b of grp) {{
        const conns = b.nidx >= 0 ? IDEA_LINKS_BY_NODE[b.nidx].length : 0;
        const sel = selectedIdx === b.nidx ? 'sel-card' : '';
        pHtml += `<div class="dom-card ${{sel}}" style="border-left-color:${{b.color}}" onclick="selectNode(${{b.nidx}}, true)">
          <div class="dom-head">
            <span class="dom-title">${{esc(b.label)}}</span>
            <button class="btn outline" style="padding:1px 6px;font-size:10px" onclick="event.stopPropagation();enterNodeFocus(${{b.nidx}}, 1)">Focus</button>
          </div>
          <div class="dom-desc">${{esc(b.problem)}}</div>
          <div class="dom-meta"><span><b>${{b.cnt}}</b> works</span> · <span><b>${{conns}}</b> connections</span></div>
        </div>`;
      }}
    }}
    if (pHtml) {{
      html += `<div class="pillar-banner ${{pCls}}"><span>${{pLabel}}</span></div>` + pHtml;
    }}
  }}
  el.innerHTML = html || '<div class="muted">No matching concepts</div>';
}}
document.getElementById('idea-filter')?.addEventListener('input', e => renderIdeasList(e.target.value));

function renderBenchmarksPane() {{
  const el = document.getElementById('pane-benchmarks');
  if (!el) return;
  const datasets = CONCEPTS.filter(c => c.k === 'dataset');
  const dsHtml = datasets.map(c => `
    <div class="dom-card" style="border-left-color:${{(AXES[c.ax]||AXES[0]).color}}" onclick="selectNode(${{c.nidx}}, true)">
      <div class="dom-head"><span class="dom-title">◆ ${{esc(c.label)}}</span><span class="badge b-low">${{c.cnt}} works</span></div>
      <div class="dom-desc">${{esc(c.problem)}}</div>
    </div>
  `).join('');
  const pillarHtml = PILLARS.slice(0, 5).map(p => `<span class="dom-lm" onclick="selectNode(${{p.idx}}, true)">★ ${{esc(p.label)}} (${{p.cites}} cites)</span>`).join('');
  const bridgeHtml = BRIDGES.slice(0, 5).map(b => `<span class="dom-lm" onclick="selectNode(${{b.idx}}, true)">⇄ ${{esc(b.label)}}</span>`).join('');
  const hypHtml = HYPEREDGES.map((h, i) => `<span class="badge b-cyan" style="margin:2px 3px 2px 0" onclick="isolateHyperedge(${{i}})">⬢ ${{esc(h.label)}} (${{h.nodes.length}})</span>`).join('');

  el.innerHTML = `
    <div class="stat-grid">
      <div class="stat-card"><div class="stat-val">${{STATS.total_items.toLocaleString()}}</div><div class="stat-lbl">Items (100% Grounded)</div></div>
      <div class="stat-card"><div class="stat-val">${{STATS.idea_links_count || IDEA_LINKS.length}}</div><div class="stat-lbl">Concept Links (1 comp)</div></div>
      <div class="stat-card"><div class="stat-val">${{STATS.leiden_modularity || 0.61}}</div><div class="stat-lbl">Leiden Q (${{STATS.leiden_clusters || 14}})</div></div>
    </div>
    <div class="box" style="margin-top:0;margin-bottom:10px">
      <h4>Biology × ML Architecture Metrics</h4>
      <div class="ins-meta" style="margin-bottom:4px">21 Concepts (13 Biology + 8 ML) · Avg Degree: <b>${{STATS.idea_web_avg_degree}}</b> · Citations: <b>${{STATS.total_cites.toLocaleString()}}</b> · k-core≥8: <b>${{STATS.kcore_8plus}}</b></div>
      <div class="sec-hdr">TOP PAGERANK PILLARS</div>${{pillarHtml}}
      <div class="sec-hdr">TOP CROSS-PILLAR BRIDGES</div>${{bridgeHtml}}
      <div class="sec-hdr">SCIENTIFIC ECOSYSTEMS (${{HYPEREDGES.length}})</div>
      <div style="display:flex;flex-wrap:wrap">${{hypHtml}}</div>
    </div>
    <div class="sec-hdr" style="margin-bottom:6px">CANONICAL BENCHMARKS &amp; ATLASES (${{datasets.length}})</div>
    ${{dsHtml}}
  `;
}}

window.renderTimelinePane = function(filter = timelineFilter) {{
  timelineFilter = filter || 'all';
  const el = document.getElementById('pane-timeline');
  if (!el) return;
  if (layoutMode === 'timeline') {{
    rebuildVisibility();
  }}
  const eraStrip = TL_ERAS.map((e, ei) => `
    <button class="era-pill" style="border-left:3px solid ${{e.color}}" onclick="focusEra(${{ei}})" title="${{esc(e.theme || '')}}">${{esc(e.label)}} · ${{e.span}} (${{e.milestoneCount || 0}})</button>
  `).join('');
  const cntBio = MILESTONES.filter(m => m.pillar === 'biology').length;
  const cntMl = MILESTONES.filter(m => m.pillar !== 'biology').length;
  let bodyHtml = '';
  for (let ei = 0; ei < TL_ERAS.length; ei++) {{
    const era = TL_ERAS[ei];
    const msList = MILESTONES.filter(m => m.eraIdx === ei && (timelineFilter === 'all' || m.pillar === timelineFilter));
    if (!msList.length) continue;
    bodyHtml += `
      <div class="ax-hdr" style="margin-top:10px">
        <span style="display:inline-block;width:10px;height:10px;border-radius:99px;background:${{era.color}}"></span>
        <span>${{esc(era.label)}} (${{esc(era.span)}})</span>
        <span class="badge b-low" style="margin-left:auto">${{era.recordCount || 0}} cataloged</span>
      </div>
      <div class="ax-q">${{esc(era.theme || '')}}</div>
    `;
    for (const m of msList) {{
      const isBio = m.pillar === 'biology';
      const isSel = (selectedIdx === m.nidx) ? 'sel-card' : '';
      const isFut = (m.year > timelineYear) ? 'ms-future' : '';
      const srcLink = m.bestUrl ? `<a class="chip" href="${{esc(m.bestUrl)}}" target="_blank" onclick="event.stopPropagation()">Source / DOI ↗</a>` : '';
      const qBlock = m.quote ? `<div class="ms-quote">&ldquo;${{esc(m.quote)}}&rdquo; <span class="muted">(${{esc(m.quoteSource || 'Summary')}})</span></div>` : '';
      bodyHtml += `
        <div class="ms-card ${{isSel}} ${{isFut}}" style="border-left-color:${{era.color}}" onclick="focusMilestone(${{m.idx}})">
          <div class="dom-head">
            <span class="badge" style="${{badgeTint(isBio ? '#10b981' : '#8b5cf6')}}">${{isBio ? 'BIO' : 'ML'}} · ${{m.year}}</span>
            <span class="badge b-low">${{esc(m.kindTag)}}</span>
            ${{m.cites > 0 ? `<span class="badge b-low">${{m.cites.toLocaleString()}} cites</span>` : ''}}
            <button class="btn outline" style="margin-left:auto;padding:1px 6px;font-size:10px" onclick="event.stopPropagation();selectNode(${{m.nidx}}, true)">Inspect</button>
          </div>
          <div class="dom-title" style="margin-top:3px">${{esc(m.title)}}</div>
          ${{m.impact ? `<div class="dom-desc" style="margin-top:2px">${{esc(m.impact)}}</div>` : ''}}
          ${{qBlock}}
          <div class="dom-meta">
            ${{m.primaryConcept ? `<span class="badge b-cyan" onclick="event.stopPropagation();if(${{m.ideaNidx}}>=0)selectNode(${{m.ideaNidx}}, true)">${{esc(m.primaryConcept)}}</span>` : ''}}
            ${{srcLink}}
          </div>
        </div>
      `;
    }}
  }}
  el.innerHTML = `
    <div class="box" style="margin-top:0;margin-bottom:8px">
      <h4>7 Eras of Biology &amp; ML Innovation (1981 → 2026)</h4>
      <div class="era-strip">${{eraStrip}}</div>
      <div class="tl-filter-row">
        <button class="btn ${{timelineFilter==='all'?'active':'outline'}}" onclick="renderTimelinePane('all')">All (${{MILESTONES.length}})</button>
        <button class="btn ${{timelineFilter==='biology'?'active':'outline'}}" onclick="renderTimelinePane('biology')">Basics of Biology (${{cntBio}})</button>
        <button class="btn ${{timelineFilter==='ml'?'active':'outline'}}" onclick="renderTimelinePane('ml')">Machine Learning (${{cntMl}})</button>
      </div>
    </div>
    ${{bodyHtml || '<div class="muted">No milestones match the selected filter.</div>'}}
  `;
}};

window.setTimelineLayout = function(enable) {{
  const on = (enable === undefined) ? (layoutMode !== 'timeline') : Boolean(enable);
  if (isoSet) {{
    isoSet = null; isolateMode = 0; focusCenterIdx = -1; focusHyperIdx = -1;
    document.getElementById('btn-iso')?.classList.remove('active');
  }}
  preFocusCoords = null;
  layoutMode = on ? 'timeline' : 'first_principles';
  const lm = document.getElementById('layout-mode');
  if (lm) lm.value = layoutMode;
  document.getElementById('btn-timeline')?.classList.toggle('active', on);
  applyLayoutCoords(layoutMode);
  rebuildVisibility();
  fitView(getVisibleIndices());
  if (on) {{ switchTab('timeline'); renderTimelinePane(timelineFilter); }}
  else {{ switchTab('ideas'); }}
}};

window.setTimelineYear = function(yr) {{
  timelineYear = Math.max(1981, Math.min(2026, Number(yr) || 2026));
  const sl = document.getElementById('time-slider');
  if (sl) sl.value = String(Math.max(1999, timelineYear));
  const lbl = document.getElementById('time-lbl');
  if (lbl) lbl.textContent = timelineYear >= 2026 ? 'Timeline: All (1981–2026)' : `Timeline: ≤ ${{timelineYear}}`;
  renderTimelinePane(timelineFilter);
  scheduleDraw();
}};

function toggleTimelinePlay() {{
  const btn = document.getElementById('btn-play-time');
  if (playTimer) {{
    clearInterval(playTimer);
    playTimer = null;
    if (btn) btn.textContent = '▶ Play';
    return;
  }}
  if (timelineYear >= 2026) window.setTimelineYear(1999);
  if (btn) btn.textContent = '⏸ Pause';
  playTimer = setInterval(() => {{
    if (timelineYear >= 2026) {{
      toggleTimelinePlay();
      return;
    }}
    window.setTimelineYear(timelineYear + 1);
  }}, 450);
}}

window.focusEra = function(eraIdx) {{
  if (layoutMode !== 'timeline') window.setTimelineLayout(true);
  const idxs = MILESTONES.filter(m => m.eraIdx === eraIdx).map(m => m.nidx);
  if (idxs.length) fitView(idxs);
}};

window.focusMilestone = function(mIdx) {{
  const m = MILESTONES[mIdx];
  if (!m) return;
  if (layoutMode !== 'timeline') {{
    layoutMode = 'timeline';
    const lm = document.getElementById('layout-mode'); if (lm) lm.value = 'timeline';
    document.getElementById('btn-timeline')?.classList.add('active');
    applyLayoutCoords('timeline');
  }}
  if (timelineYear < m.year) window.setTimelineYear(m.year);
  if (isoSet) {{ isoSet = null; isolateMode = 0; focusCenterIdx = -1; focusHyperIdx = -1; document.getElementById('btn-iso')?.classList.remove('active'); }}
  visibleAxes[NODES[m.nidx][5]] = 1;
  selectedIdx = m.nidx;
  rebuildVisibility();
  camX = m.tx; camY = m.ty;
  if (camScale < 0.72) camScale = 0.78;
  updateStatsText();
  showInspector(m.nidx);
  renderTimelinePane(timelineFilter);
  scheduleDraw();
}};

window.selectNode = selectNode;
window.toggleAxis = function(axIdx, on) {{ visibleAxes[axIdx] = on ? 1 : 0; rebuildVisibility(); renderIdeasList(document.getElementById('idea-filter')?.value || ''); }};
window.setIsolate = function(hops) {{
  if (hops === 0 || (isolateMode === hops && focusHyperIdx < 0)) {{
    isolateMode = 0; isoSet = null; focusCenterIdx = -1; focusHyperIdx = -1;
    document.getElementById('btn-iso').classList.remove('active');
    restoreBaseCoords(); rebuildVisibility(); fitView(getVisibleIndices());
    if (selectedIdx >= 0) showInspector(selectedIdx);
    return;
  }}
  if (selectedIdx >= 0) enterNodeFocus(selectedIdx, hops);
}};

document.getElementById('btn-export').onclick = () => {{
  const csvEsc = v => '"' + String(v ?? '').replace(/"/g, '""') + '"';
  const rows = [['id', 'corpus', 'stage', 'primary_concept', 'kind', 'title', 'year', 'doi', 'best_url', 'original_source_url', 'open_access_url', 'quote_source', 'relevant_quote', 'code_links', 'dataset_links', 'local_path', 'key_ideas', 'how_to_reproduce'].join(',')];
  for (let i = 0; i < NODES.length; i++) {{
    if (!nodeVisible[i]) continue;
    const n = NODES[i];
    if (n[7] === THEME_IDX) continue;
    const pLbl = n[33] >= 0 ? NODES[n[33]][1] : '';
    rows.push([
      n[0], (CORPORA[n[7]] || {{ name: 'Other' }}).name, (AXES[n[5]]||AXES[0]).short, pLbl, KINDS[n[6]], n[1], n[10], n[14], getBestUrl(n), n[15], n[17], getQuoteSource(n), getNodeQuote(n), (n[24]||[]).join('; '), (n[25]||[]).join('; '), n[19], n[32] || '', n[23]
    ].map(csvEsc).join(','));
  }}
  const blob = new Blob([rows.join('\\n')], {{ type: 'text/csv;charset=utf-8;' }});
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'biomedical_biology_ml_graph_selection.csv';
  a.click();
}};

document.querySelectorAll('#view-bar .btn').forEach(b => {{
  b.onclick = () => {{
    viewMode = b.dataset.view; syncViewBarButtons();
    if (isoSet) {{ isoSet = null; isolateMode = 0; focusCenterIdx = -1; focusHyperIdx = -1; restoreBaseCoords(); document.getElementById('btn-iso').classList.remove('active'); }}
    rebuildVisibility(); fitView(getVisibleIndices());
  }};
}});
document.getElementById('corpus-select').onchange = e => {{
  corpusFilter = e.target.value;
  if (corpusFilter !== 'all' && (viewMode === 'ideas' || viewMode === 'benchmarks')) {{
    viewMode = 'map'; syncViewBarButtons();
  }}
  rebuildVisibility(); fitView(getVisibleIndices());
}};
window.startPathPick = function(idx) {{ pathPickSource = idx; activePath = null; showInspector(idx); }};
window.clearPath = function() {{ pathPickSource = -1; activePath = null; if (selectedIdx >= 0) showInspector(selectedIdx); scheduleDraw(); }};
window.isolateHyperedge = function(hIdx) {{
  const h = HYPEREDGES[hIdx];
  if (!h) return;
  activeTrailIdx = -1; renderTrailsBar();
  visibleAxes.fill(1);
  focusCenterIdx = -1;
  focusHyperIdx = hIdx;
  isoSet = new Set(h.nodes);
  isolateMode = 1;
  focusTotalNeighbors = h.nodes.length;
  focusTitle = '⬢ ' + h.label;
  if (focusRadial) applyHyperRadialFocus(h.nodes);
  else restoreBaseCoords();
  document.getElementById('btn-iso').classList.add('active');
  selectedIdx = h.nodes[0];
  rebuildVisibility(); fitView(h.nodes); showInspector(h.nodes[0]);
}};

document.getElementById('layout-mode').onchange = e => {{
  layoutMode = e.target.value;
  if (isoSet) {{
    isoSet = null; isolateMode = 0; focusCenterIdx = -1; focusHyperIdx = -1;
    document.getElementById('btn-iso').classList.remove('active');
  }}
  preFocusCoords = null;
  applyLayoutCoords(layoutMode);
  document.getElementById('btn-timeline')?.classList.toggle('active', layoutMode === 'timeline');
  rebuildVisibility(); fitView(getVisibleIndices());
  if (layoutMode === 'timeline') renderTimelinePane(timelineFilter);
}};
document.getElementById('btn-timeline').onclick = () => window.setTimelineLayout();
document.getElementById('btn-play-time').onclick = () => toggleTimelinePlay();
document.getElementById('time-slider').oninput = e => window.setTimelineYear(e.target.value);
document.getElementById('btn-time-reset').onclick = () => {{
  if (playTimer) toggleTimelinePlay();
  window.setTimelineYear(2026);
}};
document.getElementById('color-mode').onchange = e => {{
  colorMode = e.target.value;
  document.getElementById('year-scale').style.display = (colorMode === 'year') ? 'inline-block' : 'none';
  scheduleDraw();
}};
document.getElementById('btn-core').onclick = () => {{
  coreOnly = !coreOnly;
  document.getElementById('btn-core').classList.toggle('active', coreOnly);
  rebuildVisibility(); fitView(getVisibleIndices());
}};
document.getElementById('edge-mode').onchange = e => {{ edgeMode = e.target.value; scheduleDraw(); }};
document.getElementById('label-mode').onchange = e => {{ labelMode = e.target.value; scheduleDraw(); }};
document.getElementById('btn-fit').onclick = () => fitView(isoSet ? Array.from(isoSet) : getVisibleIndices());
document.getElementById('btn-zin').onclick = () => {{ camScale = Math.min(10, camScale * 1.35); updateStatsText(); scheduleDraw(); }};
document.getElementById('btn-zout').onclick = () => {{ camScale = Math.max(0.03, camScale / 1.35); updateStatsText(); scheduleDraw(); }};
document.getElementById('btn-iso').onclick = () => {{ if (selectedIdx >= 0) window.setIsolate(isolateMode ? 0 : 1); }};
document.getElementById('btn-theme').onclick = () => applyTheme(currentTheme === 'light' ? 'dark' : 'light');
document.getElementById('btn-filters').onclick = e => {{
  e.stopPropagation();
  document.getElementById('filters-popover').classList.toggle('open');
}};
document.getElementById('btn-sidebar').onclick = () => {{
  document.getElementById('sidebar').classList.toggle('collapsed');
  setTimeout(resize, 160);
}};
document.getElementById('btn-legend').onclick = () => document.getElementById('legend-box').classList.toggle('hidden-legend');
document.getElementById('btn-reset').onclick = () => {{
  visibleAxes.fill(1); viewMode = 'ideas'; corpusFilter = 'all'; isolateMode = 0; isoSet = null; selectedIdx = -1; activeTrailIdx = -1;
  focusCenterIdx = -1; focusHyperIdx = -1; focusLimit = 36; focusRadial = true;
  coreOnly = false; pathPickSource = -1; activePath = null; layoutMode = 'first_principles'; colorMode = 'axis'; edgeMode = 'backbone'; labelMode = 'smart';
  preFocusCoords = null;
  if (playTimer) toggleTimelinePlay();
  timelineFilter = 'all';
  window.setTimelineYear(2026);
  applyLayoutCoords('first_principles');
  document.getElementById('layout-mode').value = 'first_principles';
  document.getElementById('btn-timeline')?.classList.remove('active');
  document.getElementById('color-mode').value = 'axis';
  document.getElementById('edge-mode').value = 'backbone';
  document.getElementById('label-mode').value = 'smart';
  document.getElementById('year-scale').style.display = 'none';
  document.getElementById('btn-core').classList.remove('active');
  document.getElementById('corpus-select').value = 'all';
  document.getElementById('filters-popover').classList.remove('open');
  syncViewBarButtons();
  document.getElementById('btn-iso').classList.remove('active');
  renderTrailsBar(); renderIdeasList(''); renderTimelinePane('all'); renderBenchmarksPane(); rebuildVisibility(); fitView(getVisibleIndices()); switchTab('ideas');
}};

window.addEventListener('keydown', e => {{
  const tag = (document.activeElement?.tagName || '').toLowerCase();
  if (e.key === 'Escape') {{
    document.getElementById('search-results').style.display = 'none';
    document.getElementById('filters-popover').classList.remove('open');
    if (pathPickSource >= 0 || activePath) window.clearPath();
    if (activeTrailIdx >= 0) window.clearTrail();
    if (isoSet) window.setIsolate(0);
  }} else if ((e.key === 't' || e.key === 'T') && tag !== 'input' && tag !== 'textarea' && tag !== 'select') {{
    applyTheme(currentTheme === 'light' ? 'dark' : 'light');
  }}
}});

const searchInput = document.getElementById('search'), searchResults = document.getElementById('search-results');
let searchTimer = null;
let SEARCH_HAY = null;
function ensureSearchIndex() {{
  if (SEARCH_HAY) return SEARCH_HAY;
  SEARCH_HAY = new Array(NODES.length);
  for (let i = 0; i < NODES.length; i++) {{
    const n = NODES[i];
    SEARCH_HAY[i] = (n[1] + '\\0' + n[14] + '\\0' + n[15] + '\\0' + n[19] + '\\0' + (n[32] || '') + '\\0' + (n[22] || '') + '\\0' + getNodeQuote(n)).toLowerCase();
  }}
  return SEARCH_HAY;
}}
searchInput.addEventListener('input', () => {{
  clearTimeout(searchTimer);
  searchTimer = setTimeout(() => {{
    const q = searchInput.value.trim().toLowerCase();
    if (q.length < 2) {{ searchResults.style.display = 'none'; return; }}
    const hay = ensureSearchIndex();
    const hits = [];
    for (let i = 0; i < NODES.length; i++) {{
      if (hay[i].includes(q)) {{
        hits.push(i); if (hits.length >= 40) break;
      }}
    }}
    searchResults.innerHTML = hits.length
      ? hits.map(i => {{
          const n = NODES[i], co = CORPORA[n[7]] || {{ short: 'concept', color: '#10b981' }};
          const b = `<span class="badge" style="${{badgeTint(co.color)}}">${{esc(co.short)}}</span>`;
          return `<div class="search-item" onclick="jumpSearch(${{i}})"><span class="search-title">${{esc(n[1])}}</span>${{b}}</div>`;
        }}).join('')
      : '<div class="search-item muted">No matches</div>';
    searchResults.style.display = 'block';
  }}, 120);
}});
window.jumpSearch = function(idx) {{ searchResults.style.display = 'none'; selectNode(idx, true); }};
document.addEventListener('click', e => {{
  if (!searchResults.contains(e.target) && e.target !== searchInput) searchResults.style.display = 'none';
  const fp = document.getElementById('filters-popover');
  const bf = document.getElementById('btn-filters');
  if (fp && fp.classList.contains('open') && !fp.contains(e.target) && e.target !== bf) fp.classList.remove('open');
}});

window.addEventListener('resize', resize);
applyTheme(currentTheme);
resize(); rebuildVisibility(); fitView(getVisibleIndices());
</script>
</body>
</html>
"""

    with open(OUT_HTML, "w", encoding="utf-8") as f:
        f.write(html_doc)
    if (os.name == "nt" and os.path.isdir(os.path.dirname(MED_HTML_SYNC))):
        shutil.copy2(OUT_HTML, MED_HTML_SYNC)
        synced_msg = f"Synced copy to {MED_HTML_SYNC}"
    else:
        synced_msg = "Skipped local Windows sync copy (non-Windows or target folder absent)"

    sz = os.path.getsize(OUT_HTML)
    print(f"Wrote self-sufficient graph.html: {sz:,} bytes ({sz / 1024:.1f} KB)")
    print(synced_msg)


if __name__ == "__main__":
    main()
