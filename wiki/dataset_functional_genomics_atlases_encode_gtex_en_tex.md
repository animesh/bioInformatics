# Functional Genomics Atlases (ENCODE / GTEx / EN-TEx)

- **Pillar & Stage:** Basics of Biology · **2. RNA & Regulation** (`dataset`) · **Grounded Works:** **144**
- **Core Question:** How are genes switched on, spliced & wired into circuits?
- **What It Addresses:** Benchmark & reference resource anchoring 'Chromatin, Enhancers & Splicing'.
- **First-Principles Mechanism:** Canonical benchmark/atlas referenced by 144 works, anchored to 'Chromatin, Enhancers & Splicing'.
- **Top Source Folders:** `variants` (66), `proteogenomics` (13), `Medicine` (8), `GWAS` (7), `network` (6), `cOmics` (4), `singleCell` (4), `Plasma` (3)

## Verbatim Evidence & Citations

> "We demonstrate that this genome-wide constraint map improves the identification and interpretation of functional human genetic variation."
> — [A genomic mutational constraint map using variation in 76,156 human genomes](https://doi.org/10.1038/s41586-023-06045-0) (Chen, Siwei et al., 2023) · `OpenAlex Abstract` · local: `variants/gwas_population_genetics/A genomic mutational constraint map using variation in 76,156 human genomes _ Nature.html`

> "The GENCODE project annotates human and mouse genes and transcripts supported by experimental data with high accuracy, providing a foundational resource that supports genome biology and clinical genomics."
> — [Publications](https://doi.org/10.1093/nar/gkaa1087) (Adam Frankish et al., 2020) · `Abstract` · local: `proteogenomics/www.gencodegenes.org/pages/publications.html`

> "We discuss opportunities and challenges at the intersection of machine learning and network biology, which could impact disease biology, drug discovery, microbiome research, and synthetic biology.</p>"
> — [Next-Generation Machine Learning for Biological Networks](https://doi.org/10.1016/j.cell.2018.05.015) (Diogo M. Camacho et al., 2018) · `OpenAlex Abstract` · local: `network/Next-Generation Machine Learning for Biological Networks_ Cell.html`

> "We develop a strategy to simulate single-cell transcriptional data from synthetic and Boolean networks that avoids pitfalls of previously used methods. Furthermore, we collect networks from multiple experimental single-cell RNA-seq datasets."
> — [Benchmarking algorithms for gene regulatory network inference from single-cell transcriptomic data](https://doi.org/10.1038/s41592-019-0690-6) (Pratapa, Aditya et al., 2020) · `OpenAlex Abstract` · local: `network/Benchmarking algorithms for gene regulatory network inference from single-cell transcriptomic data _ Nature Methods.html`

> "Overall, CHIEF outperformed the state-of-the-art deep learning methods by up to 36.1%, showing its ability to address domain shifts observed in samples from diverse populations and processed by different slide preparation methods. CHIEF provides a generalizable foundation for efficient digital pathology evaluation for patients with cancer."
> — [A pathology foundation model for cancer diagnosis and prognosis prediction](https://doi.org/10.1038/s41586-024-07894-z) (Wang, Xiyue et al., 2024) · `OpenAlex Abstract` · local: `Medicine/medical_imaging/A pathology foundation model for cancer diagnosis and prognosis prediction _ Nature.html`

> "We evaluated 25 protocol variants of 14 independent computational methods for exon identification, transcript reconstruction and expression-level quantification from RNA-seq data."
> — [RNA-seq Genome Annotation Assessment Project](https://doi.org/10.1038/nmeth.2714) (Tamara Steijger et al., 2013) · `Abstract` · local: `proteogenomics/www.gencodegenes.org/pages/rgasp/index.html`

> "However, a prerequisite for successful drug development is efficacy, which is predicated on the drug target playing a causal role in disease."
> — [Genomic and drug target evaluation of 90 cardiovascular proteins in 30,931 individuals](https://doi.org/10.1038/s42255-020-00287-2) (Lasse Folkersen, 2020) · `OpenAlex Abstract` · local: `GWAS/mendelian_randomization_qtls/ScallopOlinkMandelianRand.pdf`

> "See the [developer documentation](https://igv.org/doc/igvjs) for more documentation."
> — [igv.js: an embeddable JavaScript implementation of the Integrative Genomics Viewer (IGV)](https://doi.org/10.1093/bioinformatics/btac830) (Robinson, James T et al., 2022) · `GitHub README` · local: `variants/bioinformatics_workflows_tools/igv.js_ an embeddable JavaScript implementation of the Integrative Genomics Viewer (IGV) _ Bioinformatics _ Oxford Academic.html`

> "Overall, our results demonstrate how understanding protein levels can provide insights into regulation, secretome, metabolism, and human diseases.</p>"
> — [A Quantitative Proteome Map of the Human Body](https://doi.org/10.1016/j.cell.2020.08.036) (Lihua Jiang et al., 2020) · `OpenAlex Abstract` · local: `proteomics/A Quantitative Proteome Map of the Human Body_ Cell.html`

> "### model_simulations Scripts to plot simulation results under the model of GWAS and eQTL discovery, as described in the main text. ### extended_gwas_analyses Scripts to extend the GWAS analyses as presented in Section 1.1 of the Supplementary Note."
> — [Systematic differences in discovery of genetic effects on gene expression and complex traits](https://doi.org/10.1038/s41588-023-01529-1) (Mostafavi, Hakhamanesh et al., 2023) · `GitHub README` · local: `variants/functional_genomics_rna_splicing/Systematic differences in discovery of genetic effects on gene expression and complex traits _ Nature Genetics.html`

## Top Grounded Literature & Code

| Year | Title | Citations | Verified Source / OA / Code | Local Path |
| :--- | :--- | ---: | :--- | :--- |
| 2023 | A genomic mutational constraint map using variation in 76,156 human genomes | 2120 | [DOI](https://doi.org/10.1038/s41586-023-06045-0) · [OA](https://www.ncbi.nlm.nih.gov/pmc/articles/11629659) · [code](https://github.com/hail-is/hail) | `variants/gwas_population_genetics/A genomic mutational constraint map using variation in 76,156 human genomes _ Nature.html` |
| 2020 | Publications | 1381 | [DOI](https://doi.org/10.1093/nar/gkaa1087) · [OA](https://academic.oup.com/nar/article-pdf/49/D1/D916/35363795/gkaa1087.pdf) | `proteogenomics/www.gencodegenes.org/pages/publications.html` |
| 2018 | Next-Generation Machine Learning for Biological Networks | 1093 | [DOI](https://doi.org/10.1016/j.cell.2018.05.015) · [OA](https://www.cell.com/article/S0092867418305920/pdf) | `network/Next-Generation Machine Learning for Biological Networks_ Cell.html` |
| 2020 | Benchmarking algorithms for gene regulatory network inference from single-cell transc | 946 | [DOI](https://doi.org/10.1038/s41592-019-0690-6) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC7098173/) · [code](https://github.com/murali-group/BEELINE) | `network/Benchmarking algorithms for gene regulatory network inference from single-cell transcriptomic data _ Nature Methods.html` |
| 2024 | A pathology foundation model for cancer diagnosis and prognosis prediction | 896 | [DOI](https://doi.org/10.1038/s41586-024-07894-z) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC12186853/pdf/nihms-2083991.pdf) · [code](https://github.com/CSU-BME/pathology_SSL) | `Medicine/medical_imaging/A pathology foundation model for cancer diagnosis and prognosis prediction _ Nature.html` |
| 2013 | RNA-seq Genome Annotation Assessment Project | 752 | [DOI](https://doi.org/10.1038/nmeth.2714) · [OA](https://www.nature.com/articles/nmeth.2714.pdf) | `proteogenomics/www.gencodegenes.org/pages/rgasp/index.html` |
| 2020 | Genomic and drug target evaluation of 90 cardiovascular proteins in 30,931 individual | 717 | [DOI](https://doi.org/10.1038/s42255-020-00287-2) · [OA](https://www.nature.com/articles/s42255-020-00287-2.pdf) | `GWAS/mendelian_randomization_qtls/ScallopOlinkMandelianRand.pdf` |
| 2022 | igv.js: an embeddable JavaScript implementation of the Integrative Genomics Viewer (I | 648 | [DOI](https://doi.org/10.1093/bioinformatics/btac830) · [OA](https://academic.oup.com/bioinformatics/article-pdf/39/1/btac830/48514060/btac830.pdf) · [code](https://github.com/igvteam/igv.js) | `variants/bioinformatics_workflows_tools/igv.js_ an embeddable JavaScript implementation of the Integrative Genomics Viewer (IGV) _ Bioinformatics _ Oxford Academic.html` |
| 2020 | A Quantitative Proteome Map of the Human Body | 488 | [DOI](https://doi.org/10.1016/j.cell.2020.08.036) · [OA](https://www.cell.com/article/S0092867420310783/pdf) · [code](https://github.com/mwgrassgreen/AdaReg) | `proteomics/A Quantitative Proteome Map of the Human Body_ Cell.html` |
| 2023 | Systematic differences in discovery of genetic effects on gene expression and complex | 437 | [DOI](https://doi.org/10.1038/s41588-023-01529-1) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC12270542/pdf/nihms-2096561.pdf) · [code](https://github.com/hakha-most/gwas_eqtl) | `variants/functional_genomics_rna_splicing/Systematic differences in discovery of genetic effects on gene expression and complex traits _ Nature Genetics.html` |
| 2023 | Systematic differences in discovery of genetic effects on gene expression and complex | 437 | [DOI](https://doi.org/10.1038/s41588-023-01529-1) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC12270542/pdf/nihms-2096561.pdf) · [code](https://github.com/hakha-most/gwas_eqtl) | `GWAS/mendelian_randomization_qtls/Systematic differences in discovery of genetic effects on gene expression and complex traits _ Nature Genetics.html` |
| 2005 | Algebraic Statistics for Computational Biology (Lior Pachter & Bernd Sturmfels) | 387 | [DOI](https://doi.org/10.1017/CBO9780511610684) | `Medicine/genomics_omics/pachter-algebraic.pdf` |
| 2016 | Tissue-specific regulatory circuits reveal variable modular perturbations across comp | 348 | [DOI](https://doi.org/10.1038/nmeth.3799) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC4967716/) | `GWAS/disease_biobanks_drug_genetics/Tissue-specific regulatory circuits reveal variable modular perturbations across complex diseases _ Nature Methods.html` |
| 2018 | Enter the Matrix: Factorization Uncovers Knowledge from Omics | 240 | [DOI](https://doi.org/10.1016/j.tig.2018.07.003) · [OA](https://www.cell.com/article/S0168952518301240/pdf) | `Matrix/Enter the Matrix_ Factorization Uncovers Knowledge from Omics - ScienceDirect.html` |
| 2018 | Enter the Matrix: Factorization Uncovers Knowledge from Omics | 240 | [DOI](https://doi.org/10.1016/j.tig.2018.07.003) · [OA](https://www.cell.com/article/S0168952518301240/pdf) | `visualize/Enter the Matrix_ Factorization Uncovers Knowledge from Omics - ScienceDirect.html` |
