# Genome Assembly & Variant Calling

- **Pillar & Stage:** Basics of Biology · **1. DNA & Evolution** (`idea`) · **Grounded Works:** **588**
- **Core Question:** What is written in the genome & shaped by evolution?
- **What It Addresses:** Linear haploid genomes omit complex repeats while sequencing errors and low-allele-fraction mosaicism distort genetic calls.
- **First-Principles Mechanism:** Telomere-to-telomere assemblies (T2T-CHM13), pangenome graphs (HPRC), deep variant callers (DeepVariant/GATK) & GIAB benchmarks resolve true sequence variation.
- **Top Source Folders:** `variants` (389), `genomics` (56), `Medicine` (17), `proteogenomics` (15), `Colab Notebooks` (14), `microbiome` (8), `transcriptomics` (8), `singleCell` (7)

## Inter-Concept Scientific Connections

### Upstream Inputs & Calibrations
- `← standardizes` **[Reproducible Pipelines & FAIR Data](./ml_data_engineering.md)** — Containerized Nextflow/GIAB pipelines standardize reproducible genome assembly and variant calling. (*113 co-addressed papers · 17 cross-citations*)

### Downstream Applications & Effects
- `→ measures` **[Evolution, Selection & Ancestry](./bio_evolution_ancestry.md)** — Resolved haplotypes and variant catalogs quantify divergence, constraint and ancestry structure. (*106 co-addressed papers · 110 cross-citations*)
- `→ alters` **[Chromatin, Enhancers & Splicing](./bio_gene_regulation.md)** — Genetic variants disrupt transcription factor motifs, chromatin accessibility and splice junctions. (*108 co-addressed papers · 28 cross-citations*)
- `→ co-addressed with` **[Complex Traits, Rare Disease & Aging](./bio_complex_aging.md)** — Empirically coupled across 68 co-addressed papers and 23 cross-concept citations. (*68 co-addressed papers · 23 cross-citations*)
- `→ detects clones` **[Cancer Evolution & Drug Resistance](./bio_cancer_evolution.md)** — High-sensitivity somatic calling tracks subclonal cancer drivers and mosaicism. (*28 co-addressed papers · 23 cross-citations*)

## Verbatim Evidence & Citations

> "SAMtools and BCFtools are widely used programs for processing and analysing high-throughput sequencing data."
> — [Twelve years of SAMtools and BCFtools](https://doi.org/10.1093/gigascience/giab008) (Danecek, Petr et al., 2021) · `OpenAlex Abstract` · local: `variants/variant_calling_benchmarking/Twelve years of SAMtools and BCFtools _ GigaScience _ Oxford Academic.html`

> "SnpEff ------ Documentation http://snpeff.sourceforge.net/ Enjoy! Pablo Cingolani To build SnpEff for Spritz: 1."
> — [SnpEff: Genetic variant annotation and functional effect prediction toolbox (local repository)](https://doi.org/10.4161/fly.19695) (Pablo Cingolani, 2012) · `OpenAlex Abstract` · local: `variants/SnpEff`

> "Since its initial release in 2000, the human reference genome has covered only the euchromatic fraction of the genome, leaving important heterochromatic regions unfinished."
> — [The complete sequence of a human genome](https://doi.org/10.1126/science.abj6987) (Sergey Nurk et al., 2022) · `OpenAlex Abstract` · local: `genomics/The complete sequence of a human genome.html`

> "In this paper we describe MUMmer4, a substantially improved version of MUMmer that addresses genome size constraints by changing the 32-bit suffix tree data structure at the core of MUMmer to a 48-bit suffix array, and that offers improved speed through parallel processing of input query sequences."
> — [MUMmer4: A fast and versatile genome alignment system](https://doi.org/10.1371/journal.pcbi.1005944) (Guillaume Marçais et al., 2018) · `OpenAlex Abstract` · local: `variants/variant_calling_benchmarking/MUMmer4_ A fast and versatile genome alignment system _ PLOS Computational Biology.html`

> "We developed CERES, a computational method to estimate gene-dependency levels from CRISPR–Cas9 essentiality screens while accounting for the copy number–specific effect. In our efforts to define a cancer dependency map, we performed genome-scale CRISPR–Cas9 essentiality screens across 342 cancer cell lines and applied CERES to this data set."
> — [Computational correction of copy number effect improves specificity of CRISPR–Cas9 essentiality screens in cancer cells](https://doi.org/10.1038/ng.3984) (Meyers, Robin M et al., 2017) · `OpenAlex Abstract` · local: `depMap/Computational correction of copy number effect improves specificity of CRISPR–Cas9 essentiality screens in cancer cells _ Nature Genetics.html`

> "Using our draft pangenome to analyse short-read data reduced small variant discovery errors by 34% and increased the number of structural variants detected&nbsp;per haplotype by 104% compared with GRCh38-based workflows, which enabled the typing of the vast majority of structural variant alleles per sample."
> — [A draft human pangenome reference](https://doi.org/10.1038/s41586-023-05896-x) (Liao, Wen-Wei et al., 2023) · `OpenAlex Abstract` · local: `variants/structural_variants_pangenomes/A draft human pangenome reference _ Nature.html`

> "Recent research into structural variants (SVs) has established their importance to medicine and molecular biology, elucidating their role in various diseases, regulation of gene expression, ethnic diversity, and large-scale chromosome evolution—giving ..."
> — [Structural variant calling: the long and the short of it](https://doi.org/10.1186/s13059-019-1828-7) (Medhat Mahmoud et al., 2019) · `OpenAlex Abstract` · local: `variants/structural_variants_pangenomes/Structural variant calling_ the long and the short of it - PMC.html`

> "<p>Long-read and strand-specific sequencing technologies together facilitate the de novo assembly of high-quality haplotype-resolved human genomes without parent–child trio data. We present 64 assembled haplotypes from 32 diverse human genomes."
> — [Haplotype-resolved diverse human genomes and integrated analysis of structural variation](https://doi.org/10.1126/science.abf7117) (Peter Ebert et al., 2021) · `OpenAlex Abstract` · local: `genomics/Haplotype-resolved diverse human genomes and integrated analysis of structural variation _ Science.html`

> "This 24% increase in estimated heritability is largely due to resolving incomplete linkage disequilibrium through the inclusion of additional causal structural variants identified using the graph pangenome."
> — [Graph pangenome captures missing heritability and empowers tomato breeding](https://doi.org/10.1038/s41586-022-04808-9) (Zhou, Yao et al., 2022) · `OpenAlex Abstract` · local: `variants/gwas_population_genetics/Graph pangenome captures missing heritability and empowers tomato breeding _ Nature.html`

> "Deploying this framework to 9,873 cancers representing 33 human cancer types from The Cancer Genome Atlas6 revealed a set of 21 copy number signatures that explain the copy number patterns of 97% of samples. Seventeen copy number signatures were attributed to biological phenomena of whole-genome doubling, aneuploidy, loss of heterozygosity, homologous recombination deficiency, chromothripsis and haploidization."
> — [Signatures of copy number alterations in human cancer](https://doi.org/10.1038/s41586-022-04738-6) (Steele, Christopher D. et al., 2022) · `OpenAlex Abstract` · local: `Medicine/oncology_immunology/Signatures of copy number alterations in human cancer _ Nature.html`

## Top Grounded Literature & Code

| Year | Title | Citations | Verified Source / OA / Code | Local Path |
| :--- | :--- | ---: | :--- | :--- |
| 2021 | Twelve years of SAMtools and BCFtools | 18093 | [DOI](https://doi.org/10.1093/gigascience/giab008) · [OA](https://academic.oup.com/gigascience/article-pdf/10/2/giab008/36332246/giab008.pdf) · [code](https://github.com/samtools/samtools) | `variants/variant_calling_benchmarking/Twelve years of SAMtools and BCFtools _ GigaScience _ Oxford Academic.html` |
| 2012 | SnpEff: Genetic variant annotation and functional effect prediction toolbox (local re | 13500 | [DOI](https://doi.org/10.4161/fly.19695) · [OA](https://www.tandfonline.com/doi/pdf/10.4161/fly.19695?needAccess=true&role=button) · [code](https://github.com/pcingola/SnpEff) | `variants/SnpEff` |
| 2022 | The complete sequence of a human genome | 3612 | [DOI](https://doi.org/10.1126/science.abj6987) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC9186530/) · [code](https://github.com/marbl/CHM13) | `genomics/The complete sequence of a human genome.html` |
| 2018 | MUMmer4: A fast and versatile genome alignment system | 2882 | [DOI](https://doi.org/10.1371/journal.pcbi.1005944) · [OA](https://journals.plos.org/ploscompbiol/article/file?id=10.1371/journal.pcbi.1005944&type=printable) · [code](https://github.com/y-256/libdivsufsort) | `variants/variant_calling_benchmarking/MUMmer4_ A fast and versatile genome alignment system _ PLOS Computational Biology.html` |
| 2017 | Computational correction of copy number effect improves specificity of CRISPR–Cas9 es | 1885 | [DOI](https://doi.org/10.1038/ng.3984) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC5709193/) | `depMap/Computational correction of copy number effect improves specificity of CRISPR–Cas9 essentiality screens in cancer cells _ Nature Genetics.html` |
| 2023 | A draft human pangenome reference | 1419 | [DOI](https://doi.org/10.1038/s41586-023-05896-x) · [OA](https://www.nature.com/articles/s41586-023-05896-x.pdf) · [code](https://github.com/human-pangenomics/hpp_production_workflows) | `variants/structural_variants_pangenomes/A draft human pangenome reference _ Nature.html` |
| 2019 | Structural variant calling: the long and the short of it | 902 | [DOI](https://doi.org/10.1186/s13059-019-1828-7) · [OA](https://genomebiology.biomedcentral.com/track/pdf/10.1186/s13059-019-1828-7) · [code](https://bitbucket.org/xianfan/hybridassemblysv) | `variants/structural_variants_pangenomes/Structural variant calling_ the long and the short of it - PMC.html` |
| 2021 | Haplotype-resolved diverse human genomes and integrated analysis of structural variat | 778 | [DOI](https://doi.org/10.1126/science.abf7117) · [OA](https://europepmc.org/articles/PMC8026704) | `genomics/Haplotype-resolved diverse human genomes and integrated analysis of structural variation _ Science.html` |
| 2022 | Graph pangenome captures missing heritability and empowers tomato breeding | 595 | [DOI](https://doi.org/10.1038/s41586-022-04808-9) · [OA](https://www.nature.com/articles/s41586-022-04808-9.pdf) · [code](https://github.com/PacificBiosciences/pbsv) | `variants/gwas_population_genetics/Graph pangenome captures missing heritability and empowers tomato breeding _ Nature.html` |
| 2022 | Signatures of copy number alterations in human cancer | 572 | [DOI](https://doi.org/10.1038/s41586-022-04738-6) · [OA](https://www.nature.com/articles/s41586-022-04738-6.pdf) · [code](https://github.com/VanLoo-lab/ascat) | `Medicine/oncology_immunology/Signatures of copy number alterations in human cancer _ Nature.html` |
| 2022 | The Human Pangenome Project: a global resource to map genomic diversity | 567 | [DOI](https://doi.org/10.1038/s41586-022-04601-8) · [OA](https://www.nature.com/articles/s41586-022-04601-8.pdf) · [code](https://github.com/pangenome/pggb) | `variants/structural_variants_pangenomes/The Human Pangenome Project_ a global resource to map genomic diversity _ Nature.html` |
| 2005 | The fragment assembly string graph | 522 | [DOI](https://doi.org/10.1093/bioinformatics/bti1114) | `variants/structural_variants_pangenomes/fragment assembly string graph _ Bioinformatics _ Oxford Academic.html` |
| 2022 | The sequences of 150,119 genomes in the UK Biobank | 512 | [DOI](https://doi.org/10.1038/s41586-022-04965-x) · [OA](https://www.nature.com/articles/s41586-022-04965-x.pdf) · [code](https://github.com/DecodeGenetics/BamQC) | `variants/gwas_population_genetics/The sequences of 150,119 genomes in the UK Biobank _ Nature.html` |
| 2021 | Chronos: a cell population dynamics model of CRISPR experiments that improves inferen | 481 | [DOI](https://doi.org/10.1186/s13059-021-02540-7) · [OA](https://genomebiology.biomedcentral.com/track/pdf/10.1186/s13059-021-02540-7) · [code](https://github.com/broadinstitute/chronos) | `depMap/Chronos_ a cell population dynamics model of CRISPR experiments that improves inference of gene fitness effects _ Genome Biology _ Full Text.html` |
| 2023 | Telomere-to-telomere assembly of diploid chromosomes with Verkko | 471 | [DOI](https://doi.org/10.1038/s41587-023-01662-6) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC10427740/pdf/nihms-1878337.pdf) · [code](https://github.com/marbl/verkko) | `variants/structural_variants_pangenomes/Telomere-to-telomere assembly of diploid chromosomes with Verkko _ Nature Biotechnology.html` |
