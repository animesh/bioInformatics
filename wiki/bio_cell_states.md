# Cell Identity, Lineage & Plasticity

- **Pillar & Stage:** Basics of Biology · **4. Cells & Organs** (`idea`) · **Grounded Works:** **1061**
- **Core Question:** How do molecules organize into cells, tissues & brains?
- **What It Addresses:** Bulk tissue measurements average over heterogeneous cell types, transient progenitor bifurcations and transcriptional plasticity under perturbation.
- **First-Principles Mechanism:** Single-cell atlases (HCA/CELLxGENE), trajectory/pseudotime inference, deconvolution & CRISPR perturbation screens map cells as continuous dynamical manifolds.
- **Top Source Folders:** `singleCell` (329), `Spatial` (94), `variants` (83), `cOmics` (77), `Medicine` (61), `Batch` (27), `network` (26), `DIA` (22)

## Inter-Concept Scientific Connections

### Upstream Inputs & Calibrations
- `← co-addressed with` **[Chromatin, Enhancers & Splicing](./bio_gene_regulation.md)** — Empirically coupled across 289 co-addressed papers and 70 cross-concept citations. (*289 co-addressed papers · 70 cross-citations*)
- `← co-addressed with` **[Reproducible Pipelines & FAIR Data](./ml_data_engineering.md)** — Empirically coupled across 173 co-addressed papers and 51 cross-concept citations. (*173 co-addressed papers · 51 cross-citations*)
- `← builds` **[Proteome & Translation Dynamics](./bio_proteome_quant.md)** — Stoichiometric protein complexes constitute the physical machinery defining cell state. (*73 co-addressed papers · 148 cross-citations*)
- `← programs` **[Gene & Protein Regulatory Networks](./bio_regulatory_networks.md)** — Coordinated regulatory modules stabilize distinct cellular identities and lineage bifurcations. (*77 co-addressed papers · 118 cross-citations*)
- `← debiases batches` **[Noise, Batch & Compositional Bias](./ml_noise_bias.md)** — Batch integration prevents donor/protocol artifacts from masquerading as novel single-cell states. (*108 co-addressed papers · 75 cross-citations*)
- `← co-addressed with` **[Missing Data, FDR & Calibration](./ml_stats_uncertainty.md)** — Empirically coupled across 95 co-addressed papers and 41 cross-concept citations. (*95 co-addressed papers · 41 cross-citations*)
- `← co-addressed with` **[Evolution, Selection & Ancestry](./bio_evolution_ancestry.md)** — Empirically coupled across 60 co-addressed papers and 55 cross-concept citations. (*60 co-addressed papers · 55 cross-citations*)
- `← co-addressed with` **[PTM Signaling & Immunopeptidomics](./bio_ptm_signaling.md)** — Empirically coupled across 30 co-addressed papers and 46 cross-concept citations. (*30 co-addressed papers · 46 cross-citations*)
- `← fuels` **[Metabolism & Microbiome Ecology](./bio_metabolism_microbiome.md)** — Metabolic fluxes and microbial small molecules tune epigenetic and transcriptional cell states. (*28 co-addressed papers · 12 cross-citations*)

### Downstream Applications & Effects
- `→ assembles into` **[Spatial Tissue Architecture](./bio_spatial_tissue.md)** — Individual cell states self-organize into structured multicellular tissue microenvironments. (*121 co-addressed papers · 105 cross-citations*)
- `→ maps brain types` **[Brain, Neural Circuits & Behavior](./bio_neurobiology.md)** — Single-cell cortical atlases define vulnerable neuronal & glial subtypes in brain disease. (*104 co-addressed papers · 31 cross-citations*)
- `→ co-addressed with` **[Clinical LLMs, Explainability & Agents](./ml_reasoning_agents.md)** — Empirically coupled across 84 co-addressed papers and 51 cross-concept citations. (*84 co-addressed papers · 51 cross-citations*)
- `→ co-addressed with` **[Biomarkers, Risk & Drug Discovery ML](./ml_clinical_prediction.md)** — Empirically coupled across 51 co-addressed papers and 68 cross-concept citations. (*51 co-addressed papers · 68 cross-citations*)
- `→ co-addressed with` **[Immunity, Pathogens & Host Defense](./bio_immunity_pathogens.md)** — Empirically coupled across 64 co-addressed papers and 31 cross-concept citations. (*64 co-addressed papers · 31 cross-citations*)
- `→ escapes into` **[Cancer Evolution & Drug Resistance](./bio_cancer_evolution.md)** — Loss of lineage constraints and cell-state plasticity drive malignant tumor progression. (*56 co-addressed papers · 35 cross-citations*)

## Verbatim Evidence & Citations

> "Single-cell transcriptomics has transformed our ability to characterize cell states, but deep biological understanding requires more than a taxonomic …"
> — [Comprehensive Integration of Single-Cell Data](https://doi.org/10.1016/j.cell.2019.05.031) (Tim Stuart et al., 2019) · `OpenAlex Abstract` · local: `singleCell/Comprehensive Integration of Single-Cell Data - ScienceDirect.html`

> "Single-cell genomics can characterize cell identity and f…"
> — [Highly Parallel Genome-wide Expression Profiling of Individual Cells Using Nanoliter Droplets](https://doi.org/10.1016/j.cell.2015.05.002) (Evan Z. Macosko et al., 2015) · `OpenAlex Abstract` · local: `singleCell/Highly Parallel Genome-wide Expression Profiling of Individual Cells Using Nanoliter Droplets - ScienceDirect.html`

> "Current methods for inferring population structure from genetic data do not provide formal significance tests for population differentiation. We discuss an approach to studying population structure (principal components analysis) that was first applied to genetic data by Cavalli-Sforza and colleagues."
> — [Population Structure and Eigenanalysis](https://doi.org/10.1371/journal.pgen.0020190) (Nick Patterson et al., 2006) · `OpenAlex Abstract` · local: `Ancestry/Population Structure and Eigenanalysis _ PLOS Genetics.html`

> "To explore the distinct genotypic and phenotypic states of melanoma tumors, we applied single-cell RNA sequencing (RNA-seq) to 4645 single cells isolated from 19 patients, profiling malignant, immu..."
> — [Dissecting the multicellular ecosystem of metastatic melanoma by single-cell RNA-seq](https://doi.org/10.1126/science.aad0501) (Itay Tirosh et al., 2016) · `OpenAlex Abstract` · local: `singleCell/Dissecting the multicellular ecosystem of metastatic melanoma by single-cell RNA-seq.html`

> "Current data demonstrate a substantial role for regulatory processes occurring after mRNA is made — that is, post-transcriptional, translational and protein degradation regulation — in controlling steady-state protein abundances. Intriguing observations are also emerging in relation to cells following perturbation, single-cell studies and the apparent evolutionary conservation of protein and mRNA abundances."
> — [Insights into the regulation of protein abundance from proteomic and transcriptomic analyses](https://doi.org/10.1038/nrg3185) (Vogel, Christine et al., 2012) · `OpenAlex Abstract` · local: `proteomics/Insights into the regulation of protein abundance from proteomic and transcriptomic analyses _ Nature Reviews Genetics.html`

> "We performed molecular clustering using data on chromosome-arm-level aneuploidy, DNA hypermethylation, mRNA, and miRNA expression levels and reverse-phase protein arrays, of which all, except for aneuploidy, revealed clustering primarily organized by histology, tissue type, or anatomic origin."
> — [Cell-of-Origin Patterns Dominate the Molecular Classification of 10,000 Tumors from 33 Types of Cancer](https://doi.org/10.1016/j.cell.2018.03.022) (Katherine A. Hoadley et al., 2018) · `OpenAlex Abstract` · local: `variants/cancer_somatic_variants/Cell-of-Origin Patterns Dominate the Molecular Classification of 10,000 Tumors from 33 Types of Cancer_ Cell.html`

> "We performed molecular clustering using data on chromosome-arm-level aneuploidy, DNA hypermethylation, mRNA, and miRNA expression levels and reverse-phase protein arrays, of which all, except for aneuploidy, revealed clustering primarily organized by histology, tissue type, or anatomic origin."
> — [Cell-of-Origin Patterns Dominate the Molecular Classification of 10,000 Tumors from 33 Types of Cancer](https://doi.org/10.1016/j.cell.2018.03.022) (Katherine A. Hoadley et al., 2018) · `OpenAlex Abstract` · local: `cOmics/Cell-of-Origin Patterns Dominate the Molecular Classification of 10,000 Tumors from 33 Types of Cancer_ Cell.html`

> "Genomic analysis suggests that the differentiation of genetically modern humans may have started as early as 100,000–120,000 years ago. The history of human population size is important for understanding human evolution."
> — [Inference of human population history from individual whole-genome sequences](https://doi.org/10.1038/nature10231) (Li, Heng et al., 2011) · `OpenAlex Abstract` · local: `Ancestry/Inference of human population history from individual whole-genome sequences _ Nature.html`

> "AbstractSingle‐cell RNA‐seq has enabled gene expression to be studied at an unprecedented resolution. The promise of this technology is attracting a growing user base for single‐cell analysis metho..."
> — [Current best practices in single‐cell RNA‐seq analysis: a tutorial | Molecular Systems Biology](https://doi.org/10.15252/msb.20188746) (Malte D. Luecken et al., 2019) · `OpenAlex Abstract` · local: `singleCell/Current best practices in single‐cell RNA‐seq analysis_ a tutorial _ Molecular Systems Biology.html`

> "Using burgeoning single-cell sequencing data, we have constructed a foundation model for single-cell biology, scGPT, based on a generative pretrained transformer across a repository of over 33 million cells. Our findings illustrate that scGPT effectively distills critical biological insights concerning genes and cells."
> — [scGPT: toward building a foundation model for single-cell multi-omics using generative AI](https://doi.org/10.1038/s41592-024-02201-0) (Cui, Haotian et al., 2024) · `OpenAlex Abstract` · local: `singleCell/scGPT_ toward building a foundation model for single-cell multi-omics using generative AI _ Nature Methods.html`

## Top Grounded Literature & Code

| Year | Title | Citations | Verified Source / OA / Code | Local Path |
| :--- | :--- | ---: | :--- | :--- |
| 2019 | Comprehensive Integration of Single-Cell Data | 15411 | [DOI](https://doi.org/10.1016/j.cell.2019.05.031) · [OA](https://www.cell.com/article/S0092867419305598/pdf) · [code](https://github.com/satijalab/seurat) | `singleCell/Comprehensive Integration of Single-Cell Data - ScienceDirect.html` |
| 2015 | Highly Parallel Genome-wide Expression Profiling of Individual Cells Using Nanoliter  | 7428 | [DOI](https://doi.org/10.1016/j.cell.2015.05.002) · [OA](https://www.cell.com/article/S0092867415005498/pdf) | `singleCell/Highly Parallel Genome-wide Expression Profiling of Individual Cells Using Nanoliter Droplets - ScienceDirect.html` |
| 2006 | Population Structure and Eigenanalysis | 5685 | [DOI](https://doi.org/10.1371/journal.pgen.0020190) · [OA](https://journals.plos.org/plosgenetics/article/file?id=10.1371/journal.pgen.0020190&type=printable) | `Ancestry/Population Structure and Eigenanalysis _ PLOS Genetics.html` |
| 2016 | Dissecting the multicellular ecosystem of metastatic melanoma by single-cell RNA-seq | 5146 | [DOI](https://doi.org/10.1126/science.aad0501) · [OA](https://science.sciencemag.org/content/sci/352/6282/189.full.pdf) | `singleCell/Dissecting the multicellular ecosystem of metastatic melanoma by single-cell RNA-seq.html` |
| 2012 | Insights into the regulation of protein abundance from proteomic and transcriptomic a | 4886 | [DOI](https://doi.org/10.1038/nrg3185) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC3654667/) | `proteomics/Insights into the regulation of protein abundance from proteomic and transcriptomic analyses _ Nature Reviews Genetics.html` |
| 2018 | Cell-of-Origin Patterns Dominate the Molecular Classification of 10,000 Tumors from 3 | 2938 | [DOI](https://doi.org/10.1016/j.cell.2018.03.022) · [OA](https://www.cell.com/article/S0092867418303027/pdf) · [code](https://bioconductor.org/packages/ConsensusClusterPlus.html) | `variants/cancer_somatic_variants/Cell-of-Origin Patterns Dominate the Molecular Classification of 10,000 Tumors from 33 Types of Cancer_ Cell.html` |
| 2018 | Cell-of-Origin Patterns Dominate the Molecular Classification of 10,000 Tumors from 3 | 2938 | [DOI](https://doi.org/10.1016/j.cell.2018.03.022) · [OA](https://www.cell.com/article/S0092867418303027/pdf) · [code](https://bioconductor.org/packages/ConsensusClusterPlus/) | `cOmics/Cell-of-Origin Patterns Dominate the Molecular Classification of 10,000 Tumors from 33 Types of Cancer_ Cell.html` |
| 2011 | Inference of human population history from individual whole-genome sequences | 2795 | [DOI](https://doi.org/10.1038/nature10231) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC3154645/) · [code](https://github.com/lh3/psmc) | `Ancestry/Inference of human population history from individual whole-genome sequences _ Nature.html` |
| 2019 | Current best practices in single‐cell RNA‐seq analysis: a tutorial \| Molecular Syste | 2575 | [DOI](https://doi.org/10.15252/msb.20188746) · [OA](https://onlinelibrary.wiley.com/doi/pdfdirect/10.15252/msb.20188746) · [code](https://github.com/theislab/single-cell-tutorial) | `singleCell/Current best practices in single‐cell RNA‐seq analysis_ a tutorial _ Molecular Systems Biology.html` |
| 2024 | scGPT: toward building a foundation model for single-cell multi-omics using generativ | 2241 | [DOI](https://doi.org/10.1038/s41592-024-02201-0) · [OA](https://www.biorxiv.org/content/biorxiv/early/2023/07/02/2023.04.30.538439.full.pdf) · [code](https://github.com/JackieHanLab/TOSICA) | `singleCell/scGPT_ toward building a foundation model for single-cell multi-omics using generative AI _ Nature Methods.html` |
| 2017 | Computational correction of copy number effect improves specificity of CRISPR–Cas9 es | 1885 | [DOI](https://doi.org/10.1038/ng.3984) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC5709193/) | `depMap/Computational correction of copy number effect improves specificity of CRISPR–Cas9 essentiality screens in cancer cells _ Nature Genetics.html` |
| 2023 | Transfer learning enables predictions in network biology | 1851 | [DOI](https://doi.org/10.1038/s41586-023-06139-9) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC10949956/pdf/nihms-1971443.pdf) · [code](https://huggingface.co/ctheodoris/Geneformer) | `network/Transfer learning enables predictions in network biology _ Nature.html` |
| 2023 | Transfer learning enables predictions in network biology | 1851 | [DOI](https://doi.org/10.1038/s41586-023-06139-9) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC10949956/pdf/nihms-1971443.pdf) · [code](https://huggingface.co/ctheodoris/Geneformer) | `cOmics/Transfer learning enables predictions in network biology _ Nature.html` |
| 2022 | Cell2location maps fine-grained cell types in spatial transcriptomics | 1507 | [DOI](https://doi.org/10.1038/s41587-021-01139-4) · [OA](https://www.biorxiv.org/content/biorxiv/early/2020/11/17/2020.11.15.378125.full.pdf) · [code](https://github.com/dmcable/RCTD) | `Spatial/Cell2location maps fine-grained cell types in spatial transcriptomics _ Nature Biotechnology.html` |
| 2023 | Methods and applications for single-cell and spatial multi-omics | 1449 | [DOI](https://doi.org/10.1038/s41576-023-00580-2) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC9979144/pdf/41576_2023_Article_580.pdf) | `singleCell/Methods and applications for single-cell and spatial multi-omics _ Nature Reviews Genetics.html` |
