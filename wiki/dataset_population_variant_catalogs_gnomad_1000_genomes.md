# Population Variant Catalogs (gnomAD / 1000 Genomes)

- **Pillar & Stage:** Basics of Biology · **1. DNA & Evolution** (`dataset`) · **Grounded Works:** **140**
- **Core Question:** What is written in the genome & shaped by evolution?
- **What It Addresses:** Benchmark & reference resource anchoring 'Evolution, Selection & Ancestry'.
- **First-Principles Mechanism:** Canonical benchmark/atlas referenced by 140 works, anchored to 'Evolution, Selection & Ancestry'.
- **Top Source Folders:** `variants` (94), `Medicine` (17), `GWAS` (8), `Ancestry` (6), `genomics` (5), `proteogenomics` (4), `SiB-R` (1), `singleCell` (1)

## Verbatim Evidence & Citations

> "SAMtools and BCFtools are widely used programs for processing and analysing high-throughput sequencing data."
> — [Twelve years of SAMtools and BCFtools](https://doi.org/10.1093/gigascience/giab008) (Danecek, Petr et al., 2021) · `OpenAlex Abstract` · local: `variants/variant_calling_benchmarking/Twelve years of SAMtools and BCFtools _ GigaScience _ Oxford Academic.html`

> "Genome-wide association studies (GWAS) test hundreds of thousands of genetic variants across many genomes to find those statistically associated with a specific trait or disease. This methodology has generated a myriad of robust associations for a range of traits and diseases, and the number of associated variants is expected to grow steadily as GWAS sample sizes increase."
> — [Genome-wide association studies](https://doi.org/10.1038/s43586-021-00056-9) (Uffelmann, Emil et al., 2021) · `OpenAlex Abstract` · local: `GWAS/polygenic_scores_screening/Genome-wide association studies _ Nature Reviews Methods Primers.html`

> "We demonstrate that this genome-wide constraint map improves the identification and interpretation of functional human genetic variation."
> — [A genomic mutational constraint map using variation in 76,156 human genomes](https://doi.org/10.1038/s41586-023-06045-0) (Chen, Siwei et al., 2023) · `OpenAlex Abstract` · local: `variants/gwas_population_genetics/A genomic mutational constraint map using variation in 76,156 human genomes _ Nature.html`

> "Using our draft pangenome to analyse short-read data reduced small variant discovery errors by 34% and increased the number of structural variants detected&nbsp;per haplotype by 104% compared with GRCh38-based workflows, which enabled the typing of the vast majority of structural variant alleles per sample."
> — [A draft human pangenome reference](https://doi.org/10.1038/s41586-023-05896-x) (Liao, Wen-Wei et al., 2023) · `OpenAlex Abstract` · local: `variants/structural_variants_pangenomes/A draft human pangenome reference _ Nature.html`

> "Here, using data from a genome-wide association study of 5.4 million individuals of diverse ancestries, we show&nbsp;that 12,111 independent SNPs that are significantly associated with height account for nearly all of the common SNP-based heritability. These SNPs are clustered within 7,209 non-overlapping genomic segments with a mean size of around 90 kb, covering about 21% of the genome."
> — [A saturated map of common genetic variants associated with human height](https://doi.org/10.1038/s41586-022-05275-y) (Yengo, Loïc et al., 2022) · `OpenAlex Abstract` · local: `variants/gwas_population_genetics/A saturated map of common genetic variants associated with human height _ Nature.html`

> "OBJECTIVES: Genome-wide association studies (GWAS) have become increasingly popular to identify associations between single nucleotide polymorphisms (SNPs) and phenotypic traits. The GWAS method is commonly applied within the social sciences."
> — [GWAS Knowledge Base — Verified Literature Summary & Reproducibility Guide](https://doi.org/10.1002/mpr.1608) (Andries T. Marees et al., 2018) · `Abstract` · local: `GWAS/GWAS_LITERATURE_SUMMARY.md`

> "Objectives: Genome‐wide association studies (GWAS) have become increasingly popular to identify associations between single nucleotide polymorphisms (SNPs) and phenotypic traits. The GWAS method is commonly applied within the social sciences."
> — [A tutorial on conducting genome‐wide association studies: Quality control and statistical analysis](https://doi.org/10.1002/mpr.1608) (Andries T. Marees, Hilde Kluiver, Sven Stringer, Florence Vorspan, Emmanuel Curis, Cynthia Marie-Claire, Eske M. Derks, 2018) · `OpenAlex Abstract` · local: `GWAS/polygenic_scores_screening/qc.pdf`

> "Genetic discoveries have substantially improved&nbsp;our understanding of the mechanisms responsible for many rare and common diseases and driven development of novel preventative and therapeutic strategies. Medical innovation will increasingly focus on delivering care tailored to individual patterns of genetic predisposition."
> — [A brief history of human disease genetics](https://doi.org/10.1038/s41586-019-1879-7) (Claussnitzer, Melina et al., 2020) · `OpenAlex Abstract` · local: `Medicine/genomics_omics/A brief history of human disease genetics _ Nature.html`

> "Here, to identify previously undescribed genes associated with developmental disorders, we integrate healthcare and research exome-sequence data from 31,058 parent–offspring trios of individuals with developmental disorders, and develop a simulation-based statistical test to identify gene-specific enrichment of de novo mutations."
> — [Evidence for 28 genetic disorders discovered by combining healthcare and research data](https://doi.org/10.1038/s41586-020-2832-5) (Kaplanis, Joanna et al., 2020) · `OpenAlex Abstract` · local: `Medicine/genomics_omics/Evidence for 28 genetic disorders discovered by combining healthcare and research data _ Nature.html`

> "Lack of inclusion must be addressed at-scale to identify causal disea..."
> — [Diversity and scale: Genetic architecture of 2068 traits in the VA Million Veteran Program](https://doi.org/10.1126/science.adj1182) (Anurag Verma et al., 2024) · `OpenAlex Abstract` · local: `variants/gwas_population_genetics/Diversity and scale_ Genetic architecture of 2068 traits in the VA Million Veteran Program _ Science.html`

## Top Grounded Literature & Code

| Year | Title | Citations | Verified Source / OA / Code | Local Path |
| :--- | :--- | ---: | :--- | :--- |
| 2021 | Twelve years of SAMtools and BCFtools | 18093 | [DOI](https://doi.org/10.1093/gigascience/giab008) · [OA](https://academic.oup.com/gigascience/article-pdf/10/2/giab008/36332246/giab008.pdf) · [code](https://github.com/samtools/samtools) | `variants/variant_calling_benchmarking/Twelve years of SAMtools and BCFtools _ GigaScience _ Oxford Academic.html` |
| 2021 | Genome-wide association studies | 2466 | [DOI](https://doi.org/10.1038/s43586-021-00056-9) · [OA](https://www.nature.com/articles/s43586-021-00056-9.pdf) · [code](https://github.com/genetics-statistics/GEMMA) | `GWAS/polygenic_scores_screening/Genome-wide association studies _ Nature Reviews Methods Primers.html` |
| 2023 | A genomic mutational constraint map using variation in 76,156 human genomes | 2120 | [DOI](https://doi.org/10.1038/s41586-023-06045-0) · [OA](https://www.ncbi.nlm.nih.gov/pmc/articles/11629659) · [code](https://github.com/hail-is/hail) | `variants/gwas_population_genetics/A genomic mutational constraint map using variation in 76,156 human genomes _ Nature.html` |
| 2023 | A draft human pangenome reference | 1419 | [DOI](https://doi.org/10.1038/s41586-023-05896-x) · [OA](https://www.nature.com/articles/s41586-023-05896-x.pdf) · [code](https://github.com/human-pangenomics/hpp_production_workflows) | `variants/structural_variants_pangenomes/A draft human pangenome reference _ Nature.html` |
| 2022 | A saturated map of common genetic variants associated with human height | 977 | [DOI](https://doi.org/10.1038/s41586-022-05275-y) · [OA](https://www.nature.com/articles/s41586-022-05275-y.pdf) · [code](https://github.com/loic-yengo/ScriptsForYengo2022_HeightGWAS) | `variants/gwas_population_genetics/A saturated map of common genetic variants associated with human height _ Nature.html` |
| 2018 | GWAS Knowledge Base — Verified Literature Summary & Reproducibility Guide | 975 | [DOI](https://doi.org/10.1002/mpr.1608) · [OA](https://onlinelibrary.wiley.com/doi/pdfdirect/10.1002/mpr.1608) · [code](https://github.com/genetics-statistics/GEMMA) | `GWAS/GWAS_LITERATURE_SUMMARY.md` |
| 2018 | A tutorial on conducting genome‐wide association studies: Quality control and statist | 970 | [DOI](https://doi.org/10.1002/mpr.1608) · [OA](https://onlinelibrary.wiley.com/doi/pdfdirect/10.1002/mpr.1608) · [code](https://github.com/MareesAT/GWA_tutorial) | `GWAS/polygenic_scores_screening/qc.pdf` |
| 2020 | A brief history of human disease genetics | 806 | [DOI](https://doi.org/10.1038/s41586-019-1879-7) · [OA](https://www.nature.com/articles/s41586-019-1879-7.pdf) | `Medicine/genomics_omics/A brief history of human disease genetics _ Nature.html` |
| 2020 | Evidence for 28 genetic disorders discovered by combining healthcare and research dat | 656 | [DOI](https://doi.org/10.1038/s41586-020-2832-5) · [OA](https://www.ncbi.nlm.nih.gov/pmc/articles/7116826) · [code](https://github.com/queenjobo/DeNovoWEST) | `Medicine/genomics_omics/Evidence for 28 genetic disorders discovered by combining healthcare and research data _ Nature.html` |
| 2024 | Diversity and scale: Genetic architecture of 2068 traits in the VA Million Veteran Pr | 636 | [DOI](https://doi.org/10.1126/science.adj1182) · [OA](https://www.ncbi.nlm.nih.gov/pmc/articles/12857194) · [code](https://github.com/exascale-genomics/SAIGE-GPU) | `variants/gwas_population_genetics/Diversity and scale_ Genetic architecture of 2068 traits in the VA Million Veteran Program _ Science.html` |
| 2018 | Predicting the clinical impact of human mutation with deep neural networks | 576 | [DOI](https://doi.org/10.1038/s41588-018-0167-z) · [OA](https://europepmc.org/articles/PMC6237276) | `Medicine/genomics_omics/Predicting the clinical impact of human mutation with deep neural networks _ Nature Genetics.html` |
| 2022 | The Human Pangenome Project: a global resource to map genomic diversity | 567 | [DOI](https://doi.org/10.1038/s41586-022-04601-8) · [OA](https://www.nature.com/articles/s41586-022-04601-8.pdf) · [code](https://github.com/pangenome/pggb) | `variants/structural_variants_pangenomes/The Human Pangenome Project_ a global resource to map genomic diversity _ Nature.html` |
| 2023 | Genome-wide prediction of disease variant effects with a deep protein language model | 545 | [DOI](https://doi.org/10.1038/s41588-023-01465-0) · [OA](https://www.nature.com/articles/s41588-023-01465-0.pdf) · [code](https://github.com/facebookresearch/esm) | `variants/variant_effect_prediction/Genome-wide prediction of disease variant effects with a deep protein language model _ Nature Genetics.html` |
| 2016 | Punctuated bursts in human male demography inferred from 1,244 worldwide Y-chromosome | 363 | [DOI](https://doi.org/10.1038/ng.3559) · [OA](https://ora.ox.ac.uk/objects/uuid:1b001a73-0513-4bcc-b328-fcf142382451/files/m43a690243eba642b696b58911f326ef0) · [code](https://github.com/tfwillems/HipSTR) | `Ancestry/Punctuated bursts in human male demography inferred from 1,244 worldwide Y-chromosome sequences _ Nature Genetics.html` |
| 2025 | Whole-genome sequencing of 490,640 UK Biobank participants | 323 | [DOI](https://doi.org/10.1038/s41586-025-09272-9) · [OA](https://www.nature.com/articles/s41586-025-09272-9.pdf) | `variants/gwas_population_genetics/Whole-genome sequencing of 490,640 UK Biobank participants _ Nature.html` |
