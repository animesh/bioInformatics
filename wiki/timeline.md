# Timeline of Discoveries & Inventions (1981 – 2026)

Chronological synthesis of **45** landmark discoveries, tools, atlases & AI inventions across **10,913** cataloged works, linked by **36** evolutionary lineage connections across **7 Scientific & ML Eras**.

## Era Overview

| Era | Span | Theme | Grounded Records | Milestones |
| :--- | :--- | :--- | ---: | ---: |
| **Foundations** | `≤1999` | Statistical rigor, N-of-1 trials & genetic complexity | 74 | 5 |
| **Omics & Population Dawn** | `2000–2009` | Expression profiling, stabilization, ancestry & disease networks | 87 | 4 |
| **Single-Cell, Variants & Deep RL** | `2010–2016` | TMM RNA-seq, SnpEff, cBioPortal, Drop-seq & deep networks | 208 | 6 |
| **Transformers, DIA & Integration** | `2017–2019` | Attribution AI, compositional rigor, Seurat v3 & transfer learning | 267 | 6 |
| **AlphaFold, Pangenomes & Spatial** | `2020–2022` | 3D protein folding, T2T complete genome, spatial & DIA-NN | 1,438 | 9 |
| **Foundation Models & Clinical AI** | `2023–2024` | Pangenomes, pQTLs, Foldseek, AlphaMissense, Med-PaLM & TRIPOD+AI | 2,121 | 9 |
| **Agentic Co-Scientists & BioAI** | `2025–2026` | ESM3, AlphaGenome, diagnostic LLMs & multi-agent co-scientists | 1,492 | 6 |

## Foundations (≤1999) — Statistical rigor, N-of-1 trials & genetic complexity

### [1988] N-of-1 Clinical Trials (`Biology · Method` · 295 cites)
- **Source:** [A clinician's guide for conducting randomized trials in individual patients](https://www.ncbi.nlm.nih.gov/pmc/articles/1268200) · Concept: **Biomarkers, Risk & Drug Discovery ML** · local: `Medicine/clinical_trials_biostats/A clinician's guide for conducting randomized trials in individual patients _ CMAJ.html`
- **Significance:** Formalized randomized crossover designs for testing interventions in individual patients.
> "N of 1 RCTs are useful for chronic, stable conditions for which the proposed treatment, which has a rapid onset of action and ceases to act soon after it is discontinued, has shown promise in an open trial of therapy. The monitoring of treatment targets usually includes quantitative measurement of the patient9s symptoms with the use of simple patient diaries or questionnaires." (`OpenAlex Abstract`)

### [1996] Transcriptional Epistasis (`Biology · Discovery` · 133 cites)
- **Source:** [Epistasis and Pleiotropy as Natural Properties of Transcriptional Regulation](https://doi.org/10.1006/tpbi.1996.0003) · Concept: **Chromatin, Enhancers & Splicing** · local: `variants/functional_genomics_rna_splicing/Epistasis and Pleiotropy as Natural Properties of Transcriptional Regulation - ScienceDirect.html`
- **Significance:** Showed epistasis and pleiotropy emerge naturally from cis-regulatory transcriptional networks.
> "A statistical thermodynamic model of transcriptional regulation is employed to investigate the likely effects of genetic variation on the stabilizatio…" (`OpenAlex Abstract`)

### [1981] Least Squares & Regression (`Machine Learning · Invention` · 598 cites)
- **Source:** [Gauss and the Invention of Least Squares](https://doi.org/10.1214/aos/1176345451) · Concept: **Missing Data, FDR & Calibration** · local: `Statistics/Gauss and the Invention of Least Squares.html`
- **Significance:** Laid the mathematical foundation for linear modeling and statistical estimation across biology and ML.
> "The most famous priority dispute in the history of statistics is that between Gauss and Legendre, over the discovery of the method of least squares. New evidence, both documentary and statistical, is discussed, and an attempt is made to evaluate Gauss's claim." (`Abstract`)

### [1994] Complex Systems Ontology (`Machine Learning · Framework` · 416 cites)
- **Source:** [The Ontology of Complex Systems: Levels of Organization, Perspectives, and Causal Thickets1](https://doi.org/10.1080/00455091.1994.10717400) · Concept: **Reproducible Pipelines & FAIR Data** · local: `causal/The Ontology of Complex Systems_ Levels of Organization, Perspectives, and Causal Thickets1 _ Canadian Journal of Philosophy Supplementary Volume _ Cambridge Core.html`
- **Significance:** Articulated multi-level causal and ontological hierarchies later formalized in biomedical KGs.
> "Willard van Orman Quine once said that he had a preference for a desert ontology. This was in an earlier day when concerns with logical structure and ontological simplicity reigned supreme." (`Abstract`)

### [1999] Robust Bayesian Inference (`Machine Learning · Invention` · 22 cites)
- **Source:** [On Robust Bayesian Analysis for Location and Scale Parameters](https://doi.org/10.1006/jmva.1999.1820) · Concept: **Missing Data, FDR & Calibration** · local: `bayes/On Robust Bayesian Analysis for Location and Scale Parameters - ScienceDirect.html`
- **Significance:** Quantified posterior sensitivity and heavy-tailed location/scale calibration.
> "Dawid (1973,Biometrika60, 664–666) stated conditions in the univariate location model with known scale parameter needed for there to be either vanishi…" (`Abstract`)

## Omics & Population Dawn (2000–2009) — Expression profiling, stabilization, ancestry & disease networks

### [2001] 2^-ΔΔCT Gene Expression (`Biology · Invention` · 194,943 cites)
- **Source:** [Analysis of Relative Gene Expression Data Using Real-Time Quantitative PCR and the 2−ΔΔCT Method](https://doi.org/10.1006/meth.2001.1262) · Concept: **Chromatin, Enhancers & Splicing** · local: `transcriptomics/Analysis of Relative Gene Expression Data Using Real-Time Quantitative PCR and the 2−ΔΔCT Method - ScienceDirect.html`
- **Significance:** Standardized quantitative PCR normalization across transcriptional perturbation studies.
> "The two most commonly used methods to analyze data from real-time, quantitative PCR experiments are absolute quantification and relative quantificatio…" (`OpenAlex Abstract`)

### [2006] Ancestry Eigenanalysis (`Biology · Discovery` · 5,685 cites)
- **Source:** [Population Structure and Eigenanalysis](https://doi.org/10.1371/journal.pgen.0020190) · Concept: **Evolution, Selection & Ancestry** · local: `Ancestry/Population Structure and Eigenanalysis _ PLOS Genetics.html`
- **Significance:** Removed population-stratification confounding in GWAS via principal components.
> "Current methods for inferring population structure from genetic data do not provide formal significance tests for population differentiation. We discuss an approach to studying population structure (principal components analysis) that was first applied to genetic data by Cavalli-Sforza and colleagues." (`OpenAlex Abstract`)

### [2007] Human Disease Network (`Biology · Discovery` · 3,682 cites)
- **Source:** [The human disease network | Proceedings of the National Academy of Sciences](https://doi.org/10.1073/pnas.0701361104) · Concept: **Gene & Protein Regulatory Networks** · local: `Medicine/genomics_omics/The human disease network _ PNAS.html`
- **Significance:** Mapped shared genetic origins across human disorders into an interconnected diseasome.
> "A network of disorders and disease genes linked by known disorder–gene associations offers a platform to explore in a single graph-theoretic framework..." (`OpenAlex Abstract`)

### [2002] Variance Stabilization (VSN) (`Machine Learning · Invention` · 2,748 cites)
- **Source:** [Variance stabilization applied to microarray data calibration and to the quantification of differential expression](https://doi.org/10.1093/bioinformatics/18.suppl_1.S96) · Concept: **Noise, Batch & Compositional Bias** · local: `Batch/Variance stabilization applied to microarray data calibration and to the quantification of differential expression _ Bioinformatics _ Oxford Academic.html`
- **Significance:** Solved intensity-dependent variance heteroscedasticity in high-throughput microarrays.
> "We introduce a statistical model for microarray gene expression data that comprises data calibration, the quantification of differential expression, a" (`OpenAlex Abstract`)

## Single-Cell, Variants & Deep RL (2010–2016) — TMM RNA-seq, SnpEff, cBioPortal, Drop-seq & deep networks

### [2012] cBioPortal Cancer Genomics (`Biology · Atlas` · 19,084 cites)
- **Source:** [The cBio Cancer Genomics Portal: An Open Platform for Exploring Multidimensional Cancer Genomics Data](https://doi.org/10.1158/2159-8290.CD-12-0095) · Concept: **Cancer Evolution & Drug Resistance** · local: `Medicine/oncology_immunology/The cBio Cancer Genomics Portal_ An Open Platform for Exploring Multidimensional Cancer Genomics Data _ Cancer Discovery _ American Association for Cancer Research.html`
- **Significance:** Unified multi-omic somatic mutation, copy-number and clinical survival exploration in cancer.
> "The cBio Cancer Genomics Portal (http://cbioportal.org) is an open-access resource for interactive exploration of multidimensional cancer" (`OpenAlex Abstract`)

### [2012] SnpEff Variant Annotation (`Biology · Tool` · 13,500 cites)
- **Source:** [SnpEff: Genetic variant annotation and functional effect prediction toolbox (local repository)](https://doi.org/10.4161/fly.19695) · Concept: **Genome Assembly & Variant Calling** · local: `variants/SnpEff`
- **Significance:** Standardized rapid genomic variant annotation and predicted coding/splicing consequences.
> "SnpEff ------ Documentation http://snpeff.sourceforge.net/ Enjoy! Pablo Cingolani To build SnpEff for Spritz: 1." (`OpenAlex Abstract`)

### [2013] Cancer Genome Landscapes (`Biology · Discovery` · 9,105 cites)
- **Source:** [Cancer Genome Landscapes](https://doi.org/10.1126/science.1235122) · Concept: **Cancer Evolution & Drug Resistance** · local: `Medicine/oncology_immunology/Cancer Genome Landscapes _ Science.html`
- **Significance:** Defined mutational driver genes, signaling pathways & clonal evolution across solid tumors.
> "Over the past decade, comprehensive sequencing efforts have revealed the genomic landscapes of common forms of human cancer. For most cancer types, this landscape consists of a small number of “mou..." (`OpenAlex Abstract`)

### [2015] Drop-seq Single-Cell RNA (`Biology · Invention` · 7,428 cites)
- **Source:** [Highly Parallel Genome-wide Expression Profiling of Individual Cells Using Nanoliter Droplets](https://doi.org/10.1016/j.cell.2015.05.002) · Concept: **Cell Identity, Lineage & Plasticity** · local: `singleCell/Highly Parallel Genome-wide Expression Profiling of Individual Cells Using Nanoliter Droplets - ScienceDirect.html`
- **Significance:** Scaled genome-wide single-cell profiling to thousands of droplets per tissue sample.
> "Single-cell genomics can characterize cell identity and f…" (`OpenAlex Abstract`)

### [2010] TMM RNA-seq Normalization (`Machine Learning · Invention` · 8,322 cites)
- **Source:** [A scaling normalization method for differential expression analysis of RNA-seq data](https://doi.org/10.1186/gb-2010-11-3-r25) · Concept: **Noise, Batch & Compositional Bias** · local: `Norm/A scaling normalization method for differential expression analysis of RNA-seq data _ Genome Biology _ Full Text.html`
- **Significance:** Corrected library-size and RNA composition bias in count-based differential expression.
> "We outline a simple and effective method for performing normalization and show dramatically improved results for inferring differential expression in simulated and publicly available data sets." (`OpenAlex Abstract`)

### [2016] Deep RL & Tree Search (AlphaGo) (`Machine Learning · Invention` · 23,379 cites)
- **Source:** [Mastering the game of Go with deep neural networks and tree search](https://doi.org/10.1038/nature16961) · Concept: **Clinical LLMs, Explainability & Agents** · local: `DL/Mastering the Game of Go with Deep Neural Networks and Tree Search.pdf`
- **Significance:** Demonstrated deep neural value/policy networks with search—precursor to AlphaFold & AI scientists.
> "Small improvements in accuracy led to large improvements in playing strength (Fig. 2a); larger networks achieve better accuracy but are slower to evaluate during search." (`PDF Page 2`)

## Transformers, DIA & Integration (2017–2019) — Attribution AI, compositional rigor, Seurat v3 & transfer learning

### [2019] Seurat v3 Multi-Omic Integration (`Biology · Invention` · 15,411 cites)
- **Source:** [Comprehensive Integration of Single-Cell Data](https://doi.org/10.1016/j.cell.2019.05.031) · Concept: **Cell Identity, Lineage & Plasticity** · local: `singleCell/Comprehensive Integration of Single-Cell Data - ScienceDirect.html`
- **Significance:** Aligned single-cell states across cohorts, protocols and modalities via canonical anchors.
> "Single-cell transcriptomics has transformed our ability to characterize cell states, but deep biological understanding requires more than a taxonomic …" (`OpenAlex Abstract`)

### [2019] Global Viral Surveillance Atlas (`Biology · Atlas` · 10,649 cites)
- **Source:** [2019 Novel Coronavirus COVID-19 (2019-nCoV) Data Repository by Johns Hopkins CSSE](https://doi.org/10.1016/S1473-3099(20)30120-1) · Concept: **Immunity, Pathogens & Host Defense** · local: `corona/data/COVID-19/README.md`
- **Significance:** Demonstrated real-time genomic & epidemiological tracking at planetary pandemic scale.
> "In response to this ongoing public health emergency, we developed an online interactive dashboard, hosted by the Center for Systems Science and Engineering (CSSE) at Johns Hopkins University, Baltimore, MD, USA, to visualise and track reported cases of coronavirus disease 2019 (COVID-19) in real time." (`Abstract`)

### [2017] Integrated Gradients XAI (`Machine Learning · Invention` · 11,037 cites)
- **Source:** [Axiomatic Attribution for Deep Networks](https://doi.org/10.48550/arXiv.1703.01365) · Concept: **Clinical LLMs, Explainability & Agents** · local: `ExplainAI/[1703.01365] Axiomatic Attribution for Deep Networks.html`
- **Significance:** Provided axiomatic feature attribution for interpreting deep sequence & medical models.
> "We show that they are not satisfied by most known attribution methods, which we consider to be a fundamental weakness of those methods. We use the axioms to guide the design of a new attribution method called Integrated Gradients." (`Abstract`)

### [2017] Compositional Microbiome Math (`Machine Learning · Discovery` · 3,451 cites)
- **Source:** [Microbiome Datasets Are Compositional: And This Is Not Optional](https://doi.org/10.3389/fmicb.2017.02224) · Concept: **Metabolism & Microbiome Ecology** · local: `microbiome/Frontiers _ Microbiome Datasets Are Compositional_ And This Is Not Optional _ Microbiology.html`
- **Significance:** Proved relative sequencing counts lie on a simplex and require log-ratio modeling.
> "There is increasing awareness that microbiome datasets generated by HTS are compositional because they have an arbitrary total imposed by the instrument. However, many investigators are either unaware of this or assume specific properties of the compositional data." (`OpenAlex Abstract`)

### [2019] T5 Unified Transfer Learning (`Machine Learning · Invention` · 33,150 cites)
- **Source:** [Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer](https://arxiv.org/abs/1910.10683v3) · Concept: **Clinical LLMs, Explainability & Agents** · local: `LLM/[1910.10683v3] Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer.html`
- **Significance:** Unified NLP tasks into text-to-text transformers, paving the way for clinical & Bio-LLMs.
> "Transfer learning, where a model is first pre-trained on a data-rich task before being fine-tuned on a downstream task, has emerged as a powerful technique in natural language processing (NLP). The effectiveness of transfer learning has given rise to a diversity of approaches, methodology, and practice." (`Abstract`)

### [2019] ilastik Interactive Bioimaging (`Machine Learning · Tool` · 3,808 cites)
- **Source:** [ilastik: interactive machine learning for (bio)image analysis](https://doi.org/10.1038/s41592-019-0582-9) · Concept: **Reproducible Pipelines & FAIR Data** · local: `Medicine/medical_imaging/ilastik_ interactive machine learning for (bio)image analysis - PubMed.html`
- **Significance:** Brought interactive pixel/object machine learning segmentation to biological microscopy.
> "We present ilastik, an easy-to-use interactive tool that brings machine-learning-based (bio)image analysis to end users without substantial computational expertise. It contains pre-defined workflows for image segmentation, object classification, counting and tracking." (`OpenAlex Abstract`)

## AlphaFold, Pangenomes & Spatial (2020–2022) — 3D protein folding, T2T complete genome, spatial & DIA-NN

### [2020] SARS-CoV-2 Host Interactome (`Biology · Discovery` · 4,771 cites)
- **Source:** [A SARS-CoV-2 protein interaction map reveals targets for drug repurposing](https://doi.org/10.1038/s41586-020-2286-9) · Concept: **Immunity, Pathogens & Host Defense** · local: `Medicine/oncology_immunology/A SARS-CoV-2 protein interaction map reveals targets for drug repurposing _ Nature.html`
- **Significance:** Mapped physical viral-host protein interactions to systematically repurpose drugs.
> "Here we cloned, tagged and expressed 26 of the 29 SARS-CoV-2 proteins in human cells and identified the human proteins that physically associated with each of the SARS-CoV-2 proteins using affinity-purification mass spectrometry, identifying 332 high-confidence protein–protein interactions between SARS-CoV-2 and human proteins." (`OpenAlex Abstract`)

### [2021] SAMtools & BCFtools Standard (`Biology · Tool` · 18,093 cites)
- **Source:** [Twelve years of SAMtools and BCFtools](https://doi.org/10.1093/gigascience/giab008) · Concept: **Genome Assembly & Variant Calling** · local: `variants/variant_calling_benchmarking/Twelve years of SAMtools and BCFtools _ GigaScience _ Oxford Academic.html`
- **Significance:** Cemented reproducible compressed CRAM/VCF/BCF standards for population-scale genomes.
> "SAMtools and BCFtools are widely used programs for processing and analysing high-throughput sequencing data." (`OpenAlex Abstract`)

### [2022] T2T-CHM13 Complete Genome (`Biology · Discovery` · 3,612 cites)
- **Source:** [The complete sequence of a human genome](https://doi.org/10.1126/science.abj6987) · Concept: **Genome Assembly & Variant Calling** · local: `genomics/The complete sequence of a human genome.html`
- **Significance:** Closed the remaining 8% heterochromatic & centromeric gaps in the human reference genome.
> "Since its initial release in 2000, the human reference genome has covered only the euchromatic fraction of the genome, leaving important heterochromatic regions unfinished." (`OpenAlex Abstract`)

### [2022] cell2location Spatial Mapping (`Biology · Invention` · 1,507 cites)
- **Source:** [Cell2location maps fine-grained cell types in spatial transcriptomics](https://doi.org/10.1038/s41587-021-01139-4) · Concept: **Spatial Tissue Architecture** · local: `Spatial/Cell2location maps fine-grained cell types in spatial transcriptomics _ Nature Biotechnology.html`
- **Significance:** Integrated single-cell references with spatial transcriptomics to resolve tissue niches.
> "Cell2location accounts for technical sources of variation and borrows statistical strength across locations, thereby enabling the integration of single-cell and spatial transcriptomics with higher sensitivity and resolution than existing tools. We assessed cell2location in three different tissues and show improved mapping of fine-grained cell types." (`OpenAlex Abstract`)

### [2021] AlphaFold 2 Protein Folding (`Machine Learning · Invention` · 51,371 cites)
- **Source:** [Supplementary Information for Highly accurate protein structure prediction with AlphaFold](https://doi.org/10.1038/s41586-021-03819-2) · Concept: **Sequence & 3D Foundation Models** · local: `neuro/AF2supp.pdf`
- **Significance:** Solved 50-year protein structure prediction from MSA & equivariant attention to atomic accuracy.
> "Highly accurate protein structure prediction with AlphaFold In the format provided by the authors and unedited Supplementary information https://doi.org/10.1038/s41586-021-03819-2 ACCELERATED ARTICLE PREVIEW Supplementary Information for: Highly accurate protein structure prediction with AlphaFold John Jumper11*+, Richard Evans1*, Alexander Pritzel1*, Tim Green1*, Michael Figurnov1*, Olaf Ronneber" (`Abstract / Summary`)

### [2021] DIAMOND Tree-of-Life Alignment (`Machine Learning · Tool` · 5,758 cites)
- **Source:** [Sensitive protein alignments at tree-of-life scale using DIAMOND](https://doi.org/10.1038/s41592-021-01101-x) · Concept: **Evolution, Selection & Ancestry** · local: `phylogeny/Sensitive protein alignments at tree-of-life scale using DIAMOND _ Nature Methods.html`
- **Significance:** Accelerated ultra-fast protein homology search across billions of evolutionary sequences.
> "An updated version of DIAMOND uses improved algorithmic procedures and a customized high-performance computing framework to make seemingly prohibitive large-scale protein sequence alignments feasible." (`OpenAlex Abstract`)

### [2022] DIA-NN Deep Proteomics (`Machine Learning · Invention` · 485 cites)
- **Source:** [dia-PASEF data analysis using FragPipe and DIA-NN for deep proteomics of low sample amounts](https://doi.org/10.1038/s41467-022-31492-0) · Concept: **Proteome & Translation Dynamics** · local: `DIA/dia-PASEF data analysis using FragPipe and DIA-NN for deep proteomics of low sample amounts _ Nature Communications.html`
- **Significance:** Applied neural networks and interference correction to high-throughput DIA-PASEF mass spectrometry.
> "A user-friendly implementation is provided through the incorporation of the algorithms in the DIA-NN software and by the FragPipe workflow for spectral library generation. The dia-PASEF technology uses ion mobility separation to reduce signal interferences and increase sensitivity of mass spectrometry-based proteomics." (`OpenAlex Abstract`)

### [2022] DeepVariant Neural Variant Calling (`Machine Learning · Tool` · 76 cites)
- **Source:** [Comparison of GATK and DeepVariant by trio sequencing](https://doi.org/10.1038/s41598-022-05833-4) · Concept: **Genome Assembly & Variant Calling** · local: `variants/variant_calling_benchmarking/Comparison of GATK and DeepVariant by trio sequencing _ Scientific Reports.html`
- **Significance:** Replaced hand-tuned genotyping heuristics with convolutional neural image pileup callers.
> "Although GATK HaplotypeCaller is a widely used tool for this purpose, newer methods such as DeepVariant have shown higher accuracy in assessments of gold-standard samples for whole-genome sequencing (WGS) and whole-exome sequencing (WES), but a side-by-side comparison on clinical samples has not been performed. Trio WES was used to compare GATK (4.1.2.0) HaplotypeCaller and DeepVariant (v0.8.0)." (`OpenAlex Abstract`)

### [2022] minet Mutual Info GRNs (`Machine Learning · Tool` · 0 cites)
- **Source:** [minet: Mutual Information NETworks](https://doi.org/10.1186/1471-2105-9-461) · Concept: **Reproducible Pipelines & FAIR Data** · local: `Information/minet.pdf`
- **Significance:** Introduced information-theoretic gene regulatory network reconstruction in R/Bioconductor.
> "Large-scale mapping and valida- tion of escherichia coli transcriptional regulation from a compendium of expression proﬁles." (`PDF Page 5`)

## Foundation Models & Clinical AI (2023–2024) — Pangenomes, pQTLs, Foldseek, AlphaMissense, Med-PaLM & TRIPOD+AI

### [2023] FinnGen Biobank Genetics (`Biology · Atlas` · 5,469 cites)
- **Source:** [FinnGen provides genetic insights from a well-phenotyped isolated population](https://doi.org/10.1038/s41586-022-05473-8) · Concept: **Complex Traits, Rare Disease & Aging** · local: `Medicine/genomics_omics/FinnGen provides genetic insights from a well-phenotyped isolated population - PubMed.html`
- **Significance:** Combined population isolate haplotypes with lifelong EHR registries across 224k+ individuals.
> "FinnGen provides genetic insights from a well-phenotyped isolated p" (`Body text`)

### [2023] UK Biobank Plasma pQTLs (`Biology · Discovery` · 2,210 cites)
- **Source:** [Plasma proteomic associations with genetics and health in the UK Biobank](https://doi.org/10.1038/s41586-023-06592-6) · Concept: **Complex Traits, Rare Disease & Aging** · local: `Plasma/Plasma proteomic associations with genetics and health in the UK Biobank _ Nature.html`
- **Significance:** Connected genetic variation directly to thousands of circulating plasma proteins & disease.
> "Here we provide a detailed summary of this initiative, including technical and biological validations, insights into proteomic disease signatures, and prediction modelling for various demographic and health indicators." (`OpenAlex Abstract`)

### [2023] Human Pangenome Reference (`Biology · Atlas` · 1,419 cites)
- **Source:** [A draft human pangenome reference](https://doi.org/10.1038/s41586-023-05896-x) · Concept: **Genome Assembly & Variant Calling** · local: `variants/structural_variants_pangenomes/A draft human pangenome reference _ Nature.html`
- **Significance:** Replaced single-ancestry linear reference with haplotype-resolved pangenome graphs.
> "Using our draft pangenome to analyse short-read data reduced small variant discovery errors by 34% and increased the number of structural variants detected&nbsp;per haplotype by 104% compared with GRCh38-based workflows, which enabled the typing of the vast majority of structural variant alleles per sample." (`OpenAlex Abstract`)

### [2023] Med-PaLM Clinical LLM Reasoning (`Machine Learning · Invention` · 7,699 cites)
- **Source:** [Large Language Models Encode Clinical Knowledge](https://doi.org/10.48550/arXiv.2212.13138) · Concept: **Clinical LLMs, Explainability & Agents** · local: `Medicine/clinical_ai_llms/[2212.13138] Large Language Models Encode Clinical Knowledge.html`
- **Significance:** Achieved expert-level clinical QA & reasoning evaluation across MedQA benchmarks.
> "We propose a framework for human evaluation of model answers along multiple axes including factuality, precision, possible harm, and bias. In addition, we evaluate PaLM (a 540-billion parameter LLM) and its instruction-tuned variant, Flan-PaLM, on MultiMedQA." (`OpenAlex Abstract`)

### [2023] Foldseek 3D Structure Search (`Machine Learning · Invention` · 3,236 cites)
- **Source:** [Fast and accurate protein structure search with Foldseek](https://doi.org/10.1038/s41587-023-01773-0) · Concept: **Sequence & 3D Foundation Models** · local: `Structure/Fast and accurate protein structure search with Foldseek _ Nature Biotechnology.html`
- **Significance:** Made searching millions of AlphaFold structures as fast as sequence BLAST.
> "As structure prediction methods are generating millions of publicly available protein structures, searching these databases is becoming a bottleneck. Foldseek aligns the structure of a query protein against a database by describing tertiary amino acid interactions within proteins as sequences over a structural alphabet." (`OpenAlex Abstract`)

### [2023] AlphaMissense Variant AI (`Machine Learning · Invention` · 2,585 cites)
- **Source:** [Accurate proteome-wide missense variant effect prediction with AlphaMissense](https://doi.org/10.1126/science.adg7492) · Concept: **Sequence & 3D Foundation Models** · local: `variants/variant_effect_prediction/Accurate proteome-wide missense variant effect prediction with AlphaMissense _ Science.html`
- **Significance:** Predicted proteome-wide missense pathogenicity by fusing folding priors & evolutionary tuning.
> "## Access AlphaMissense predictions: Predictions for human major transcripts and isoforms are provided [here](https://console.cloud.google.com/storage/browser/dm_alphamissense). You can use these files with the Ensembl VEP tool and [AlphaMissense plug-in](https://www.ensembl.org/info/docs/tools/vep/script/vep_plugins.html)." (`GitHub README`)

### [2024] TRIPOD+AI Clinical Standard (`Machine Learning · Framework` · 8,095 cites)
- **Source:** [TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods](https://doi.org/10.1136/bmj-2023-078378) · Concept: **Biomarkers, Risk & Drug Discovery ML** · local: `Medicine/clinical_trials_biostats/clinical prediction models that use regression.pdf`
- **Significance:** Established transparent reporting, calibration & fairness standards for clinical prediction AI.
> "TRIPOD+AI provides harmonised guidance for reporting prediction model studies, irrespective of whether regression modelling or machine learning methods have been used. The new checklist supersedes the TRIPOD 2015 checklist, which should no longer be used." (`Body text`)

### [2024] MedSAM Foundation Vision (`Machine Learning · Invention` · 4,951 cites)
- **Source:** [Segment anything in medical images](https://doi.org/10.1038/s41467-024-44824-z) · Concept: **Medical Vision & OOD Generalization** · local: `Medicine/medical_imaging/Segment anything in medical images _ Nature Communications.html`
- **Significance:** Generalized promptable segment-anything architecture across radiology & pathology modalities.
> "Here we present MedSAM, a foundation model designed for bridging this gap by enabling universal medical image segmentation. The model is developed on a large-scale medical image dataset with 1,570,263 image-mask pairs, covering 10 imaging modalities and over 30 cancer types." (`OpenAlex Abstract`)

### [2024] GraphRAG Global Synthesis (`Machine Learning · Invention` · 3,976 cites)
- **Source:** [From Local to Global: A Graph RAG Approach to Query-Focused Summarization](https://arxiv.org/abs/2404.16130v1) · Concept: **Clinical LLMs, Explainability & Agents** · local: `LLM/From Local to Global_ A Graph RAG Approach to Query-Focused Summarization.html`
- **Significance:** Combined community knowledge graphs with LLM retrieval for corpus-wide synthesis.
> "The use of retrieval-augmented generation (RAG) to retrieve relevant information from an external knowledge source enables large language models (LLMs) to answer questions over private and/or previously unseen document collections." (`Abstract`)

## Agentic Co-Scientists & BioAI (2025–2026) — ESM3, AlphaGenome, diagnostic LLMs & multi-agent co-scientists

### [2025] antiSMASH 8.0 Chemical Ecology (`Biology · Tool` · 986 cites)
- **Source:** [antiSMASH 8.0: extended gene cluster detection capabilities and analyses of chemistry, enzymology, and regulation](https://doi.org/10.1093/nar/gkaf334) · Concept: **Metabolism & Microbiome Ecology** · local: `metabolomics/antiSMASH 8.0_ extended gene cluster detection capabilities and analyses of chemistry, enzymology, and regulation _ Nucleic Acids Research _ Oxford Academic.html`
- **Significance:** Expanded biosynthetic gene cluster discovery across microbial secondary metabolism.
> "Microorganisms synthesize small bioactive compounds through their secondary or specialized metabolism. Those compounds play an important role in" (`OpenAlex Abstract`)

### [2025] AI-Driven Drug Translation (`Biology · Discovery` · 682 cites)
- **Source:** [Artificial intelligence in drug development](https://doi.org/10.1038/s41591-024-03434-4) · Concept: **Biomarkers, Risk & Drug Discovery ML** · local: `Medicine/drug_discovery/Artificial intelligence in drug development _ Nature Medicine.html`
- **Significance:** Synthesized target validation, generative chemistry & clinical trial failure modes.
> "Here we present an overview of recent advancements in AI applications across the entire drug development workflow, encompassing the identification of disease targets, drug discovery, preclinical and clinical studies, and post-market surveillance. Lastly, we critically examine the prevailing challenges to highlight promising future research directions in AI-augmented drug development." (`OpenAlex Abstract`)

### [2025] ESM3 Multimodal Protein LM (`Machine Learning · Invention` · 1,550 cites)
- **Source:** [Simulating 500 million years of evolution with a language model](https://doi.org/10.1126/science.ads0018) · Concept: **Sequence & 3D Foundation Models** · local: `LLM/Simulating 500 million years of evolution with a language model _ Science.html`
- **Significance:** Simulated 500M years of protein evolution to co-generate sequence, structure and function.
> "Here we show that language models trained at scale on evolutionary data can ..." (`Abstract`)

### [2025] AMIE Diagnostic Dialogue AI (`Machine Learning · Invention` · 1,113 cites)
- **Source:** [Towards conversational diagnostic artificial intelligence](https://doi.org/10.1038/s41586-025-08866-7) · Concept: **Clinical LLMs, Explainability & Agents** · local: `Medicine/clinical_ai_llms/Towards conversational diagnostic artificial intelligence _ Nature.html`
- **Significance:** Demonstrated multi-turn diagnostic reasoning matching or exceeding primary-care clinicians.
> "AMIE demonstrated greater diagnostic accuracy and superior performance on 30 out of 32 axes according to the specialist physicians and 25 out of 26 axes according to the patient-actors. Our research has several limitations and should be interpreted with caution." (`OpenAlex Abstract`)

### [2026] Multi-Agent AI Co-Scientist (`Machine Learning · Invention` · 1,387 cites)
- **Source:** [Accelerating scientific discovery with Co-Scientist](https://doi.org/10.1038/s41586-026-10644-y) · Concept: **Clinical LLMs, Explainability & Agents** · local: `MCP/Accelerating scientific discovery with Co-Scientist _ Nature.html`
- **Significance:** Used tournament debate & tool-grounded agents to propose wet-lab validated hypotheses.
> "These real-world validations demonstrate the potential of Co-Scientist to accelerate scientific discovery and usher in an era of AI-empowered scientists. Co-Scientist is an AI system for structured scientific thinking and&nbsp;generates research hypotheses for experimental verification." (`OpenAlex Abstract`)

### [2026] AlphaGenome Cis-Regulatory AI (`Machine Learning · Invention` · 0 cites)
- **Source:** [Predicting non-coding variant effects with AlphaGenome](https://doi.org/10.1038/s41422-026-01249-1) · Concept: **Chromatin, Enhancers & Splicing** · local: `variants/variant_effect_prediction/Predicting non-coding variant effects with AlphaGenome _ Cell Research.html`
- **Significance:** Predicted multi-modal chromatin, splicing & expression consequences from Mb-scale DNA.
> "Predicting how specific DNA changes reshape regulatory activity, therefore, remains a major endeavor in human genetics.Deep learning models trained on large collections of functional genomic measurements have emerged over the past decade as a scalable complement to e" (`Body text`)

## Evolutionary Lineage (How Earlier Inventions Enabled Later Breakthroughs)

- **1981 Least Squares & Regression** `→ grounds` **2002 Variance Stabilization (VSN)**
- **1999 Robust Bayesian Inference** `→ stabilizes` **2002 Variance Stabilization (VSN)**
- **2002 Variance Stabilization (VSN)** `→ evolves into` **2010 TMM RNA-seq Normalization**
- **2010 TMM RNA-seq Normalization** `→ generalizes to` **2017 Compositional Microbiome Math**
- **2017 Compositional Microbiome Math** `→ informs quant in` **2022 DIA-NN Deep Proteomics**
- **1988 N-of-1 Clinical Trials** `→ culminates in` **2024 TRIPOD+AI Clinical Standard**
- **1994 Complex Systems Ontology** `→ formalizes into` **2024 GraphRAG Global Synthesis**
- **1996 Transcriptional Epistasis** `→ scales to` **2007 Human Disease Network**
- **2007 Human Disease Network** `→ enables` **2020 SARS-CoV-2 Host Interactome**
- **2001 2^-ΔΔCT Gene Expression** `→ scales to` **2015 Drop-seq Single-Cell RNA**
- **2015 Drop-seq Single-Cell RNA** `→ requires` **2019 Seurat v3 Multi-Omic Integration**
- **2019 Seurat v3 Multi-Omic Integration** `→ extends spatially to` **2022 cell2location Spatial Mapping**
- **2012 SnpEff Variant Annotation** `→ pairs with` **2022 DeepVariant Neural Variant Calling**
- **2022 DeepVariant Neural Variant Calling** `→ improves on` **2022 T2T-CHM13 Complete Genome**
- **2022 T2T-CHM13 Complete Genome** `→ expands into` **2023 Human Pangenome Reference**
- **2006 Ancestry Eigenanalysis** `→ scales to` **2023 FinnGen Biobank Genetics**
- **2023 FinnGen Biobank Genetics** `→ bridges with` **2023 UK Biobank Plasma pQTLs**
- **2023 UK Biobank Plasma pQTLs** `→ validates targets for` **2025 AI-Driven Drug Translation**
- **2012 cBioPortal Cancer Genomics** `→ supports` **2013 Cancer Genome Landscapes**
- **2013 Cancer Genome Landscapes** `→ guides` **2025 AI-Driven Drug Translation**
- **2016 Deep RL & Tree Search (AlphaGo)** `→ inspires` **2021 AlphaFold 2 Protein Folding**
- **2021 AlphaFold 2 Protein Folding** `→ creates library for` **2023 Foldseek 3D Structure Search**
- **2021 AlphaFold 2 Protein Folding** `→ feeds priors to` **2023 AlphaMissense Variant AI**
- **2021 AlphaFold 2 Protein Folding** `→ evolves into` **2025 ESM3 Multimodal Protein LM**
- **2017 Integrated Gradients XAI** `→ interprets` **2026 AlphaGenome Cis-Regulatory AI**
- **2023 AlphaMissense Variant AI** `→ extends to DNA in` **2026 AlphaGenome Cis-Regulatory AI**
- **2019 T5 Unified Transfer Learning** `→ specializes into` **2023 Med-PaLM Clinical LLM Reasoning**
- **2023 Med-PaLM Clinical LLM Reasoning** `→ advances to` **2025 AMIE Diagnostic Dialogue AI**
- **2019 ilastik Interactive Bioimaging** `→ scales to` **2024 MedSAM Foundation Vision**
- **2024 GraphRAG Global Synthesis** `→ powers` **2026 Multi-Agent AI Co-Scientist**
- **2025 AMIE Diagnostic Dialogue AI** `→ feeds agents in` **2026 Multi-Agent AI Co-Scientist**
- **2021 DIAMOND Tree-of-Life Alignment** `→ mirrors in 3D via` **2023 Foldseek 3D Structure Search**
- **2022 minet Mutual Info GRNs** `→ infers edges for` **2007 Human Disease Network**
- **2022 cell2location Spatial Mapping** `→ aligns niches with` **2024 MedSAM Foundation Vision**
- **2022 DIA-NN Deep Proteomics** `→ complements` **2023 UK Biobank Plasma pQTLs**
- **2024 TRIPOD+AI Clinical Standard** `→ audits` **2025 AMIE Diagnostic Dialogue AI**
