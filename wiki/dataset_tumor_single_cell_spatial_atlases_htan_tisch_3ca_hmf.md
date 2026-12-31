# Tumor Single-Cell & Spatial Atlases (HTAN / TISCH / 3CA / HMF)

- **Pillar & Stage:** Basics of Biology · **5. Disease & Medicine** (`dataset`) · **Grounded Works:** **15**
- **Core Question:** Why do living systems fail in cancer, infection & aging?
- **What It Addresses:** Benchmark & reference resource anchoring 'Cancer Evolution & Drug Resistance'.
- **First-Principles Mechanism:** Canonical benchmark/atlas referenced by 15 works, anchored to 'Cancer Evolution & Drug Resistance'.
- **Top Source Folders:** `Oncology` (11), `Biomarker` (1), `singleCell` (1), `DIA` (1), `Statistics` (1)

## Verbatim Evidence & Citations

> "HTAN data can be accessed through the HTAN Portal, explored in visualization tools—including CellxGene, Minerva and cBioPortal—and analyzed in the cloud through the NCI Cancer Research Data Commons. Infrastructure was developed to enable data ingestion and dissemination through the Synapse platform."
> — [Sharing data from the Human Tumor Atlas Network through standards, infrastructure and community engagement](https://doi.org/10.1038/s41592-025-02643-0) (de Bruijn, Ino et al., 2025) · `OpenAlex Abstract` · local: `Oncology/cancer_genomics_evolution_atlases/Sharing data from the Human Tumor Atlas Network through standards, infrastructure and community engagement _ Nature Methods.html`

> "Our analysis revealed a substantial progressive loss of genome-wide cis-regulatory connectivity at early malignancy stages, correlating with nonlinear gene regulation effects. Genes with high promoter–enhancer (P–E) connectivity in unaffected mucosa were not linked to elevated baseline expression but tended to be upregulated in advanced stages."
> — [Global loss of promoter–enhancer connectivity and rebalancing of gene expression during early colorectal cancer carcinogenesis](https://doi.org/10.1038/s43018-024-00823-z) (Zhu, Yizhou et al., 2024) · `OpenAlex Abstract` · local: `Oncology/cancer_biology_epigenetics_metabolism/Global loss of promoter–enhancer connectivity and rebalancing of gene expression during early colorectal cancer carcinogenesis _ Nature Cancer.html`

> "DVP identified significant alterations in DNA damage response (DDR) proteins, particularly within the ATR and mismatch repair (MMR) pathways, indicating replication stress as a crucial factor in SRCC mutagenicity. Additionally, we observed substantial enrichment of immune-related proteins, reflecting high levels of cytotoxic T lymphocyte infiltration and elevated PD-1 expression."
> — [Deep Visual Proteomics reveals DNA replication stress as a hallmark of Signet Ring Cell Carcinoma](https://doi.org/10.1101/2024.08.07.606985) (Sonja Kabatnik et al., 2025) · `OpenAlex Abstract` · local: `Oncology/oncology_ai_multimodal_prognostics/Deep Visual Proteomics reveals DNA replication stress as a hallmark of Signet Ring Cell Carcinoma _ bioRxiv.html`

> "These k-mers were also used to develop a framework that enables the inference of haplogroups in a given sample based on short-read whole genome sequencing (WGS) data (ascairn). By applying ascairn to large-scale human population datasets (n &gt; 3,300), we revealed the diversity of aHOR-HGs and their geographic histories across populations."
> — [Rare k-mers reveal centromere haplogroups underlying human diversity and cancer translocations](https://doi.org/10.1101/2025.07.26.666712) (Yuichi Shiraishi et al., 2026) · `OpenAlex Abstract` · local: `Oncology/cancer_genomics_evolution_atlases/Rare k-mers reveal centromere haplogroups underlying human diversity and cancer translocations _ bioRxiv.html`

> "# Oncology Knowledge Base — Verified Literature, Extracted Ideas & Reproducibility Guide - **Total items:** 80 (77 `.html` + 77 paired `*_files` + `MLapp.pdf` + `Media-Guide_TBoC2.pdf` + `neoplasm/268.pdf` with 8 supplements; plus 1 recovered orphaned repo [`jvogan/motif`](https://github.com/jvogan/motif) in `_orphaned_assets/`) - **Verified live code links:** 38 / 80 - **OpenAlex matched:** 58 -"
> — [Oncology Knowledge Base — Verified Literature, Extracted Ideas & Reproducibility Guide](https://github.com/jvogan/motif) · `Abstract / Summary` · local: `Oncology/ONCOLOGY_LITERATURE_SUMMARY.md`

> "Built using Snakemake and executed within an isolated, Conda-managed environment, PULPO transforms complex cytogenetic alterations, captured at ultra-high resolution, into Catalogue of somatic mutations in Cancer (COSMIC)-based mutational signatures."
> — [PULPO: Pipeline of understanding large-scale patterns of oncogenomic signatures](https://doi.org/10.1101/2025.07.02.661487) (Marta Portasany-Rodríguez et al., 2026) · `OpenAlex Abstract` · local: `Oncology/oncology_ai_multimodal_prognostics/PULPO_ Pipeline of understanding large-scale patterns of oncogenomic signatures _ bioRxiv.html`

> "<h1> <picture> <source media="(prefers-color-scheme: dark)" srcset="docs/images/nfcore-proposals_logo_dark.png"> <img alt="nf-core/proposals" src="docs/images/nfcore-proposals_logo_light.png"> </picture> </h1> This repository is used to track all community proposals for nf-core."
> — [oncoanalyser: Parameters](https://nf-co.re/oncoanalyser/2.0.0/parameters/) · `GitHub README` · local: `Oncology/oncology_ai_multimodal_prognostics/oncoanalyser_ Parameters.html`

> "We introduce Exai-1, a multi-modal, transformer-based generative foundation model that integrates RNA sequence embeddings with cfRNA abundance data to capture biologically meaningful representations of circulating RNAs. By leveraging both sequence and expression modalities, Exai-1 captures a biologically meaningful latent structure of cfRNA profiles."
> — [A multi-modal cell-free RNA language model for liquid biopsy applications](https://doi.org/10.1101/2025.03.26.645557) (Mehran Karimzadeh et al., 2025) · `Abstract` · local: `Biomarker/A multi-modal cell-free RNA language model for liquid biopsy applications _ bioRxiv.html`

> "TISCH provides detailed cell-type annotation at the single-cell level, enabling the exploration of TME across different cancer types."
> — [Welcome to TISCH 79 datasets 2,045,746 cells](http://tisch1.comp-genomics.org/) · `Body text` · local: `Oncology/cancer_genomics_evolution_atlases/TISCH.html`

> "This work was complemented by another single cell CRISPR platform—enabling a molecular clock—also showing multiple clones in 15-30% of colonic pre-cancers.Also on colon cancer was a remarkably high resolution of familial adenomatous polyposis, a heritable form of colon cancer. The layers of omics data integrated include"
> — [Cancer Science in On a Tear](https://erictopol.substack.com/p/cancer-science-in-on-a-tear?publication_id=587835&post_id=151456278&isFreemail=true&triedRedirect=true) (Eric Topol) · `Body text` · local: `Oncology/oncology_ai_multimodal_prognostics/(5) Cancer Science in On a Tear - by Eric Topol - Ground Truths.html`

## Top Grounded Literature & Code

| Year | Title | Citations | Verified Source / OA / Code | Local Path |
| :--- | :--- | ---: | :--- | :--- |
| 2025 | Sharing data from the Human Tumor Atlas Network through standards, infrastructure and | 39 | [DOI](https://doi.org/10.1038/s41592-025-02643-0) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC12125965/) | `Oncology/cancer_genomics_evolution_atlases/Sharing data from the Human Tumor Atlas Network through standards, infrastructure and community engagement _ Nature Methods.html` |
| 2024 | Global loss of promoter–enhancer connectivity and rebalancing of gene expression duri | 26 | [DOI](https://doi.org/10.1038/s43018-024-00823-z) · [code](https://github.com/open2c/distiller-nf) | `Oncology/cancer_biology_epigenetics_metabolism/Global loss of promoter–enhancer connectivity and rebalancing of gene expression during early colorectal cancer carcinogenesis _ Nature Cancer.html` |
| 2025 | Deep Visual Proteomics reveals DNA replication stress as a hallmark of Signet Ring Ce | 15 | [DOI](https://doi.org/10.1101/2024.08.07.606985) · [OA](https://www.nature.com/articles/s41698-025-00819-7.pdf) · [code](https://github.com/zqfang/GSEApy) | `Oncology/oncology_ai_multimodal_prognostics/Deep Visual Proteomics reveals DNA replication stress as a hallmark of Signet Ring Cell Carcinoma _ bioRxiv.html` |
| 2026 | Rare k-mers reveal centromere haplogroups underlying human diversity and cancer trans | 9 | [DOI](https://doi.org/10.1101/2025.07.26.666712) · [OA](https://doi.org/10.1016/j.cell.2026.08.053) | `Oncology/cancer_genomics_evolution_atlases/Rare k-mers reveal centromere haplogroups underlying human diversity and cancer translocations _ bioRxiv.html` |
| - | Oncology Knowledge Base — Verified Literature, Extracted Ideas & Reproducibility Guid | 0 | [source](https://github.com/jvogan/motif) · [code](https://github.com/jvogan/motif) | `Oncology/ONCOLOGY_LITERATURE_SUMMARY.md` |
| 2026 | PULPO: Pipeline of understanding large-scale patterns of oncogenomic signatures | 0 | [DOI](https://doi.org/10.1101/2025.07.02.661487) · [OA](https://doi.org/10.1093/bioinformatics/btag118) · [code](https://github.com/OncologyHNJ/PULPO) | `Oncology/oncology_ai_multimodal_prognostics/PULPO_ Pipeline of understanding large-scale patterns of oncogenomic signatures _ bioRxiv.html` |
| - | oncoanalyser: Parameters | 0 | [source](https://nf-co.re/oncoanalyser/2.0.0/parameters/) · [code](https://github.com/nf-core/proposals) | `Oncology/oncology_ai_multimodal_prognostics/oncoanalyser_ Parameters.html` |
| 2025 | A multi-modal cell-free RNA language model for liquid biopsy applications | 0 | [DOI](https://doi.org/10.1101/2025.03.26.645557) | `Biomarker/A multi-modal cell-free RNA language model for liquid biopsy applications _ bioRxiv.html` |
| - | Welcome to TISCH 79 datasets 2,045,746 cells | 0 | [source](http://tisch1.comp-genomics.org/) | `Oncology/cancer_genomics_evolution_atlases/TISCH.html` |
| - | Cancer Science in On a Tear | 0 | [source](https://erictopol.substack.com/p/cancer-science-in-on-a-tear?publication_id=587835&post_id=151456278&isFreemail=true&triedRedirect=true) | `Oncology/oncology_ai_multimodal_prognostics/(5) Cancer Science in On a Tear - by Eric Topol - Ground Truths.html` |
| - | Welcome to TISCH 79 datasets 2,045,746 cells | 0 | [source](http://tisch1.comp-genomics.org/) | `singleCell/Oncology.html` |
| 2026 | Mass Spec Proteomics SIG: Kickoff Meeting | 0 | [source](https://nf-co.re/events/2026/sig_massspec-proteomics_kickoff) · [code](https://github.com/nf-core/website) | `DIA/Mass Spec Proteomics SIG_ Kickoff Meeting.html` |
| - | \| Curated Cancer Cell Atlas | 0 | [source](https://www.weizmann.ac.il/sites/3CA/) | `Oncology/cancer_genomics_evolution_atlases/_ Curated Cancer Cell Atlas.html` |
| 2023 | Decoding mTOR signalling heterogeneity in the tumour microenvironment using multiplex | 0 | [DOI](https://doi.org/10.1101/2023.12.30.573693) | `Oncology/oncology_ai_multimodal_prognostics/Decoding mTOR signalling heterogeneity in the tumour microenvironment using multiplexed imaging and graph convolutional networks _ bioRxiv.html` |
| - | quspec | 0 | - | `Statistics/notesBMJ/www-users.york.ac.uk/~mb55/quest/quspec.pdf` |
