# bioInformatics — Self-Contained Biomedical Knowledge Graph

**Live Interactive Explorer:** **[https://animesh.github.io/bioInformatics/](https://animesh.github.io/bioInformatics/)** *(hosted automatically via GitHub Pages)*

A self-contained, source-traceable biomedical and machine learning knowledge graph unifying **10,913** papers, tools, code repositories, notebooks, and benchmark documents across **207** curated folders. Every concept, milestone, and edge is grounded in the bundled catalog with verbatim excerpts and source URLs/DOIs wherever available.

## Architecture at a Glance

- **2 Pillars × 5 Aligned Stages:** **13 Basics of Biology** (top track) and **8 Basics of Machine Learning** (bottom track), linked by **80** typed mechanistic & empirical connections (`30` core backbone links, `1` connected component, average concept degree `7.62`).
- **7-Era Chronological Timeline (1981 → 2026):** **45** landmark discoveries, tools, atlases, and AI inventions linked by **36** directional evolutionary lineage arcs, with an interactive year scrubber (`1999–2026`) and play mode.
- **Full Network:** **12,228** nodes · **48,868** edges · **10** scientific ecosystem hyperedges · Leiden modularity **Q = 0.6462** (17 clusters) vs. 10-Stage partition (**Q = 0.505**) vs. `graphify` default (**Q = 0.4953**).
- **Optimized Browser Runtime:** Single self-contained HTML file (~12.5 MiB) using dictionary-interned/prefix-deduplicated wire encoding, TypedArray CSR adjacency, pre-allocated BFS buffers, integer spatial hash grid, and lazy search index.

## Evidence Traceability & Provenance (No Hallucinated Claims)

Every claim in this repository is derived deterministically from bundled source metadata, abstracts, READMEs, or document excerpts—not invented by free-form generation. Coverage and known limitations across the **10,913** cataloged records are tracked transparently:

| Provenance Metric | Count | Share | Notes |
| :--- | ---: | ---: | :--- |
| Total cataloged records | **10,913** | 100.0% | Grounded into 21 first-principles concepts |
| Records with external URL / DOI / OA link | **10,069** | 92.3% | Remaining **844** are local/private notes or documents without a public URL |
| Records with DOI / arXiv / PMID | **4,219** | 38.7% | Verified canonical identifier links |
| Records with direct Open-Access PDF/fulltext | **3,017** | 27.6% | Direct legal open-access URLs |
| Records with non-title excerpt quote | **10,656** | 97.6% | Extracted verbatim from primary source text |
| Title-only quote fallbacks | **257** | 2.4% | Used when no body/abstract excerpt was available |
| Records with linked code repositories | **6,125** | 56.1% | GitHub / software links |
| Records with dataset / benchmark links | **2,426** | 22.2% | External repositories or named canonical benchmarks |

**Quote source breakdown (top 8):** `Abstract` (3,823) · `OpenAlex Abstract` (2,803) · `GitHub README` (1,142) · `Body text` (1,056) · `Summary` (848) · `Notebook Markdown` (314) · `Abstract / Summary` (308) · `Document Title` (257)

> **Security & privacy note:** Prior to publishing, accidental session tokens/example keys captured inside scraped external docs (`GD2-2579` code snippet and `GD-1260` query parameter JWT) were redacted, and `file:///` inspector links are shown only when opened locally via `file://` (never on GitHub Pages).

## Repository Contents

| File / Directory | Purpose |
| :--- | :--- |
| [`graph.html`](./graph.html) | Self-contained interactive Canvas2D graph explorer (same app served at [https://animesh.github.io/bioInformatics/](https://animesh.github.io/bioInformatics/)) — **Concept Map**, **Benchmarks**, **Landmarks**, **Full Graph**, **Timeline (1981–2026)**, **4 Guided Stories**, Dark/Light themes, Radial Focus, Shortest Path, and CSV export |
| [`TIMELINE_OF_DISCOVERIES.md`](./TIMELINE_OF_DISCOVERIES.md) | 7-Era chronological synthesis of 45 milestone discoveries & inventions with quotes and verified DOI/URL links |
| [`EVIDENCE_QUOTES_BY_CONCEPT.md`](./EVIDENCE_QUOTES_BY_CONCEPT.md) | Curated verbatim quotes & verified citations grouped across all 21 Biology × Machine Learning concepts |
| [`IDEA_HIERARCHY.md`](./IDEA_HIERARCHY.md) | Full 2-Pillar × 10-Stage × 21-Concept first-principles architecture and inter-concept directional links |
| [`CONCEPTS_GUIDE.md`](./CONCEPTS_GUIDE.md) | Table guide to all concepts and canonical benchmarks with problems addressed and wiki links |
| [`UNIFIED_LITERATURE_SUMMARY.md`](./UNIFIED_LITERATURE_SUMMARY.md) | Executive synthesis, hub tables, network-science modularity benchmarks, and cross-domain bridges |
| [`GRAPH_REPORT.md`](./GRAPH_REPORT.md) | Automated `graphifyy` graph structure & community audit report |
| [`unified_literature_catalog.json.gz`](./unified_literature_catalog.json.gz) | Compressed master JSON database (10,913 records including OpenAlex IDs, abstracts, quotes, citations, and `referenced_works`) — compressed from ~95 MB to ~16.4 MB to fit GitHub comfortably |
| [`unified_literature_catalog.csv`](./unified_literature_catalog.csv) | Flat spreadsheet export (10,913 rows) for Excel, R, pandas, or SQL inspection |
| [`concepts_index.json`](./concepts_index.json) | Structured JSON index of all 21 concepts and canonical benchmarks with top items and quotes |
| [`graph.json`](./graph.json) & [`graph.graphml`](./graph.graphml) | NetworkX / `graphifyy` / Gephi / Cytoscape machine-readable exports (**12,228** nodes, **48,868** edges, **10** hyperedges) |
| [`vosviewer_network.json`](./vosviewer_network.json) | Bibliometric network JSON compatible with [VOSviewer Online](https://app.vosviewer.com) and VOSviewer Desktop |
| `.graphify_extract.json` & `.graphify_analysis.json` | Intermediate extraction and analysis artifacts consumed by `scripts/build_html.py` and `reproduce_corpus.py` |
| [`wiki/`](./wiki/index.md) | Interlinked Markdown wiki (`wiki/index.md`, `wiki/timeline.md`, `wiki/idea_hierarchy.md`, `wiki/concepts_index.md`, `wiki/evidence_quotes.md`, and per-concept/benchmark dossiers) |
| [`scripts/`](./scripts/) | Portable rebuild scripts (`build_graph.py` and `build_html.py`) that read/write purely relative to the repo root |
| [`manifests/`](./manifests/) | Folder discovery & reorganization manifests documenting how source collections were audited and merged |
| [`reproduce_corpus.py`](./reproduce_corpus.py) | Standalone offline/online CLI to verify, query, unpack, rebuild, or fetch open-access sources |
| [`requirements.txt`](./requirements.txt) | Python dependencies for rebuilding the graph locally |
| [`.github/workflows/pages.yml`](./.github/workflows/pages.yml) | GitHub Actions workflow that publishes `graph.html` (as `index.html`) and companion docs to GitHub Pages on every push to `main` |

## Explore, Reproduce, and Update

### 1. Browse Online (No Install)
Open **[https://animesh.github.io/bioInformatics/](https://animesh.github.io/bioInformatics/)** in any modern desktop or mobile browser. You can also download and open [`graph.html`](./graph.html) directly offline.

### 2. Clone & Query Offline
```bash
git clone https://github.com/animesh/bioInformatics.git
cd bioInformatics
pip install -r requirements.txt

# Verify repo integrity (checks all 27 core files + catalog)
python reproduce_corpus.py --verify-self

# Print the Biology x ML first-principles hierarchy
python reproduce_corpus.py --hierarchy

# Print the 7-Era Timeline of Discoveries & Inventions
python reproduce_corpus.py --timeline

# Search any concept or benchmark and see its grounded quotes & source URLs
python reproduce_corpus.py --concept "alphafold"

# Serve graph.json via graphifyy CLI
python -m graphify serve graph.json
```

### 3. Add / Update Literature & Rebuild
```bash
# 1. Decompress unified_literature_catalog.json.gz -> unified_literature_catalog.json (gitignored)
python reproduce_corpus.py --unpack-catalog

# 2. Edit/append records in unified_literature_catalog.json (keep DOI/URL/relevant_quote populated)

# 3. Rebuild graph.json, graph.graphml, wiki/, markdown guides, catalog.json.gz, and graph.html
python reproduce_corpus.py --rebuild-graph

# 4. Commit updated outputs and push to main -> GitHub Actions redeploys Pages automatically
```

### 4. Recreate Folder Trees or Re-Fetch Open-Access Sources
```bash
python reproduce_corpus.py --create-folders --target ./rebuilt_library
python reproduce_corpus.py --fetch-sources --target ./rebuilt_library --limit 25 --clone-code
python reproduce_corpus.py --verify-links --limit 50
```

## License

Released under the repository's [LICENSE](./LICENSE). Third-party papers, preprints, abstracts, code repositories, and datasets referenced inside the catalog remain subject to their respective publishers' and authors' licenses.
