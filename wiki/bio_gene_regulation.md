# Chromatin, Enhancers & Splicing

- **Pillar & Stage:** Basics of Biology · **2. RNA & Regulation** (`idea`) · **Grounded Works:** **997**
- **Core Question:** How are genes switched on, spliced & wired into circuits?
- **What It Addresses:** Over 90% of complex-trait variants lie outside exons, altering cell-type enhancers, chromatin accessibility or RNA splicing rather than coding sequence.
- **First-Principles Mechanism:** Chromatin assays (ATAC/ChIP), 3D enhancer-promoter loops, eQTL/sQTL maps (ENCODE/GTEx) & splicing rules explain when and which RNA isoforms are expressed.
- **Top Source Folders:** `variants` (239), `singleCell` (109), `proteogenomics` (79), `transcriptomics` (54), `Medicine` (53), `cOmics` (47), `enrichment` (37), `diffExpr` (30)

## Inter-Concept Scientific Connections

### Upstream Inputs & Calibrations
- `← co-addressed with` **[Reproducible Pipelines & FAIR Data](./ml_data_engineering.md)** — Empirically coupled across 146 co-addressed papers and 10 cross-concept citations. (*146 co-addressed papers · 10 cross-citations*)
- `← alters` **[Genome Assembly & Variant Calling](./bio_genome_variation.md)** — Genetic variants disrupt transcription factor motifs, chromatin accessibility and splice junctions. (*108 co-addressed papers · 28 cross-citations*)
- `← conserves` **[Evolution, Selection & Ancestry](./bio_evolution_ancestry.md)** — Purifying selection highlights evolutionarily conserved enhancers, promoters and splice sites. (*84 co-addressed papers · 48 cross-citations*)
- `← co-addressed with` **[Noise, Batch & Compositional Bias](./ml_noise_bias.md)** — Empirically coupled across 110 co-addressed papers and 14 cross-concept citations. (*110 co-addressed papers · 14 cross-citations*)
- `← predicts cis-effects` **[Sequence & 3D Foundation Models](./ml_sequence_structure_ai.md)** — Deep genomic models (AlphaGenome/Enformer) predict chromatin and splice effects directly from DNA. (*64 co-addressed papers · 29 cross-citations*)
- `← controls FDR` **[Missing Data, FDR & Calibration](./ml_stats_uncertainty.md)** — Multiple-testing q-values and mixed models prevent false eQTL/sQTL and differential splicing hits. (*61 co-addressed papers · 16 cross-citations*)

### Downstream Applications & Effects
- `→ co-addressed with` **[Cell Identity, Lineage & Plasticity](./bio_cell_states.md)** — Empirically coupled across 289 co-addressed papers and 70 cross-concept citations. (*289 co-addressed papers · 70 cross-citations*)
- `→ co-addressed with` **[Complex Traits, Rare Disease & Aging](./bio_complex_aging.md)** — Empirically coupled across 100 co-addressed papers and 21 cross-concept citations. (*100 co-addressed papers · 21 cross-citations*)
- `→ co-addressed with` **[Cancer Evolution & Drug Resistance](./bio_cancer_evolution.md)** — Empirically coupled across 91 co-addressed papers and 16 cross-concept citations. (*91 co-addressed papers · 16 cross-citations*)
- `→ wires` **[Gene & Protein Regulatory Networks](./bio_regulatory_networks.md)** — Cis-regulatory logic and transcription factors wire context-specific gene regulatory networks. (*91 co-addressed papers · 14 cross-citations*)
- `→ co-addressed with` **[Brain, Neural Circuits & Behavior](./bio_neurobiology.md)** — Empirically coupled across 89 co-addressed papers and 11 cross-concept citations. (*89 co-addressed papers · 11 cross-citations*)
- `→ co-addressed with` **[Immunity, Pathogens & Host Defense](./bio_immunity_pathogens.md)** — Empirically coupled across 88 co-addressed papers and 10 cross-concept citations. (*88 co-addressed papers · 10 cross-citations*)
- `→ translates to` **[Proteome & Translation Dynamics](./bio_proteome_quant.md)** — Alternative splicing and mRNA expression drive protein synthesis under translational control. (*36 co-addressed papers · 61 cross-citations*)
- `→ co-addressed with` **[Clinical LLMs, Explainability & Agents](./ml_reasoning_agents.md)** — Empirically coupled across 55 co-addressed papers and 33 cross-concept citations. (*55 co-addressed papers · 33 cross-citations*)

## Verbatim Evidence & Citations

> "The two most commonly used methods to analyze data from real-time, quantitative PCR experiments are absolute quantification and relative quantificatio…"
> — [Analysis of Relative Gene Expression Data Using Real-Time Quantitative PCR and the 2−ΔΔCT Method](https://doi.org/10.1006/meth.2001.1262) (Kenneth J. Livak et al., 2001) · `OpenAlex Abstract` · local: `transcriptomics/Analysis of Relative Gene Expression Data Using Real-Time Quantitative PCR and the 2−ΔΔCT Method - ScienceDirect.html`

> "We outline a simple and effective method for performing normalization and show dramatically improved results for inferring differential expression in simulated and publicly available data sets."
> — [A scaling normalization method for differential expression analysis of RNA-seq data](https://doi.org/10.1186/gb-2010-11-3-r25) (Robinson, Mark D et al., 2010) · `OpenAlex Abstract` · local: `Norm/A scaling normalization method for differential expression analysis of RNA-seq data _ Genome Biology _ Full Text.html`

> "We propose a framework for human evaluation of model answers along multiple axes including factuality, precision, possible harm, and bias. In addition, we evaluate PaLM (a 540-billion parameter LLM) and its instruction-tuned variant, Flan-PaLM, on MultiMedQA."
> — [Large Language Models Encode Clinical Knowledge](https://arxiv.org/abs/2212.13138v1) (Singhal, Karan et al., 2023) · `OpenAlex Abstract` · local: `Medicine/clinical_ai_llms/[2212.13138v1] Large Language Models Encode Clinical Knowledge.html`

> "We propose a framework for human evaluation of model answers along multiple axes including factuality, precision, possible harm, and bias. In addition, we evaluate PaLM (a 540-billion parameter LLM) and its instruction-tuned variant, Flan-PaLM, on MultiMedQA."
> — [Large Language Models Encode Clinical Knowledge](https://doi.org/10.48550/arXiv.2212.13138) (Singhal, Karan et al., 2023) · `OpenAlex Abstract` · local: `Medicine/clinical_ai_llms/[2212.13138] Large Language Models Encode Clinical Knowledge.html`

> "Here we simultaneously measured absolute mRNA and protein abundance and turnover by parallel metabolic pulse labelling for more than 5,000 genes in mammalian cells. Whereas mRNA and protein levels correlated better than previously thought, corresponding half-lives showed no correlation."
> — [Global quantification of mammalian gene expression control](https://doi.org/10.1038/nature10098) (Schwanhäusser, Björn et al., 2011) · `OpenAlex Abstract` · local: `variants/functional_genomics_rna_splicing/Global quantification of mammalian gene expression control _ Nature.html`

> "To explore the distinct genotypic and phenotypic states of melanoma tumors, we applied single-cell RNA sequencing (RNA-seq) to 4645 single cells isolated from 19 patients, profiling malignant, immu..."
> — [Dissecting the multicellular ecosystem of metastatic melanoma by single-cell RNA-seq](https://doi.org/10.1126/science.aad0501) (Itay Tirosh et al., 2016) · `OpenAlex Abstract` · local: `singleCell/Dissecting the multicellular ecosystem of metastatic melanoma by single-cell RNA-seq.html`

> "Furthermore, we provide quantification algo- rithms for all common forms of tandem mass tags (TMT)19 and isobaric tags for relative and absolute quantitation (iTRAQ)20 labeling, including higher-plex TMT with more than one reporter per nominal mass21 and multinotch MS3 quantification22."
> — [The MaxQuant computational platform for mass spectrometry&ndash;based shotgun proteomics](https://doi.org/10.1038/nprot.2016.136) (Stefka Tyanova, 2016) · `PDF Page 1` · local: `MZ1/maxQuant.pdf`

> "Current data demonstrate a substantial role for regulatory processes occurring after mRNA is made — that is, post-transcriptional, translational and protein degradation regulation — in controlling steady-state protein abundances. Intriguing observations are also emerging in relation to cells following perturbation, single-cell studies and the apparent evolutionary conservation of protein and mRNA abundances."
> — [Insights into the regulation of protein abundance from proteomic and transcriptomic analyses](https://doi.org/10.1038/nrg3185) (Vogel, Christine et al., 2012) · `OpenAlex Abstract` · local: `proteomics/Insights into the regulation of protein abundance from proteomic and transcriptomic analyses _ Nature Reviews Genetics.html`

> "We developed the Genomic Regions Enrichment of Annotations Tool (GREAT) to analyze the functional significance of cis-regulatory regions identified by localized measurements of DNA binding events across an entire genome."
> — [GREAT improves functional interpretation of cis-regulatory regions](https://doi.org/10.1038/nbt.1630) (McLean, Cory Y et al., 2010) · `OpenAlex Abstract` · local: `variants/functional_genomics_rna_splicing/GREAT improves functional interpretation of cis-regulatory regions _ Nature Biotechnology.html`

> "Here we cloned, tagged and expressed 26 of the 29 SARS-CoV-2 proteins in human cells and identified the human proteins that physically associated with each of the SARS-CoV-2 proteins using affinity-purification mass spectrometry, identifying 332 high-confidence protein–protein interactions between SARS-CoV-2 and human proteins."
> — [A SARS-CoV-2 protein interaction map reveals targets for drug repurposing](https://doi.org/10.1038/s41586-020-2286-9) (Gordon, David E. et al., 2020) · `OpenAlex Abstract` · local: `Medicine/oncology_immunology/A SARS-CoV-2 protein interaction map reveals targets for drug repurposing _ Nature.html`

## Top Grounded Literature & Code

| Year | Title | Citations | Verified Source / OA / Code | Local Path |
| :--- | :--- | ---: | :--- | :--- |
| 2001 | Analysis of Relative Gene Expression Data Using Real-Time Quantitative PCR and the 2− | 194943 | [DOI](https://doi.org/10.1006/meth.2001.1262) | `transcriptomics/Analysis of Relative Gene Expression Data Using Real-Time Quantitative PCR and the 2−ΔΔCT Method - ScienceDirect.html` |
| 2010 | A scaling normalization method for differential expression analysis of RNA-seq data | 8322 | [DOI](https://doi.org/10.1186/gb-2010-11-3-r25) · [OA](https://genomebiology.biomedcentral.com/counter/pdf/10.1186/gb-2010-11-3-r25) · [code](https://cran.r-project.org/package=statmod) | `Norm/A scaling normalization method for differential expression analysis of RNA-seq data _ Genome Biology _ Full Text.html` |
| 2023 | Large Language Models Encode Clinical Knowledge | 7699 | [DOI](https://arxiv.org/abs/2212.13138v1) · [OA](https://www.nature.com/articles/s41586-023-06291-2.pdf) | `Medicine/clinical_ai_llms/[2212.13138v1] Large Language Models Encode Clinical Knowledge.html` |
| 2023 | Large Language Models Encode Clinical Knowledge | 7699 | [DOI](https://doi.org/10.48550/arXiv.2212.13138) · [OA](https://www.nature.com/articles/s41586-023-06291-2.pdf) | `Medicine/clinical_ai_llms/[2212.13138] Large Language Models Encode Clinical Knowledge.html` |
| 2011 | Global quantification of mammalian gene expression control | 7454 | [DOI](https://doi.org/10.1038/nature10098) · [OA](https://edoc.mdc-berlin.de/id/eprint/11664/1/11664oa.pdf) | `variants/functional_genomics_rna_splicing/Global quantification of mammalian gene expression control _ Nature.html` |
| 2016 | Dissecting the multicellular ecosystem of metastatic melanoma by single-cell RNA-seq | 5146 | [DOI](https://doi.org/10.1126/science.aad0501) · [OA](https://science.sciencemag.org/content/sci/352/6282/189.full.pdf) | `singleCell/Dissecting the multicellular ecosystem of metastatic melanoma by single-cell RNA-seq.html` |
| 2016 | The MaxQuant computational platform for mass spectrometry&ndash;based shotgun proteom | 5027 | [DOI](https://doi.org/10.1038/nprot.2016.136) | `MZ1/maxQuant.pdf` |
| 2012 | Insights into the regulation of protein abundance from proteomic and transcriptomic a | 4886 | [DOI](https://doi.org/10.1038/nrg3185) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC3654667/) | `proteomics/Insights into the regulation of protein abundance from proteomic and transcriptomic analyses _ Nature Reviews Genetics.html` |
| 2010 | GREAT improves functional interpretation of cis-regulatory regions | 4880 | [DOI](https://doi.org/10.1038/nbt.1630) · [OA](https://www.ncbi.nlm.nih.gov/pmc/articles/4840234) | `variants/functional_genomics_rna_splicing/GREAT improves functional interpretation of cis-regulatory regions _ Nature Biotechnology.html` |
| 2020 | A SARS-CoV-2 protein interaction map reveals targets for drug repurposing | 4771 | [DOI](https://doi.org/10.1038/s41586-020-2286-9) · [OA](https://www.nature.com/articles/s41586-020-2286-9.pdf) · [code](https://github.com/kroganlab/mist) | `Medicine/oncology_immunology/A SARS-CoV-2 protein interaction map reveals targets for drug repurposing _ Nature.html` |
| 2020 | nf-core/rnaseq: Citations | 4609 | [DOI](https://doi.org/10.1038/s41587-020-0439-x) · [OA](https://www.biorxiv.org/content/biorxiv/early/2019/05/26/610741.full.pdf) | `mhcquant/CITATIONS.md` |
| 2021 | Enrichr | 3742 | [DOI](https://doi.org/10.1002/cpz1.90) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC8152575/) · [code](https://github.com/nybell/drugsets) | `network/Enrichr.html` |
| 2007 | The human disease network \| Proceedings of the National Academy of Sciences | 3682 | [DOI](https://doi.org/10.1073/pnas.0701361104) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC1885563/) | `Medicine/genomics_omics/The human disease network _ PNAS.html` |
| 2019 | An Integrative Model of Cellular States, Plasticity, and Genetics for Glioblastoma | 3005 | [DOI](https://doi.org/10.1016/j.cell.2019.06.024) · [OA](https://www.cell.com/article/S0092867419306877/pdf) | `Oncology/cancer_biology_epigenetics_metabolism/An Integrative Model of Cellular States, Plasticity, and Genetics for Glioblastoma - ScienceDirect.html` |
| 2018 | Cell-of-Origin Patterns Dominate the Molecular Classification of 10,000 Tumors from 3 | 2938 | [DOI](https://doi.org/10.1016/j.cell.2018.03.022) · [OA](https://www.cell.com/article/S0092867418303027/pdf) · [code](https://bioconductor.org/packages/ConsensusClusterPlus.html) | `variants/cancer_somatic_variants/Cell-of-Origin Patterns Dominate the Molecular Classification of 10,000 Tumors from 33 Types of Cancer_ Cell.html` |
