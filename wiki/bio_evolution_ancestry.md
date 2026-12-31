# Evolution, Selection & Ancestry

- **Pillar & Stage:** Basics of Biology · **1. DNA & Evolution** (`idea`) · **Grounded Works:** **692**
- **Core Question:** What is written in the genome & shaped by evolution?
- **What It Addresses:** Neutral drift, demographic bottlenecks and population stratification confound which genes are truly essential vs. population-specific.
- **First-Principles Mechanism:** Population allele catalogs (gnomAD), ancient DNA, phylogenetic orthology & mutational constraint isolate sequences under purifying selection.
- **Top Source Folders:** `variants` (264), `Ancestry` (99), `Medicine` (47), `phylogeny` (28), `GWAS` (25), `genomics` (22), `microbiome` (20), `neuro` (16)

## Inter-Concept Scientific Connections

### Upstream Inputs & Calibrations
- `← measures` **[Genome Assembly & Variant Calling](./bio_genome_variation.md)** — Resolved haplotypes and variant catalogs quantify divergence, constraint and ancestry structure. (*106 co-addressed papers · 110 cross-citations*)

### Downstream Applications & Effects
- `→ co-addressed with` **[Complex Traits, Rare Disease & Aging](./bio_complex_aging.md)** — Empirically coupled across 172 co-addressed papers and 160 cross-concept citations. (*172 co-addressed papers · 160 cross-citations*)
- `→ supervises` **[Sequence & 3D Foundation Models](./ml_sequence_structure_ai.md)** — Evolutionary MSA and purifying constraint supervise DNA/protein language model representations. (*64 co-addressed papers · 79 cross-citations*)
- `→ conserves` **[Chromatin, Enhancers & Splicing](./bio_gene_regulation.md)** — Purifying selection highlights evolutionarily conserved enhancers, promoters and splice sites. (*84 co-addressed papers · 48 cross-citations*)
- `→ co-addressed with` **[Cell Identity, Lineage & Plasticity](./bio_cell_states.md)** — Empirically coupled across 60 co-addressed papers and 55 cross-concept citations. (*60 co-addressed papers · 55 cross-citations*)
- `→ co-addressed with` **[Brain, Neural Circuits & Behavior](./bio_neurobiology.md)** — Empirically coupled across 66 co-addressed papers and 25 cross-concept citations. (*66 co-addressed papers · 25 cross-citations*)

## Verbatim Evidence & Citations

> "SAMtools and BCFtools are widely used programs for processing and analysing high-throughput sequencing data."
> — [Twelve years of SAMtools and BCFtools](https://doi.org/10.1093/gigascience/giab008) (Danecek, Petr et al., 2021) · `OpenAlex Abstract` · local: `variants/variant_calling_benchmarking/Twelve years of SAMtools and BCFtools _ GigaScience _ Oxford Academic.html`

> "We outline a simple and effective method for performing normalization and show dramatically improved results for inferring differential expression in simulated and publicly available data sets."
> — [A scaling normalization method for differential expression analysis of RNA-seq data](https://doi.org/10.1186/gb-2010-11-3-r25) (Robinson, Mark D et al., 2010) · `OpenAlex Abstract` · local: `Norm/A scaling normalization method for differential expression analysis of RNA-seq data _ Genome Biology _ Full Text.html`

> "An updated version of DIAMOND uses improved algorithmic procedures and a customized high-performance computing framework to make seemingly prohibitive large-scale protein sequence alignments feasible."
> — [Sensitive protein alignments at tree-of-life scale using DIAMOND](https://doi.org/10.1038/s41592-021-01101-x) (Buchfink, Benjamin et al., 2021) · `OpenAlex Abstract` · local: `phylogeny/Sensitive protein alignments at tree-of-life scale using DIAMOND _ Nature Methods.html`

> "Current methods for inferring population structure from genetic data do not provide formal significance tests for population differentiation. We discuss an approach to studying population structure (principal components analysis) that was first applied to genetic data by Cavalli-Sforza and colleagues."
> — [Population Structure and Eigenanalysis](https://doi.org/10.1371/journal.pgen.0020190) (Nick Patterson et al., 2006) · `OpenAlex Abstract` · local: `Ancestry/Population Structure and Eigenanalysis _ PLOS Genetics.html`

> "Current data demonstrate a substantial role for regulatory processes occurring after mRNA is made — that is, post-transcriptional, translational and protein degradation regulation — in controlling steady-state protein abundances. Intriguing observations are also emerging in relation to cells following perturbation, single-cell studies and the apparent evolutionary conservation of protein and mRNA abundances."
> — [Insights into the regulation of protein abundance from proteomic and transcriptomic analyses](https://doi.org/10.1038/nrg3185) (Vogel, Christine et al., 2012) · `OpenAlex Abstract` · local: `proteomics/Insights into the regulation of protein abundance from proteomic and transcriptomic analyses _ Nature Reviews Genetics.html`

> "We developed the Genomic Regions Enrichment of Annotations Tool (GREAT) to analyze the functional significance of cis-regulatory regions identified by localized measurements of DNA binding events across an entire genome."
> — [GREAT improves functional interpretation of cis-regulatory regions](https://doi.org/10.1038/nbt.1630) (McLean, Cory Y et al., 2010) · `OpenAlex Abstract` · local: `variants/functional_genomics_rna_splicing/GREAT improves functional interpretation of cis-regulatory regions _ Nature Biotechnology.html`

> "To this end, we use unsupervised learning to train a deep contextual language model on 86 billion amino acids across 250 million protein sequences spanning evolutionary diversity. The resulting model contains information about biological properties in its representations."
> — [Biological structure and function emerge from scaling unsupervised learning to 250 million protein sequences](https://doi.org/10.1073/pnas.2016239118) (Alexander Rives et al., 2021) · `OpenAlex Abstract` · local: `proteomics/Biological structure and function emerge from scaling unsupervised learning to 250 million protein sequences _ PNAS.html`

> "Diverse genetic, epigenetic, and developmental programs drive glioblastoma, an incurable and poorly understood tumor, but their precise characterizati…"
> — [An Integrative Model of Cellular States, Plasticity, and Genetics for Glioblastoma](https://doi.org/10.1016/j.cell.2019.06.024) (Cyril Neftel et al., 2019) · `OpenAlex Abstract` · local: `Oncology/cancer_biology_epigenetics_metabolism/An Integrative Model of Cellular States, Plasticity, and Genetics for Glioblastoma - ScienceDirect.html`

> "We present a suite of methods for learning about population mixtures, implemented in a software"
> — [Ancient Admixture in Human History](https://doi.org/10.1534/genetics.112.145037) (Patterson, Nick et al., 2012) · `OpenAlex Abstract` · local: `Ancestry/Ancient Admixture in Human History _ Genetics _ Oxford Academic.html`

> "In this paper we describe MUMmer4, a substantially improved version of MUMmer that addresses genome size constraints by changing the 32-bit suffix tree data structure at the core of MUMmer to a 48-bit suffix array, and that offers improved speed through parallel processing of input query sequences."
> — [MUMmer4: A fast and versatile genome alignment system](https://doi.org/10.1371/journal.pcbi.1005944) (Guillaume Marçais et al., 2018) · `OpenAlex Abstract` · local: `variants/variant_calling_benchmarking/MUMmer4_ A fast and versatile genome alignment system _ PLOS Computational Biology.html`

## Top Grounded Literature & Code

| Year | Title | Citations | Verified Source / OA / Code | Local Path |
| :--- | :--- | ---: | :--- | :--- |
| 2021 | Twelve years of SAMtools and BCFtools | 18093 | [DOI](https://doi.org/10.1093/gigascience/giab008) · [OA](https://academic.oup.com/gigascience/article-pdf/10/2/giab008/36332246/giab008.pdf) · [code](https://github.com/samtools/samtools) | `variants/variant_calling_benchmarking/Twelve years of SAMtools and BCFtools _ GigaScience _ Oxford Academic.html` |
| 2010 | A scaling normalization method for differential expression analysis of RNA-seq data | 8322 | [DOI](https://doi.org/10.1186/gb-2010-11-3-r25) · [OA](https://genomebiology.biomedcentral.com/counter/pdf/10.1186/gb-2010-11-3-r25) · [code](https://cran.r-project.org/package=statmod) | `Norm/A scaling normalization method for differential expression analysis of RNA-seq data _ Genome Biology _ Full Text.html` |
| 2021 | Sensitive protein alignments at tree-of-life scale using DIAMOND | 5758 | [DOI](https://doi.org/10.1038/s41592-021-01101-x) · [OA](https://www.nature.com/articles/s41592-021-01101-x.pdf) · [code](https://github.com/bbuchfink/diamond) | `phylogeny/Sensitive protein alignments at tree-of-life scale using DIAMOND _ Nature Methods.html` |
| 2006 | Population Structure and Eigenanalysis | 5685 | [DOI](https://doi.org/10.1371/journal.pgen.0020190) · [OA](https://journals.plos.org/plosgenetics/article/file?id=10.1371/journal.pgen.0020190&type=printable) | `Ancestry/Population Structure and Eigenanalysis _ PLOS Genetics.html` |
| 2012 | Insights into the regulation of protein abundance from proteomic and transcriptomic a | 4886 | [DOI](https://doi.org/10.1038/nrg3185) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC3654667/) | `proteomics/Insights into the regulation of protein abundance from proteomic and transcriptomic analyses _ Nature Reviews Genetics.html` |
| 2010 | GREAT improves functional interpretation of cis-regulatory regions | 4880 | [DOI](https://doi.org/10.1038/nbt.1630) · [OA](https://www.ncbi.nlm.nih.gov/pmc/articles/4840234) | `variants/functional_genomics_rna_splicing/GREAT improves functional interpretation of cis-regulatory regions _ Nature Biotechnology.html` |
| 2021 | Biological structure and function emerge from scaling unsupervised learning to 250 mi | 4212 | [DOI](https://doi.org/10.1073/pnas.2016239118) · [code](https://github.com/facebookresearch/esm) | `proteomics/Biological structure and function emerge from scaling unsupervised learning to 250 million protein sequences _ PNAS.html` |
| 2019 | An Integrative Model of Cellular States, Plasticity, and Genetics for Glioblastoma | 3005 | [DOI](https://doi.org/10.1016/j.cell.2019.06.024) · [OA](https://www.cell.com/article/S0092867419306877/pdf) | `Oncology/cancer_biology_epigenetics_metabolism/An Integrative Model of Cellular States, Plasticity, and Genetics for Glioblastoma - ScienceDirect.html` |
| 2012 | Ancient Admixture in Human History | 2919 | [DOI](https://doi.org/10.1534/genetics.112.145037) · [OA](https://www.genetics.org/content/genetics/192/3/1065.full.pdf) | `Ancestry/Ancient Admixture in Human History _ Genetics _ Oxford Academic.html` |
| 2018 | MUMmer4: A fast and versatile genome alignment system | 2882 | [DOI](https://doi.org/10.1371/journal.pcbi.1005944) · [OA](https://journals.plos.org/ploscompbiol/article/file?id=10.1371/journal.pcbi.1005944&type=printable) · [code](https://github.com/y-256/libdivsufsort) | `variants/variant_calling_benchmarking/MUMmer4_ A fast and versatile genome alignment system _ PLOS Computational Biology.html` |
| 2011 | Inference of human population history from individual whole-genome sequences | 2795 | [DOI](https://doi.org/10.1038/nature10231) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC3154645/) · [code](https://github.com/lh3/psmc) | `Ancestry/Inference of human population history from individual whole-genome sequences _ Nature.html` |
| 2023 | Mathematical discoveries from program search with large language models | 2537 | [DOI](https://doi.org/10.1038/s41586-023-06924-6) · [OA](https://www.nature.com/articles/s41586-023-06924-6_reference.pdf) · [code](https://github.com/google-deepmind/funsearch) | `LLM/Mathematical discoveries from program search with large language models _ Nature.html` |
| 2018 | A brief introduction to mixed effects modelling and multi-model inference in ecology | 2536 | [DOI](https://doi.org/10.7717/peerj.4794) · [code](https://cran.r-project.org/package=sjPlot) | `diffExpr/A brief introduction to mixed effects modelling and multi-model inference in ecology [PeerJ].html` |
| 2018 | A brief introduction to mixed effects modelling and multi-model inference in ecology | 2536 | [DOI](https://doi.org/10.7717/peerj.4794) · [code](https://cran.r-project.org/package=sjPlot) | `Statistics/A brief introduction to mixed effects modelling and multi-model inference in ecology [PeerJ].html` |
| 2021 | Genome-wide association studies | 2466 | [DOI](https://doi.org/10.1038/s43586-021-00056-9) · [OA](https://www.nature.com/articles/s43586-021-00056-9.pdf) · [code](https://github.com/genetics-statistics/GEMMA) | `GWAS/polygenic_scores_screening/Genome-wide association studies _ Nature Reviews Methods Primers.html` |
