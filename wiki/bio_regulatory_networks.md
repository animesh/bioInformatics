# Gene & Protein Regulatory Networks

- **Pillar & Stage:** Basics of Biology · **2. RNA & Regulation** (`idea`) · **Grounded Works:** **419**
- **Core Question:** How are genes switched on, spliced & wired into circuits?
- **What It Addresses:** Single-gene lists miss epistasis, pleiotropy and genetic buffering where distinct perturbations converge onto shared cellular circuits.
- **First-Principles Mechanism:** Gene regulatory networks (GRNs), physical protein interactomes, co-expression topology & pathway enrichment (GSEA) localize functional disease modules.
- **Top Source Folders:** `network` (78), `cOmics` (59), `enrichment` (52), `Medicine` (27), `singleCell` (21), `variants` (18), `WGCNA` (17), `metabolomics` (9)

## Inter-Concept Scientific Connections

### Upstream Inputs & Calibrations
- `← wires` **[Chromatin, Enhancers & Splicing](./bio_gene_regulation.md)** — Cis-regulatory logic and transcription factors wire context-specific gene regulatory networks. (*91 co-addressed papers · 14 cross-citations*)
- `← co-addressed with` **[Reproducible Pipelines & FAIR Data](./ml_data_engineering.md)** — Empirically coupled across 57 co-addressed papers and 27 cross-concept citations. (*57 co-addressed papers · 27 cross-citations*)
- `← synthesizes` **[Clinical LLMs, Explainability & Agents](./ml_reasoning_agents.md)** — Biomedical LLMs and AI co-scientists query knowledge graphs and interactomes to propose hypotheses. (*19 co-addressed papers · 29 cross-citations*)

### Downstream Applications & Effects
- `→ programs` **[Cell Identity, Lineage & Plasticity](./bio_cell_states.md)** — Coordinated regulatory modules stabilize distinct cellular identities and lineage bifurcations. (*77 co-addressed papers · 118 cross-citations*)
- `→ prioritizes drugs` **[Biomarkers, Risk & Drug Discovery ML](./ml_clinical_prediction.md)** — Interactome disease modules pinpoint drug repurposing candidates and combinations. (*22 co-addressed papers · 28 cross-citations*)

## Verbatim Evidence & Citations

> "Flux balance analysis is a mathematical approach for analyzing the flow of metabolites through a metabolic network. This primer covers the theoretical basis of the approach, several practical examples and a software toolbox for performing the calculations."
> — [What is flux balance analysis?](https://doi.org/10.1038/nbt.1614) (Orth, Jeffrey D et al., 2010) · `Abstract` · local: `network/What is flux balance analysis_ _ Nature Biotechnology.html`

> "The platform provides various methods to compute gene set enrichment, and the results are visualized in several interactive ways. This protocol provides a summary of the key features of Enrichr, which include using Enrichr programmatically and embedding an Enrichr button on any website."
> — [Enrichr](https://doi.org/10.1002/cpz1.90) (Edward Y. Chen, 2021) · `Abstract` · local: `network/Enrichr.html`

> "A network of disorders and disease genes linked by known disorder–gene associations offers a platform to explore in a single graph-theoretic framework..."
> — [The human disease network | Proceedings of the National Academy of Sciences](https://doi.org/10.1073/pnas.0701361104) (K.-I. Goh et al., 2007) · `OpenAlex Abstract` · local: `Medicine/genomics_omics/The human disease network _ PNAS.html`

> "AbstractSingle‐cell RNA‐seq has enabled gene expression to be studied at an unprecedented resolution. The promise of this technology is attracting a growing user base for single‐cell analysis metho..."
> — [Current best practices in single‐cell RNA‐seq analysis: a tutorial | Molecular Systems Biology](https://doi.org/10.15252/msb.20188746) (Malte D. Luecken et al., 2019) · `OpenAlex Abstract` · local: `singleCell/Current best practices in single‐cell RNA‐seq analysis_ a tutorial _ Molecular Systems Biology.html`

> "Principal Findings To overcome gene-set redundancy and help in the interpretation of large gene lists, we developed “Enrichment Map”, a network-based visualization method for gene-set enrichment results. Gene-sets are organized in a network, where each set is a node and edges represent gene overlap between sets."
> — [Enrichment Map: A Network-Based Method for Gene-Set Enrichment Visualization and Interpretation](https://doi.org/10.1371/journal.pone.0013984) (Daniele Merico et al., 2010) · `OpenAlex Abstract` · local: `enrichment/Enrichment Map_ A Network-Based Method for Gene-Set Enrichment Visualization and Interpretation.html`

> "Using burgeoning single-cell sequencing data, we have constructed a foundation model for single-cell biology, scGPT, based on a generative pretrained transformer across a repository of over 33 million cells. Our findings illustrate that scGPT effectively distills critical biological insights concerning genes and cells."
> — [scGPT: toward building a foundation model for single-cell multi-omics using generative AI](https://doi.org/10.1038/s41592-024-02201-0) (Cui, Haotian et al., 2024) · `OpenAlex Abstract` · local: `singleCell/scGPT_ toward building a foundation model for single-cell multi-omics using generative AI _ Nature Methods.html`

> "We explain the procedures of pathway enrichment analysis and present a practical step-by-step guide to help interpret gene lists resulting from RNA-seq and genome-sequencing experiments. The protocol comprises three major steps: deﬁnition of a gene list from omics data, determination of statistically enriched pathways, and visualization and interpretation of the results."
> — [Pathway enrichment analysis and visualization of omics data using g:Profiler, GSEA, Cytoscape and EnrichmentMap](https://doi.org/10.1038/s41596-018-0103-9) (Jüri Reimand, 2019) · `Abstract` · local: `enrichment/Pathway enrichment analysis and visualization of omics data using gProfiler, GSEA, Cytoscape and EnrichmentMap.pdf`

> "Here, we developed a context-aware, attention-based deep learning model, Geneformer, pretrained on a large-scale corpus of about 30 million single-cell transcriptomes to enable context-specific predictions in settings with limited data in network biology."
> — [Transfer learning enables predictions in network biology](https://doi.org/10.1038/s41586-023-06139-9) (Theodoris, Christina V. et al., 2023) · `OpenAlex Abstract` · local: `network/Transfer learning enables predictions in network biology _ Nature.html`

> "Here, we developed a context-aware, attention-based deep learning model, Geneformer, pretrained on a large-scale corpus of about 30 million single-cell transcriptomes to enable context-specific predictions in settings with limited data in network biology."
> — [Transfer learning enables predictions in network biology](https://doi.org/10.1038/s41586-023-06139-9) (Theodoris, Christina V. et al., 2023) · `OpenAlex Abstract` · local: `cOmics/Transfer learning enables predictions in network biology _ Nature.html`

> "According to the disease module hypothesis, the cellular components associated with a disease segregate in the same neighborhood of the human interactome, the map of biologically relevant molecular..."
> — [Uncovering disease-disease relationships through the incomplete interactome](https://doi.org/10.1126/science.1257601) (Jörg Menche et al., 2015) · `OpenAlex Abstract` · local: `network/Uncovering disease-disease relationships through the incomplete interactome _ Science.html`

## Top Grounded Literature & Code

| Year | Title | Citations | Verified Source / OA / Code | Local Path |
| :--- | :--- | ---: | :--- | :--- |
| 2010 | What is flux balance analysis? | 4565 | [DOI](https://doi.org/10.1038/nbt.1614) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC3108565/) | `network/What is flux balance analysis_ _ Nature Biotechnology.html` |
| 2021 | Enrichr | 3742 | [DOI](https://doi.org/10.1002/cpz1.90) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC8152575/) · [code](https://github.com/nybell/drugsets) | `network/Enrichr.html` |
| 2007 | The human disease network \| Proceedings of the National Academy of Sciences | 3682 | [DOI](https://doi.org/10.1073/pnas.0701361104) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC1885563/) | `Medicine/genomics_omics/The human disease network _ PNAS.html` |
| 2019 | Current best practices in single‐cell RNA‐seq analysis: a tutorial \| Molecular Syste | 2575 | [DOI](https://doi.org/10.15252/msb.20188746) · [OA](https://onlinelibrary.wiley.com/doi/pdfdirect/10.15252/msb.20188746) · [code](https://github.com/theislab/single-cell-tutorial) | `singleCell/Current best practices in single‐cell RNA‐seq analysis_ a tutorial _ Molecular Systems Biology.html` |
| 2010 | Enrichment Map: A Network-Based Method for Gene-Set Enrichment Visualization and Inte | 2281 | [DOI](https://doi.org/10.1371/journal.pone.0013984) · [OA](https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0013984&type=printable) | `enrichment/Enrichment Map_ A Network-Based Method for Gene-Set Enrichment Visualization and Interpretation.html` |
| 2024 | scGPT: toward building a foundation model for single-cell multi-omics using generativ | 2241 | [DOI](https://doi.org/10.1038/s41592-024-02201-0) · [OA](https://www.biorxiv.org/content/biorxiv/early/2023/07/02/2023.04.30.538439.full.pdf) · [code](https://github.com/JackieHanLab/TOSICA) | `singleCell/scGPT_ toward building a foundation model for single-cell multi-omics using generative AI _ Nature Methods.html` |
| 2019 | Pathway enrichment analysis and visualization of omics data using g:Profiler, GSEA, C | 2077 | [DOI](https://doi.org/10.1038/s41596-018-0103-9) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC6607905/) | `enrichment/Pathway enrichment analysis and visualization of omics data using gProfiler, GSEA, Cytoscape and EnrichmentMap.pdf` |
| 2023 | Transfer learning enables predictions in network biology | 1851 | [DOI](https://doi.org/10.1038/s41586-023-06139-9) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC10949956/pdf/nihms-1971443.pdf) · [code](https://huggingface.co/ctheodoris/Geneformer) | `network/Transfer learning enables predictions in network biology _ Nature.html` |
| 2023 | Transfer learning enables predictions in network biology | 1851 | [DOI](https://doi.org/10.1038/s41586-023-06139-9) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC10949956/pdf/nihms-1971443.pdf) · [code](https://huggingface.co/ctheodoris/Geneformer) | `cOmics/Transfer learning enables predictions in network biology _ Nature.html` |
| 2015 | Uncovering disease-disease relationships through the incomplete interactome | 1656 | [DOI](https://doi.org/10.1126/science.1257601) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC4435741/) | `network/Uncovering disease-disease relationships through the incomplete interactome _ Science.html` |
| 2012 | A Whole-Cell Computational Model Predicts Phenotype from Genotype | 1589 | [DOI](https://doi.org/10.1016/j.cell.2012.05.044) | `singleCell/A Whole-Cell Computational Model Predicts Phenotype from Genotype - ScienceDirect.html` |
| 2023 | Methods and applications for single-cell and spatial multi-omics | 1449 | [DOI](https://doi.org/10.1038/s41576-023-00580-2) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC9979144/pdf/41576_2023_Article_580.pdf) | `singleCell/Methods and applications for single-cell and spatial multi-omics _ Nature Reviews Genetics.html` |
| 2018 | Next-Generation Machine Learning for Biological Networks | 1093 | [DOI](https://doi.org/10.1016/j.cell.2018.05.015) · [OA](https://www.cell.com/article/S0092867418305920/pdf) | `network/Next-Generation Machine Learning for Biological Networks_ Cell.html` |
| 2020 | Benchmarking algorithms for gene regulatory network inference from single-cell transc | 946 | [DOI](https://doi.org/10.1038/s41592-019-0690-6) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC7098173/) · [code](https://github.com/murali-group/BEELINE) | `network/Benchmarking algorithms for gene regulatory network inference from single-cell transcriptomic data _ Nature Methods.html` |
| 2016 | How to get publicly available RNAseq data with the SRA toolkit · Persilian/WGCNA Wiki | 843 | [DOI](https://doi.org/10.1111/tpj.13312) · [code](https://github.com/Persilian/WGCNA) | `WGCNA/Wiki/How-to-get-publicly-available-RNAseq-data-with-the-SRA-toolkit.html` |
