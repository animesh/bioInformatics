# Unified Biomedical Knowledge Graph — First-Principles Summary

- **Live Interactive Explorer:** [https://animesh.github.io/bioInformatics/](https://animesh.github.io/bioInformatics/) (source: [https://github.com/animesh/bioInformatics](https://github.com/animesh/bioInformatics))
- **Total Cataloged Items:** **10,913** across **207** folders (`1042` Medicine + `1110` variants + `44` Pathology + `101` GWAS + `86` Oncology + `3330` Biostats, Causal & BioAI + `1140` Neuro, Immuno & Bio + `1064` Proteomics & MS + `1561` Single-Cell & Omics + `1435` ML, DL & Foundation AI)
- **Verified Source & Quote Coverage:** **10,069 / 10,913** (92.3%) with external URL · **4,219** with DOI/arXiv/PMID · **3,017** with Open-Access PDF/fulltext URL · **10,656 / 10,913** (97.6%) with non-title excerpt quote (**257** title-only fallbacks) · **6,125** with code links · **2,426** with dataset/benchmark links
- **First-Principles Architecture:** **100% grounded** into **2 Pillars (13 Basics of Biology + 8 Basics of Machine Learning) across 10 Aligned Stages**, interconnected by **80** typed & empirical links (30 backbone, `1` connected component, avg concept degree **7.62**)
- **Chronological Timeline:** **7 Eras (1981 → 2026)** · **45** grounded milestone breakthroughs · **36** directional evolutionary lineage links ([TIMELINE_OF_DISCOVERIES.md](./TIMELINE_OF_DISCOVERIES.md))
- **Full Network Structure:** **12,228** nodes · **48,868** edges · **10** hyperedges · **1** connected component · average item degree **6.8** (only **26** degree-1 items / 0.24%)
- **Core Guides & Exports:** [graph.html](./graph.html) · [TIMELINE_OF_DISCOVERIES.md](./TIMELINE_OF_DISCOVERIES.md) · [EVIDENCE_QUOTES_BY_CONCEPT.md](./EVIDENCE_QUOTES_BY_CONCEPT.md) · [IDEA_HIERARCHY.md](./IDEA_HIERARCHY.md) · [CONCEPTS_GUIDE.md](./CONCEPTS_GUIDE.md) · [concepts_index.json](./concepts_index.json) · [unified_literature_catalog.csv](./unified_literature_catalog.csv) · [reproduce_corpus.py](./reproduce_corpus.py)

## 1. The 2 Pillars × 5 Aligned Stages (Biology × Machine Learning)

| Pillar | Stage | Question | Primary Works | Concepts | Scope |
| :--- | :--- | :--- | ---: | ---: | :--- |
| Basics of Biology | **1. DNA & Evolution** | What is written in the genome & shaped by evolution? | 847 | 2 | How complete pangenome references, accurate variant calling, natural selection & ancestry decode inherited DNA. |
| Basics of Biology | **2. RNA & Regulation** | How are genes switched on, spliced & wired into circuits? | 618 | 2 | How chromatin accessibility, enhancers, alternative splicing & regulatory interactomes route genomic instructions. |
| Basics of Biology | **3. Proteins & Chemistry** | How do proteins, PTMs & metabolites execute biochemistry? | 1,044 | 3 | How mRNA-protein translation, post-translational signaling, HLA peptides & microbial metabolism execute cellular function. |
| Basics of Biology | **4. Cells & Organs** | How do molecules organize into cells, tissues & brains? | 1,416 | 3 | How molecular states coalesce into cell lineages, spatial tissue architectures & neural circuits. |
| Basics of Biology | **5. Disease & Medicine** | Why do living systems fail in cancer, infection & aging? | 912 | 3 | How somatic cancer evolution, host-pathogen immunity & polygenic/rare aging break physiological homeostasis. |
| Basics of Machine Learning | **1. Data & Noise** | How do we clean raw biological measurements & scale pipelines? | 1,816 | 2 | How batch normalization, compositional rigor, containers & workflow engines turn noisy assays into FAIR ML features. |
| Basics of Machine Learning | **2. Statistical Rigor** | How do we handle missingness, multiple testing & uncertainty? | 1,120 | 1 | How MNAR imputation, FDR control, hierarchical Bayes & sample-size calibration prevent false discoveries. |
| Basics of Machine Learning | **3. Representation AI** | How do neural networks learn DNA, protein & tissue representations? | 618 | 2 | How genomic/protein foundation models, 3D structure prediction & vision models learn invariant biological representations. |
| Basics of Machine Learning | **4. Causal Inference** | How do we separate true cause-and-effect from confounding? | 440 | 1 | How Mendelian randomization, doubly robust estimators & collider-bias control isolate causal targets from correlation. |
| Basics of Machine Learning | **5. Clinical & Agentic AI** | How do predictive models, drug ML & LLMs guide decisions? | 2,082 | 2 | How calibrated risk models, ADMET/drug discovery ML, explainable LLMs & scientific agents translate into clinical action. |

## 2. The 21 First-Principles Concepts & Landmark Literature

### [Biology] 1. DNA & Evolution: What is written in the genome & shaped by evolution?

#### Genome Assembly & Variant Calling (588 works)
- **What It Addresses:** Linear haploid genomes omit complex repeats while sequencing errors and low-allele-fraction mosaicism distort genetic calls.
- **Core Principle:** Telomere-to-telomere assemblies (T2T-CHM13), pangenome graphs (HPRC), deep variant callers (DeepVariant/GATK) & GIAB benchmarks resolve true sequence variation.
- **Connected To:** `measures` **Evolution, Selection & Ancestry** (106 shared / 110 cites) · `alters` **Chromatin, Enhancers & Splicing** (108 shared / 28 cites) · `co-addressed with` **Complex Traits, Rare Disease & Aging** (68 shared / 23 cites) · `standardizes` **Reproducible Pipelines & FAIR Data** (113 shared / 17 cites)

| Year | Title | Citations | Original Source / OA / Code |
| :--- | :--- | ---: | :--- |
| 2021 | Twelve years of SAMtools and BCFtools | 18093 | [source](https://academic.oup.com/gigascience/article/10/2/giab008/6137722?login=true) · [OA](https://academic.oup.com/gigascience/article-pdf/10/2/giab008/36332246/giab008.pdf) · [code](https://github.com/samtools/samtools) |
| 2012 | SnpEff: Genetic variant annotation and functional effect prediction toolbox (local repos | 13500 | [source](https://github.com/pcingola/SnpEff) · [OA](https://www.tandfonline.com/doi/pdf/10.4161/fly.19695?needAccess=true&role=button) · [code](https://github.com/pcingola/SnpEff) |
| 2022 | The complete sequence of a human genome | 3612 | [source](https://www.science.org/doi/10.1126/science.abj6987) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC9186530/) · [code](https://github.com/marbl/CHM13) |

#### Evolution, Selection & Ancestry (692 works)
- **What It Addresses:** Neutral drift, demographic bottlenecks and population stratification confound which genes are truly essential vs. population-specific.
- **Core Principle:** Population allele catalogs (gnomAD), ancient DNA, phylogenetic orthology & mutational constraint isolate sequences under purifying selection.
- **Connected To:** `co-addressed with` **Complex Traits, Rare Disease & Aging** (172 shared / 160 cites) · `supervises` **Sequence & 3D Foundation Models** (64 shared / 79 cites) · `conserves` **Chromatin, Enhancers & Splicing** (84 shared / 48 cites) · `measures` **Genome Assembly & Variant Calling** (106 shared / 110 cites)

| Year | Title | Citations | Original Source / OA / Code |
| :--- | :--- | ---: | :--- |
| 2021 | Twelve years of SAMtools and BCFtools | 18093 | [source](https://academic.oup.com/gigascience/article/10/2/giab008/6137722?login=true) · [OA](https://academic.oup.com/gigascience/article-pdf/10/2/giab008/36332246/giab008.pdf) · [code](https://github.com/samtools/samtools) |
| 2010 | A scaling normalization method for differential expression analysis of RNA-seq data | 8322 | [source](https://genomebiology.biomedcentral.com/articles/10.1186/gb-2010-11-3-r25) · [OA](https://genomebiology.biomedcentral.com/counter/pdf/10.1186/gb-2010-11-3-r25) · [code](https://cran.r-project.org/package=statmod) |
| 2021 | Sensitive protein alignments at tree-of-life scale using DIAMOND | 5758 | [source](https://www.nature.com/articles/s41592-021-01101-x) · [OA](https://www.nature.com/articles/s41592-021-01101-x.pdf) · [code](https://github.com/bbuchfink/diamond) |

### [Biology] 2. RNA & Regulation: How are genes switched on, spliced & wired into circuits?

#### Chromatin, Enhancers & Splicing (997 works)
- **What It Addresses:** Over 90% of complex-trait variants lie outside exons, altering cell-type enhancers, chromatin accessibility or RNA splicing rather than coding sequence.
- **Core Principle:** Chromatin assays (ATAC/ChIP), 3D enhancer-promoter loops, eQTL/sQTL maps (ENCODE/GTEx) & splicing rules explain when and which RNA isoforms are expressed.
- **Connected To:** `co-addressed with` **Cell Identity, Lineage & Plasticity** (289 shared / 70 cites) · `co-addressed with` **Complex Traits, Rare Disease & Aging** (100 shared / 21 cites) · `co-addressed with` **Cancer Evolution & Drug Resistance** (91 shared / 16 cites) · `co-addressed with` **Reproducible Pipelines & FAIR Data** (146 shared / 10 cites) · `alters` **Genome Assembly & Variant Calling** (108 shared / 28 cites)

| Year | Title | Citations | Original Source / OA / Code |
| :--- | :--- | ---: | :--- |
| 2001 | Analysis of Relative Gene Expression Data Using Real-Time Quantitative PCR and the 2−ΔΔC | 194943 | [source](https://www.sciencedirect.com/science/article/pii/S1046202301912629?via%3Dihub=) |
| 2010 | A scaling normalization method for differential expression analysis of RNA-seq data | 8322 | [source](https://genomebiology.biomedcentral.com/articles/10.1186/gb-2010-11-3-r25) · [OA](https://genomebiology.biomedcentral.com/counter/pdf/10.1186/gb-2010-11-3-r25) · [code](https://cran.r-project.org/package=statmod) |
| 2023 | Large Language Models Encode Clinical Knowledge | 7699 | [source](https://arxiv.org/abs/2212.13138v1) · [OA](https://www.nature.com/articles/s41586-023-06291-2.pdf) |

#### Gene & Protein Regulatory Networks (419 works)
- **What It Addresses:** Single-gene lists miss epistasis, pleiotropy and genetic buffering where distinct perturbations converge onto shared cellular circuits.
- **Core Principle:** Gene regulatory networks (GRNs), physical protein interactomes, co-expression topology & pathway enrichment (GSEA) localize functional disease modules.
- **Connected To:** `programs` **Cell Identity, Lineage & Plasticity** (77 shared / 118 cites) · `prioritizes drugs` **Biomarkers, Risk & Drug Discovery ML** (22 shared / 28 cites) · `wires` **Chromatin, Enhancers & Splicing** (91 shared / 14 cites) · `co-addressed with` **Reproducible Pipelines & FAIR Data** (57 shared / 27 cites)

| Year | Title | Citations | Original Source / OA / Code |
| :--- | :--- | ---: | :--- |
| 2010 | What is flux balance analysis? | 4565 | [source](https://www.nature.com/articles/nbt.1614) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC3108565/) |
| 2021 | Enrichr | 3742 | [source](https://maayanlab.cloud/Enrichr/) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC8152575/) · [code](https://github.com/nybell/drugsets) |
| 2007 | The human disease network \| Proceedings of the National Academy of Sciences | 3682 | [source](https://www.pnas.org/doi/10.1073/pnas.0701361104) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC1885563/) |

### [Biology] 3. Proteins & Chemistry: How do proteins, PTMs & metabolites execute biochemistry?

#### Proteome & Translation Dynamics (813 works)
- **What It Addresses:** mRNA abundance correlates imperfectly with active protein abundance due to translation efficiency, turnover & splice/variant peptides missed by standard search.
- **Core Principle:** Data-independent mass spectrometry (DIA-NN/MaxLFQ/diaPASEF), ribosome profiling & customized proteogenomic libraries (PEFF/vcf2prot) quantify functional proteomes.
- **Connected To:** `anchors` **PTM Signaling & Immunopeptidomics** (87 shared / 141 cites) · `builds` **Cell Identity, Lineage & Plasticity** (73 shared / 148 cites) · `co-addressed with` **Biomarkers, Risk & Drug Discovery ML** (44 shared / 98 cites) · `co-addressed with` **Reproducible Pipelines & FAIR Data** (157 shared / 118 cites) · `models MNAR` **Missing Data, FDR & Calibration** (108 shared / 84 cites)

| Year | Title | Citations | Original Source / OA / Code |
| :--- | :--- | ---: | :--- |
| 2011 | Global quantification of mammalian gene expression control | 7454 | [source](https://www.nature.com/articles/nature10098) · [OA](https://edoc.mdc-berlin.de/id/eprint/11664/1/11664oa.pdf) |
| 2014 | Accurate Proteome-wide Label-free Quantification by Delayed Normalization and Maximal Pe | 5575 | [source](https://doi.org/10.1074/mcp.M113.031591) · [OA](https://www.mcponline.org/content/mcprot/13/9/2513.full.pdf) |
| 2016 | The MaxQuant computational platform for mass spectrometry&ndash;based shotgun proteomics | 5027 | [source](https://doi.org/10.1038/nprot.2016.136) |

#### PTM Signaling & Immunopeptidomics (280 works)
- **What It Addresses:** Rapid cellular decisions operate via reversible phosphorylation, glycosylation, proteoform cleavage & HLA peptide display invisible to transcriptomics.
- **Core Principle:** Phosphoproteomics, kinase-substrate mapping, native top-down MS & HLA immunopeptidomics resolve dynamic signal transduction & surface antigen presentation.
- **Connected To:** `co-addressed with` **Cell Identity, Lineage & Plasticity** (30 shared / 46 cites) · `presents to` **Immunity, Pathogens & Host Defense** (22 shared / 20 cites) · `anchors` **Proteome & Translation Dynamics** (87 shared / 141 cites)

| Year | Title | Citations | Original Source / OA / Code |
| :--- | :--- | ---: | :--- |
| 2010 | Quantitative Phosphoproteomics Reveals Widespread Full Phosphorylation Site Occupancy Du | 1669 | [source](https://www.science.org/doi/10.1126/scisignal.2000475) |
| 2023 | An atlas of substrate specificities for the human serine/threonine kinome | 803 | [source](https://www.nature.com/articles/s41586-022-05575-3) · [OA](https://www.nature.com/articles/s41586-022-05575-3.pdf) |
| 2022 | Regulation and function of the mammalian tricarboxylic acid cycle | 665 | [source](https://www.jbc.org/article/S0021-9258(22)01281-9/fulltext) · [OA](https://doi.org/10.1016/j.jbc.2022.102838) |

#### Metabolism & Microbiome Ecology (410 works)
- **What It Addresses:** Small-molecule metabolic fluxes and microbial communities co-regulate host physiology, yet chemical diversity & compositional counts resist simple annotation.
- **Core Principle:** Untargeted LC-MS metabolomics, spectral library matching (GNPS/MassIVE), biosynthetic cluster mining (antiSMASH) & metagenomic profiling map metabolic ecology.
- **Connected To:** `fuels` **Cell Identity, Lineage & Plasticity** (28 shared / 12 cites) · `modulates` **Immunity, Pathogens & Host Defense** (19 shared / 11 cites) · `rewires` **Cancer Evolution & Drug Resistance** (11 shared / 3 cites) · `co-addressed with` **Proteome & Translation Dynamics** (53 shared / 50 cites) · `fixes simplex bias` **Noise, Batch & Compositional Bias** (23 shared / 18 cites)

| Year | Title | Citations | Original Source / OA / Code |
| :--- | :--- | ---: | :--- |
| 2021 | eggNOG-mapper v2: Functional Annotation, Orthology Assignments, and Domain Prediction at | 5943 | [source](https://academic.oup.com/mbe/article/38/12/5825/6379734?login=true) · [OA](https://academic.oup.com/mbe/article-pdf/38/12/5825/41714617/msab293.pdf) · [code](https://github.com/eggnogdb/eggnog-mapper) |
| 2016 | Deep Neural Networks for YouTube Recommendations | 5224 | [source](https://doi.org/10.1145/2959100.2959190) · [OA](https://dl.acm.org/ft_gateway.cfm?id=2959190&type=pdf) |
| 2017 | Differential Abundance Analysis | 3451 | [source](https://doi.org/10.3389/fmicb.2017.02224) · [OA](https://www.frontiersin.org/articles/10.3389/fmicb.2017.02224/pdf) |

### [Biology] 4. Cells & Organs: How do molecules organize into cells, tissues & brains?

#### Cell Identity, Lineage & Plasticity (1,061 works)
- **What It Addresses:** Bulk tissue measurements average over heterogeneous cell types, transient progenitor bifurcations and transcriptional plasticity under perturbation.
- **Core Principle:** Single-cell atlases (HCA/CELLxGENE), trajectory/pseudotime inference, deconvolution & CRISPR perturbation screens map cells as continuous dynamical manifolds.
- **Connected To:** `assembles into` **Spatial Tissue Architecture** (121 shared / 105 cites) · `maps brain types` **Brain, Neural Circuits & Behavior** (104 shared / 31 cites) · `co-addressed with` **Clinical LLMs, Explainability & Agents** (84 shared / 51 cites) · `co-addressed with` **Chromatin, Enhancers & Splicing** (289 shared / 70 cites) · `co-addressed with` **Reproducible Pipelines & FAIR Data** (173 shared / 51 cites)

| Year | Title | Citations | Original Source / OA / Code |
| :--- | :--- | ---: | :--- |
| 2019 | Comprehensive Integration of Single-Cell Data | 15411 | [source](https://www.sciencedirect.com/science/article/pii/S0092867419305598?via%3Dihub=) · [OA](https://www.cell.com/article/S0092867419305598/pdf) · [code](https://github.com/satijalab/seurat) |
| 2015 | Highly Parallel Genome-wide Expression Profiling of Individual Cells Using Nanoliter Dro | 7428 | [source](https://www.sciencedirect.com/science/article/pii/S0092867415005498?via%3Dihub=) · [OA](https://www.cell.com/article/S0092867415005498/pdf) |
| 2006 | Population Structure and Eigenanalysis | 5685 | [source](https://journals.plos.org/plosgenetics/article?id=10.1371%2Fjournal.pgen.0020190) · [OA](https://journals.plos.org/plosgenetics/article/file?id=10.1371/journal.pgen.0020190&type=printable) |

#### Spatial Tissue Architecture (260 works)
- **What It Addresses:** Tissue dissociation erases morphological context, morphogen gradients & physical cell-cell niches that govern organ physiology and tumor immunity.
- **Core Principle:** Spatial transcriptomics (Visium/Xenium), cell2location deconvolution, multiplexed protein imaging & instance segmentation (CellSAM/SubCell) map molecular states in situ.
- **Connected To:** `shapes` **Immunity, Pathogens & Host Defense** (16 shared / 6 cites) · `assembles into` **Cell Identity, Lineage & Plasticity** (121 shared / 105 cites) · `segments histology` **Medical Vision & OOD Generalization** (6 shared / 6 cites)

| Year | Title | Citations | Original Source / OA / Code |
| :--- | :--- | ---: | :--- |
| 2016 | Dissecting the multicellular ecosystem of metastatic melanoma by single-cell RNA-seq | 5146 | [source](https://www.science.org/doi/10.1126/science.aad0501) · [OA](https://science.sciencemag.org/content/sci/352/6282/189.full.pdf) |
| 2019 | ilastik: interactive machine learning for (bio)image analysis | 3808 | [source](https://pubmed.ncbi.nlm.nih.gov/31570887/) · [OA](http://archiv.ub.uni-heidelberg.de/volltextserver/28283/7/Berg_ilastik_2020.pdf) |
| 2019 | An Integrative Model of Cellular States, Plasticity, and Genetics for Glioblastoma | 3005 | [source](https://www.sciencedirect.com/science/article/pii/S0092867419306877?via%3Dihub=) · [OA](https://www.cell.com/article/S0092867419306877/pdf) |

#### Brain, Neural Circuits & Behavior (1,043 works)
- **What It Addresses:** Neurological and psychiatric disorders span decades of silent synaptic and proteinopathy drift before behavioral or cognitive symptoms emerge.
- **Core Principle:** Tau/amyloid fluid biomarkers, cortico-striatal circuit mapping, structural/functional neuroimaging & circadian/psychiatric genetics connect molecules to cognition.
- **Connected To:** `manifests in` **Complex Traits, Rare Disease & Aging** (126 shared / 36 cites) · `co-addressed with` **Clinical LLMs, Explainability & Agents** (89 shared / 32 cites) · `informs prognosis` **Biomarkers, Risk & Drug Discovery ML** (58 shared / 18 cites) · `maps brain types` **Cell Identity, Lineage & Plasticity** (104 shared / 31 cites) · `co-addressed with` **Chromatin, Enhancers & Splicing** (89 shared / 11 cites)

| Year | Title | Citations | Original Source / OA / Code |
| :--- | :--- | ---: | :--- |
| 2006 | Using thematic analysis in psychology | 309141 | [source](https://www.tandfonline.com/doi/abs/10.1191/1478088706qp063oa) · [OA](https://uwe-repository.worktribe.com/output/1043060) |
| 2024 | Dementia prevention, intervention, and care: 2024 report of the Lancet standing Commissi | 5430 | [source](https://www.thelancet.com/journals/lancet/article/PIIS0140-6736(24)01296-0/fulltext) · [OA](https://discovery.ucl.ac.uk/id/eprint/10196488/1/Livingston_Lancet%20Commission%20accepted%20version.pdf) |
| 2024 | Dementia prevention, intervention, and care: 2024 report of the Lancet standing Commissi | 5430 | [source](https://www.thelancet.com/journals/lancet/article/PIIS0140-6736(24)01296-0/fulltext) · [OA](https://discovery.ucl.ac.uk/id/eprint/10196488/1/Livingston_Lancet%20Commission%20accepted%20version.pdf) |

### [Biology] 5. Disease & Medicine: Why do living systems fail in cancer, infection & aging?

#### Cancer Evolution & Drug Resistance (341 works)
- **What It Addresses:** Tumors evolve through somatic driver acquisition, chromosomal instability & non-genetic cell plasticity that drive relapse under therapy.
- **Core Principle:** Multi-cancer clonal reconstruction (TCGA/PCAWG), mutational signatures, ferroptosis/TCA vulnerabilities & combination therapy expose collateral tumor sensitivities.
- **Connected To:** `guides targets` **Biomarkers, Risk & Drug Discovery ML** (48 shared / 30 cites) · `co-addressed with` **Chromatin, Enhancers & Splicing** (91 shared / 16 cites) · `escapes into` **Cell Identity, Lineage & Plasticity** (56 shared / 35 cites)

| Year | Title | Citations | Original Source / OA / Code |
| :--- | :--- | ---: | :--- |
| 2012 | The cBio Cancer Genomics Portal: An Open Platform for Exploring Multidimensional Cancer  | 19084 | [source](https://aacrjournals.org/cancerdiscovery/article/2/5/401/3246/The-cBio-Cancer-Genomics-Portal-An-Open-Platform) · [OA](https://www.ncbi.nlm.nih.gov/pmc/articles/3956037) |
| 2013 | Cancer Genome Landscapes | 9105 | [source](https://www.science.org/doi/full/10.1126/science.1235122) · [OA](http://europepmc.org/articles/PMC3749880) |
| 2013 | Cancer Genome Landscapes | 9105 | [source](https://www.science.org/doi/full/10.1126/science.1235122) · [OA](http://europepmc.org/articles/PMC3749880) |

#### Immunity, Pathogens & Host Defense (596 works)
- **What It Addresses:** Rapidly mutating pathogens, antimicrobial resistance & tumor immune evasion continuously outpace static host defenses and vaccines.
- **Core Principle:** T-cell/CAR-T/checkpoint exhaustion profiling, antigen/antibody repertoires & genomic epidemiology (SARS-CoV-2/AMR) decode the host-pathogen evolutionary arms race.
- **Connected To:** `guides immunotherapy` **Biomarkers, Risk & Drug Discovery ML** (42 shared / 16 cites) · `co-addressed with` **Chromatin, Enhancers & Splicing** (88 shared / 10 cites) · `co-addressed with` **Proteome & Translation Dynamics** (35 shared / 63 cites)

| Year | Title | Citations | Original Source / OA / Code |
| :--- | :--- | ---: | :--- |
| 2019 | 2019 Novel Coronavirus COVID-19 (2019-nCoV) Data Repository by Johns Hopkins CSSE | 10649 | [source](https://doi.org/10.1016/S1473-3099(20)30120-1) · [OA](https://www.thelancet.com/article/S1473309920301201/pdf) |
| 2020 | A SARS-CoV-2 protein interaction map reveals targets for drug repurposing | 4771 | [source](https://www.nature.com/articles/s41586-020-2286-9) · [OA](https://www.nature.com/articles/s41586-020-2286-9.pdf) · [code](https://github.com/kroganlab/mist) |
| 2020 | A guide to cancer immunotherapy: from T cell basic science to clinical practice | 4661 | [source](https://www.nature.com/articles/s41577-020-0306-5) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC7238960/pdf/) |

#### Complex Traits, Rare Disease & Aging (633 works)
- **What It Addresses:** Chronic disease and aging combine thousands of small-effect polygenic loci with rare Mendelian mutations and progressive multi-organ wear.
- **Core Principle:** Biobank GWAS/WES (UK Biobank/FinnGen), polygenic scores (PGS), clinical curation (ClinVar/ACMG) & organ-specific aging clocks map lifelong disease risk.
- **Connected To:** `stratifies risk` **Biomarkers, Risk & Drug Discovery ML** (54 shared / 37 cites) · `co-addressed with` **Evolution, Selection & Ancestry** (172 shared / 160 cites) · `manifests in` **Brain, Neural Circuits & Behavior** (126 shared / 36 cites)

| Year | Title | Citations | Original Source / OA / Code |
| :--- | :--- | ---: | :--- |
| 2023 | FinnGen provides genetic insights from a well-phenotyped isolated population | 5469 | [source](https://www.nature.com/articles/s41586-022-05473-8) · [OA](https://doi.org/10.1038/s41586-022-05473-8) · [code](https://github.com/hail-is/hail) |
| 2023 | FinnGen provides genetic insights from a well-phenotyped isolated population | 5469 | [source](https://pubmed.ncbi.nlm.nih.gov/36653562/) · [OA](https://doi.org/10.1038/s41586-022-05473-8) |
| 2021 | Enrichr | 3742 | [source](https://maayanlab.cloud/Enrichr/) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC8152575/) · [code](https://github.com/nybell/drugsets) |

### [Machine Learning] 1. Data & Noise: How do we clean raw biological measurements & scale pipelines?

#### Noise, Batch & Compositional Bias (523 works)
- **What It Addresses:** Raw biological assays suffer from batch effects, library-size shifts, zero-inflation & simplex compositionality that create spurious patterns before modeling.
- **Core Principle:** Surrogate variable analysis (sva/ComBat), TMM/variance stabilization, empirical Bayes shrinkage (limma/DESeq2) & log-ratio transforms remove technical nuisance.
- **Connected To:** `debiases batches` **Cell Identity, Lineage & Plasticity** (108 shared / 75 cites) · `co-addressed with` **Chromatin, Enhancers & Splicing** (110 shared / 14 cites) · `cleans for` **Missing Data, FDR & Calibration** (74 shared / 17 cites) · `scales` **Reproducible Pipelines & FAIR Data** (113 shared / 10 cites)

| Year | Title | Citations | Original Source / OA / Code |
| :--- | :--- | ---: | :--- |
| 2010 | A scaling normalization method for differential expression analysis of RNA-seq data | 8322 | [source](https://genomebiology.biomedcentral.com/articles/10.1186/gb-2010-11-3-r25) · [OA](https://genomebiology.biomedcentral.com/counter/pdf/10.1186/gb-2010-11-3-r25) · [code](https://cran.r-project.org/package=statmod) |
| 2012 | The sva package for removing batch effects and other unwanted variation in high-throughp | 6354 | [source](https://academic.oup.com/bioinformatics/article/28/6/882/311263?login=false) · [OA](https://academic.oup.com/bioinformatics/article-pdf/28/6/882/48880603/bioinformatics_28_6_882.pdf) |
| 2014 | Accurate Proteome-wide Label-free Quantification by Delayed Normalization and Maximal Pe | 5575 | [source](https://doi.org/10.1074/mcp.M113.031591) · [OA](https://www.mcponline.org/content/mcprot/13/9/2513.full.pdf) |

#### Reproducible Pipelines & FAIR Data (2,275 works)
- **What It Addresses:** Ad-hoc scripts, unversioned dependencies, mismatched identifiers & single-core loops prevent multi-terabyte cross-cohort ML training and reproducibility.
- **Core Principle:** Declarative workflow engines (Nextflow/nf-core/Snakemake), GPU/columnar stores (Polars-bio), containers & FAIR biomedical ontologies standardize inputs.
- **Connected To:** `co-addressed with` **Proteome & Translation Dynamics** (157 shared / 118 cites) · `co-addressed with` **Cell Identity, Lineage & Plasticity** (173 shared / 51 cites) · `equips tools` **Clinical LLMs, Explainability & Agents** (189 shared / 28 cites)

| Year | Title | Citations | Original Source / OA / Code |
| :--- | :--- | ---: | :--- |
| 2021 | Supplementary Information for Highly accurate protein structure prediction with AlphaFol | 51371 | [source](https://doi.org/10.1038/s41586-021-03819-2) · [OA](https://www.nature.com/articles/s41586-021-03819-2.pdf) |
| 2021 | eggNOG-mapper v2: Functional Annotation, Orthology Assignments, and Domain Prediction at | 5943 | [source](https://academic.oup.com/mbe/article/38/12/5825/6379734?login=true) · [OA](https://academic.oup.com/mbe/article-pdf/38/12/5825/41714617/msab293.pdf) · [code](https://github.com/eggnogdb/eggnog-mapper) |
| 2016 | The MaxQuant computational platform for mass spectrometry&ndash;based shotgun proteomics | 5027 | [source](https://doi.org/10.1038/nprot.2016.136) |

### [Machine Learning] 2. Statistical Rigor: How do we handle missingness, multiple testing & uncertainty?

#### Missing Data, FDR & Calibration (1,544 works)
- **What It Addresses:** Non-random missingness (MNAR), multiple hypothesis testing across 20,000 features, underpowered cohorts & uncalibrated probabilities cause generalization failure.
- **Core Principle:** Hierarchical Bayesian priors, informative missingness models, Benjamini-Hochberg FDR/q-value control & sample-size power theory calibrate statistical inference.
- **Connected To:** `models MNAR` **Proteome & Translation Dynamics** (108 shared / 84 cites) · `co-addressed with` **Cell Identity, Lineage & Plasticity** (95 shared / 41 cites) · `co-addressed with` **Brain, Neural Circuits & Behavior** (83 shared / 13 cites) · `co-addressed with` **Reproducible Pipelines & FAIR Data** (102 shared / 20 cites) · `cleans for` **Noise, Batch & Compositional Bias** (74 shared / 17 cites)

| Year | Title | Citations | Original Source / OA / Code |
| :--- | :--- | ---: | :--- |
| 2020 | nf-core/rnaseq: Citations | 4609 | [source](https://doi.org/10.1038/s41587-020-0439-x) · [OA](https://www.biorxiv.org/content/biorxiv/early/2019/05/26/610741.full.pdf) |
| 2020 | Calculating the sample size required for developing a clinical prediction model | 3791 | [source](https://www.bmj.com/content/368/bmj.m441) · [OA](https://research.manchester.ac.uk/en/publications/31377f98-93c7-415d-a2b0-38b128b5d881) |
| 2022 | Sample Size Justification | 3599 | [source](https://online.ucpress.edu/collabra/article/8/1/33267/120491/Sample-Size-Justification) · [OA](https://doi.org/10.1525/collabra.33267) · [code](https://github.com/Lakens/sample_size_justification) |

### [Machine Learning] 3. Representation AI: How do neural networks learn DNA, protein & tissue representations?

#### Sequence & 3D Foundation Models (548 works)
- **What It Addresses:** Raw DNA nucleotides and protein sequences lack labeled functional annotations for nearly all missense variants, enhancers & novel protein folds.
- **Core Principle:** Self-supervised genomic & protein transformers (AlphaGenome, Evo2, Enformer, ESM, AlphaMissense), AlphaFold/OpenFold & Foldseek learn structure and function from sequence.
- **Connected To:** `co-addressed with` **Clinical LLMs, Explainability & Agents** (54 shared / 60 cites) · `predicts cis-effects` **Chromatin, Enhancers & Splicing** (64 shared / 29 cites) · `accelerates binders` **Biomarkers, Risk & Drug Discovery ML** (24 shared / 38 cites) · `supervises` **Evolution, Selection & Ancestry** (64 shared / 79 cites) · `co-addressed with` **Reproducible Pipelines & FAIR Data** (55 shared / 10 cites)

| Year | Title | Citations | Original Source / OA / Code |
| :--- | :--- | ---: | :--- |
| 2021 | Supplementary Information for Highly accurate protein structure prediction with AlphaFol | 51371 | [source](https://doi.org/10.1038/s41586-021-03819-2) · [OA](https://www.nature.com/articles/s41586-021-03819-2.pdf) |
| 2006 | The Consensus Coding Sequences of Human Breast and Colorectal Cancers | 3674 | [source](https://doi.org/10.1126/science.1133427) |
| 2023 | Fast and accurate protein structure search with Foldseek | 3236 | [source](https://www.nature.com/articles/s41587-023-01773-0) · [OA](https://www.nature.com/articles/s41587-023-01773-0.pdf) · [code](https://github.com/simd-everywhere/simde) |

#### Medical Vision & OOD Generalization (239 works)
- **What It Addresses:** Clinical vision models frequently memorize hospital scanner/stain shortcuts (spurious correlations) and collapse under out-of-distribution (OOD) deployment shifts.
- **Core Principle:** Self-supervised histopathology/radiology encoders (WSI/CXR), cross-center domain invariance, OOD uncertainty auditing & multimodal imaging alignment generalize across hospitals.
- **Connected To:** `feeds copilots` **Clinical LLMs, Explainability & Agents** (49 shared / 71 cites) · `augments` **Biomarkers, Risk & Drug Discovery ML** (29 shared / 20 cites) · `segments histology` **Spatial Tissue Architecture** (6 shared / 6 cites)

| Year | Title | Citations | Original Source / OA / Code |
| :--- | :--- | ---: | :--- |
| 2024 | Segment anything in medical images | 4951 | [source](https://www.nature.com/articles/s41467-024-44824-z) · [OA](https://www.nature.com/articles/s41467-024-44824-z.pdf) · [code](https://github.com/bowang-lab/MedSAM) |
| 2022 | AI in health and medicine | 4387 | [source](https://www.nature.com/articles/s41591-021-01614-0?fromPaywallRec=true) |
| 2023 | Artificial Intelligence and Machine Learning in Clinical Medicine, 2023 | 1441 | [source](https://www.nejm.org/doi/full/10.1056/NEJMra2302038) |

### [Machine Learning] 4. Causal Inference: How do we separate true cause-and-effect from confounding?

#### Causal Inference & Counterfactuals (535 works)
- **What It Addresses:** Supervised ML predictors exploit observational confounding, selection/collider bias & the Table-2 fallacy, failing when interventions change the data distribution.
- **Core Principle:** Genetic instrumental variables (pQTL Mendelian randomization), doubly robust/g-formula estimators & target-trial emulation recover interventional causal effects.
- **Connected To:** `disentangles MR` **Complex Traits, Rare Disease & Aging** (55 shared / 37 cites) · `validates` **Biomarkers, Risk & Drug Discovery ML** (23 shared / 2 cites) · `bounds` **Missing Data, FDR & Calibration** (84 shared / 4 cites) · `prioritizes for` **Sequence & 3D Foundation Models** (2 shared / 1 cites)

| Year | Title | Citations | Original Source / OA / Code |
| :--- | :--- | ---: | :--- |
| 2023 | Plasma proteomic associations with genetics and health in the UK Biobank | 2210 | [source](https://www.nature.com/articles/s41586-023-06592-6) · [OA](https://www.nature.com/articles/s41586-023-06592-6.pdf) |
| 2021 | Large-scale integration of the plasma proteome with genetics and disease | 1848 | [source](https://www.nature.com/articles/s41588-021-00978-w) · [code](https://github.com/lh3/bwa) |
| 2023 | Logs with Zeros? Some Problems and Solutions | 1493 | [source](https://academic.oup.com/qje/article/139/2/891/7473710?login=true) · [OA](https://arxiv.org/pdf/2212.06080) |

### [Machine Learning] 5. Clinical & Agentic AI: How do predictive models, drug ML & LLMs guide decisions?

#### Biomarkers, Risk & Drug Discovery ML (669 works)
- **What It Addresses:** Clinical translation stalls when prognostic risk scores fail prospective hospital calibration and Phase II/III drug targets lack human efficacy or ADMET safety.
- **Core Principle:** Time-to-event clinical ML (TRIPOD+AI), plasma/liquid biomarkers, EHR models (MIMIC) & graph/multi-omic drug-target & ADMET models (Open Targets/ChEMBL/DepMap) guide decisions.
- **Connected To:** `grounds` **Clinical LLMs, Explainability & Agents** (83 shared / 87 cites) · `co-addressed with` **Proteome & Translation Dynamics** (44 shared / 98 cites) · `co-addressed with` **Cell Identity, Lineage & Plasticity** (51 shared / 68 cites)

| Year | Title | Citations | Original Source / OA / Code |
| :--- | :--- | ---: | :--- |
| 2024 | TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use  | 8095 | [source](https://doi.org/10.1136/bmj-2023-078378) · [OA](https://www.bmj.com/content/bmj/385/bmj-2023-078378.full.pdf) |
| 2018 | Drug repurposing: progress, challenges and recommendations | 5464 | [source](https://www.nature.com/articles/nrd.2018.168) |
| 2020 | A SARS-CoV-2 protein interaction map reveals targets for drug repurposing | 4771 | [source](https://www.nature.com/articles/s41586-020-2286-9) · [OA](https://www.nature.com/articles/s41586-020-2286-9.pdf) · [code](https://github.com/kroganlab/mist) |

#### Clinical LLMs, Explainability & Agents (2,000 works)
- **What It Addresses:** Black-box predictions, fragmented literature & ungrounded hallucinations limit trust in autonomous scientific hypothesis generation and clinical decision support.
- **Core Principle:** Medical reasoning LLMs (Med-PaLM/AMIE), interpretable attribution, strict clinical benchmarks (MedQA/HealthBench) & tool-grounded MCP AI co-scientists keep models verifiable.
- **Connected To:** `synthesizes` **Gene & Protein Regulatory Networks** (19 shared / 29 cites) · `equips tools` **Reproducible Pipelines & FAIR Data** (189 shared / 28 cites) · `grounds` **Biomarkers, Risk & Drug Discovery ML** (83 shared / 87 cites)

| Year | Title | Citations | Original Source / OA / Code |
| :--- | :--- | ---: | :--- |
| 2019 | Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer | 33150 | [source](https://arxiv.org/abs/1910.10683v3?_hsmi=254068358&_hsenc=p2ANqtz-9Z8HrMGXplrFwMiWCeEY5aH4VPdBxpm5KSjA9UOGVxUNeb26xyHeTo4_IqL6hvDxaGr6j7TMcm2I3apCo8FFC6g_6Rog) · [OA](https://jmlr.org/papers/volume21/20-074/20-074.pdf) |
| 2016 | Mastering the game of Go with deep neural networks and tree search | 23379 | [source](https://doi.org/10.1038/nature16961) |
| 2021 | Physics-informed machine learning | 13858 | [source](https://www.nature.com/articles/s42254-021-00314-5) · [OA](https://www.osti.gov/servlets/purl/2282016) · [code](https://github.com/NeuroDiffGym/neurodiffeq) |

## 3. Top Knowledge Graph Hubs & Cross-Domain Bridges

| Hub Entity | Connections (Degree) |
| :--- | ---: |
| Supplementary Information for Highly accurate protein structure prediction with AlphaFold | 163 |
| animesh/PoCA | 153 |
| Acquisition and Analysis of DIA-Based Proteomic Data: A Comprehensive Survey in 2023 | 148 |
| Best practices for single-cell analysis across modalities | 126 |
| Genome-wide association studies | 99 |
| Comprehensive Integration of Single-Cell Data | 99 |
| Applications of single-cell RNA sequencing in drug discovery and development | 92 |
| Mass-spectrometry-based proteomics: from single cells to clinical applications | 91 |
| Accurate Proteome-wide Label-free Quantification by Delayed Normalization and Maximal Peptide Ratio Extraction, Termed M | 89 |
| Current best practices in single‐cell RNA‐seq analysis: a tutorial | Molecular Systems Biology | 86 |

## 4. Network Science Benchmark & Interoperable Exports (`graphifyy 0.9.129` + `leidenalg`)

- **Modularity Comparison:** `igraph` + `leidenalg` (**Q = 0.6462**, 17 clusters) vs. 10-Stage Partition (**Q = 0.505**) vs. `graphify` Default (**Q = 0.4953**)
- **Backbone Density:** Max k-core = **16**, with **1407** core literature items in `k >= 8` and **10** cross-corpus scientific hyperedges
- **Duplicate Version Links:** Detected and linked **224** intra-folder saved duplicates (`same_work_version`) plus **287** cross-folder shared works
- **Exports:** [graph.html](./graph.html) · [vosviewer_network.json](./vosviewer_network.json) · [wiki/index.md](./wiki/index.md) · [graph.graphml](./graph.graphml) · [graph.json](./graph.json)

**Top Structural Pillars (PageRank):** animesh/PoCA (`PR=0.00162`) · Supplementary Information for Highly accurate protein struct (`PR=0.00116`) · Acquisition and Analysis of DIA-Based Proteomic Data: A Comp (`PR=0.00093`) · Best practices for single-cell analysis across modalities (`PR=0.00085`) · LeoM93/BiologicalRandomWalks (`PR=0.00084`)

**Top Cross-Domain Bridges (Betweenness):** Specificity, length and luck drive gene rankings in associat (`BTW=0.00539`) · diaTracer enables spectrum-centric analysis of diaPASEF prot (`BTW=0.00457`) · Supplementary Information for Highly accurate protein struct (`BTW=0.00456`) · Three-dimensional genome rewiring in loci with human acceler (`BTW=0.00407`) · Expanding the human proteome with microproteins and peptidei (`BTW=0.00394`)

**Scientific Hyperedges:** Genome Sequence AI & Evolutionary Constraint (13) · Pangenomes, Long Reads & GIAB Variant Benchmarking (14) · DIA Mass Spectrometry, Proteogenomics & Plasma Proteomes (13) · AlphaFold 3D Structure & Generative Protein Design (14) · Single-Cell Plasticity & Spatial Tissue Microenvironments (17) · Clonal Evolution, Tumor Plasticity & Therapy Resistance (13) · Biobank GWAS, Polygenic Risk & Mendelian Randomization (15) · Batch Correction, Missingness & Statistical Calibration (14) · Clinical Reasoning LLMs, Robust Pathology & AI Co-Scientists (13) · Interactome Drug Repurposing & Target Validation Atlases (13)

**Notable Cross-Domain Bridges:**

- **Is French-style health care the answer? Why we should stop idealising other health systems** ↔ **How are RCTs developed and conducted in the NHS? Talk first presented at the White Rose CPD Master Class: Design & Condu** (`related_work`, INFERRED)
- **Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics** ↔ **Under the hood** (`related_work`, INFERRED)
- **genomeSeqVar4Med** ↔ **ECG_DL** (`related_work`, INFERRED)
- **Multi-omics integration from a large human biobank identifies key molecular mechanisms and signatures of atherosclerotic** ↔ **Effect of Evolocumab on Progression of Coronary Disease in Statin-Treated Patients: The GLAGOV Randomized Clinical Trial** (`related_work`, INFERRED)
- **Growing our donated organ supply** ↔ **Algorithms for Optimization** (`related_work`, INFERRED)
