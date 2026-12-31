# Biomedical Knowledge Blueprint — 2 Pillars (Biology × Machine Learning) · 10 Stages · 21 First-Principles Concepts

Reorganized from first principles of **Biology** and **Machine Learning** across **10,913** papers, tools, and datasets in **207** folders: **100% grounded** into **13 Basics of Biology + 8 Basics of Machine Learning** connected by **80** directional links (30 core backbone + 50 secondary/empirical bridges, `1` connected component, avg concept degree `7.62`).

# Pillar I — Basics of Biology (Information & Living Systems) (4,837 primary works)

## 1. DNA & Evolution: What is written in the genome & shaped by evolution? (847 primary works)
*How complete pangenome references, accurate variant calling, natural selection & ancestry decode inherited DNA.*

### Genome Assembly & Variant Calling (588 works · [dossier](wiki/bio_genome_variation.md))
- **Addresses:** Linear haploid genomes omit complex repeats while sequencing errors and low-allele-fraction mosaicism distort genetic calls.
- **Principle:** Telomere-to-telomere assemblies (T2T-CHM13), pangenome graphs (HPRC), deep variant callers (DeepVariant/GATK) & GIAB benchmarks resolve true sequence variation.
- **Drives / Connects:** `→ measures` **Evolution, Selection & Ancestry** (106 shared / 110 cites) · `→ alters` **Chromatin, Enhancers & Splicing** (108 shared / 28 cites) · `→ co-addressed with` **Complex Traits, Rare Disease & Aging** (68 shared / 23 cites) · `→ detects clones` **Cancer Evolution & Drug Resistance** (28 shared / 23 cites)

### Evolution, Selection & Ancestry (692 works · [dossier](wiki/bio_evolution_ancestry.md))
- **Addresses:** Neutral drift, demographic bottlenecks and population stratification confound which genes are truly essential vs. population-specific.
- **Principle:** Population allele catalogs (gnomAD), ancient DNA, phylogenetic orthology & mutational constraint isolate sequences under purifying selection.
- **Drives / Connects:** `→ co-addressed with` **Complex Traits, Rare Disease & Aging** (172 shared / 160 cites) · `→ supervises` **Sequence & 3D Foundation Models** (64 shared / 79 cites) · `→ conserves` **Chromatin, Enhancers & Splicing** (84 shared / 48 cites) · `→ co-addressed with` **Cell Identity, Lineage & Plasticity** (60 shared / 55 cites)

## 2. RNA & Regulation: How are genes switched on, spliced & wired into circuits? (618 primary works)
*How chromatin accessibility, enhancers, alternative splicing & regulatory interactomes route genomic instructions.*

### Chromatin, Enhancers & Splicing (997 works · [dossier](wiki/bio_gene_regulation.md))
- **Addresses:** Over 90% of complex-trait variants lie outside exons, altering cell-type enhancers, chromatin accessibility or RNA splicing rather than coding sequence.
- **Principle:** Chromatin assays (ATAC/ChIP), 3D enhancer-promoter loops, eQTL/sQTL maps (ENCODE/GTEx) & splicing rules explain when and which RNA isoforms are expressed.
- **Drives / Connects:** `→ co-addressed with` **Cell Identity, Lineage & Plasticity** (289 shared / 70 cites) · `→ co-addressed with` **Complex Traits, Rare Disease & Aging** (100 shared / 21 cites) · `→ co-addressed with` **Cancer Evolution & Drug Resistance** (91 shared / 16 cites) · `→ wires` **Gene & Protein Regulatory Networks** (91 shared / 14 cites)

### Gene & Protein Regulatory Networks (419 works · [dossier](wiki/bio_regulatory_networks.md))
- **Addresses:** Single-gene lists miss epistasis, pleiotropy and genetic buffering where distinct perturbations converge onto shared cellular circuits.
- **Principle:** Gene regulatory networks (GRNs), physical protein interactomes, co-expression topology & pathway enrichment (GSEA) localize functional disease modules.
- **Drives / Connects:** `→ programs` **Cell Identity, Lineage & Plasticity** (77 shared / 118 cites) · `→ prioritizes drugs` **Biomarkers, Risk & Drug Discovery ML** (22 shared / 28 cites)

## 3. Proteins & Chemistry: How do proteins, PTMs & metabolites execute biochemistry? (1,044 primary works)
*How mRNA-protein translation, post-translational signaling, HLA peptides & microbial metabolism execute cellular function.*

### Proteome & Translation Dynamics (813 works · [dossier](wiki/bio_proteome_quant.md))
- **Addresses:** mRNA abundance correlates imperfectly with active protein abundance due to translation efficiency, turnover & splice/variant peptides missed by standard search.
- **Principle:** Data-independent mass spectrometry (DIA-NN/MaxLFQ/diaPASEF), ribosome profiling & customized proteogenomic libraries (PEFF/vcf2prot) quantify functional proteomes.
- **Drives / Connects:** `→ anchors` **PTM Signaling & Immunopeptidomics** (87 shared / 141 cites) · `→ builds` **Cell Identity, Lineage & Plasticity** (73 shared / 148 cites) · `→ co-addressed with` **Biomarkers, Risk & Drug Discovery ML** (44 shared / 98 cites) · `→ co-addressed with` **Metabolism & Microbiome Ecology** (53 shared / 50 cites)

### PTM Signaling & Immunopeptidomics (280 works · [dossier](wiki/bio_ptm_signaling.md))
- **Addresses:** Rapid cellular decisions operate via reversible phosphorylation, glycosylation, proteoform cleavage & HLA peptide display invisible to transcriptomics.
- **Principle:** Phosphoproteomics, kinase-substrate mapping, native top-down MS & HLA immunopeptidomics resolve dynamic signal transduction & surface antigen presentation.
- **Drives / Connects:** `→ co-addressed with` **Cell Identity, Lineage & Plasticity** (30 shared / 46 cites) · `→ presents to` **Immunity, Pathogens & Host Defense** (22 shared / 20 cites)

### Metabolism & Microbiome Ecology (410 works · [dossier](wiki/bio_metabolism_microbiome.md))
- **Addresses:** Small-molecule metabolic fluxes and microbial communities co-regulate host physiology, yet chemical diversity & compositional counts resist simple annotation.
- **Principle:** Untargeted LC-MS metabolomics, spectral library matching (GNPS/MassIVE), biosynthetic cluster mining (antiSMASH) & metagenomic profiling map metabolic ecology.
- **Drives / Connects:** `→ fuels` **Cell Identity, Lineage & Plasticity** (28 shared / 12 cites) · `→ modulates` **Immunity, Pathogens & Host Defense** (19 shared / 11 cites) · `→ rewires` **Cancer Evolution & Drug Resistance** (11 shared / 3 cites)

## 4. Cells & Organs: How do molecules organize into cells, tissues & brains? (1,416 primary works)
*How molecular states coalesce into cell lineages, spatial tissue architectures & neural circuits.*

### Cell Identity, Lineage & Plasticity (1,061 works · [dossier](wiki/bio_cell_states.md))
- **Addresses:** Bulk tissue measurements average over heterogeneous cell types, transient progenitor bifurcations and transcriptional plasticity under perturbation.
- **Principle:** Single-cell atlases (HCA/CELLxGENE), trajectory/pseudotime inference, deconvolution & CRISPR perturbation screens map cells as continuous dynamical manifolds.
- **Drives / Connects:** `→ assembles into` **Spatial Tissue Architecture** (121 shared / 105 cites) · `→ maps brain types` **Brain, Neural Circuits & Behavior** (104 shared / 31 cites) · `→ co-addressed with` **Clinical LLMs, Explainability & Agents** (84 shared / 51 cites) · `→ co-addressed with` **Biomarkers, Risk & Drug Discovery ML** (51 shared / 68 cites)

### Spatial Tissue Architecture (260 works · [dossier](wiki/bio_spatial_tissue.md))
- **Addresses:** Tissue dissociation erases morphological context, morphogen gradients & physical cell-cell niches that govern organ physiology and tumor immunity.
- **Principle:** Spatial transcriptomics (Visium/Xenium), cell2location deconvolution, multiplexed protein imaging & instance segmentation (CellSAM/SubCell) map molecular states in situ.
- **Drives / Connects:** `→ shapes` **Immunity, Pathogens & Host Defense** (16 shared / 6 cites)

### Brain, Neural Circuits & Behavior (1,043 works · [dossier](wiki/bio_neurobiology.md))
- **Addresses:** Neurological and psychiatric disorders span decades of silent synaptic and proteinopathy drift before behavioral or cognitive symptoms emerge.
- **Principle:** Tau/amyloid fluid biomarkers, cortico-striatal circuit mapping, structural/functional neuroimaging & circadian/psychiatric genetics connect molecules to cognition.
- **Drives / Connects:** `→ manifests in` **Complex Traits, Rare Disease & Aging** (126 shared / 36 cites) · `→ co-addressed with` **Clinical LLMs, Explainability & Agents** (89 shared / 32 cites) · `→ informs prognosis` **Biomarkers, Risk & Drug Discovery ML** (58 shared / 18 cites)

## 5. Disease & Medicine: Why do living systems fail in cancer, infection & aging? (912 primary works)
*How somatic cancer evolution, host-pathogen immunity & polygenic/rare aging break physiological homeostasis.*

### Cancer Evolution & Drug Resistance (341 works · [dossier](wiki/bio_cancer_evolution.md))
- **Addresses:** Tumors evolve through somatic driver acquisition, chromosomal instability & non-genetic cell plasticity that drive relapse under therapy.
- **Principle:** Multi-cancer clonal reconstruction (TCGA/PCAWG), mutational signatures, ferroptosis/TCA vulnerabilities & combination therapy expose collateral tumor sensitivities.
- **Drives / Connects:** `→ guides targets` **Biomarkers, Risk & Drug Discovery ML** (48 shared / 30 cites)

### Immunity, Pathogens & Host Defense (596 works · [dossier](wiki/bio_immunity_pathogens.md))
- **Addresses:** Rapidly mutating pathogens, antimicrobial resistance & tumor immune evasion continuously outpace static host defenses and vaccines.
- **Principle:** T-cell/CAR-T/checkpoint exhaustion profiling, antigen/antibody repertoires & genomic epidemiology (SARS-CoV-2/AMR) decode the host-pathogen evolutionary arms race.
- **Drives / Connects:** `→ guides immunotherapy` **Biomarkers, Risk & Drug Discovery ML** (42 shared / 16 cites)

### Complex Traits, Rare Disease & Aging (633 works · [dossier](wiki/bio_complex_aging.md))
- **Addresses:** Chronic disease and aging combine thousands of small-effect polygenic loci with rare Mendelian mutations and progressive multi-organ wear.
- **Principle:** Biobank GWAS/WES (UK Biobank/FinnGen), polygenic scores (PGS), clinical curation (ClinVar/ACMG) & organ-specific aging clocks map lifelong disease risk.
- **Drives / Connects:** `→ stratifies risk` **Biomarkers, Risk & Drug Discovery ML** (54 shared / 37 cites)

# Pillar II — Basics of Machine Learning (Statistical & Computational Inference) (6,076 primary works)

## 1. Data & Noise: How do we clean raw biological measurements & scale pipelines? (1,816 primary works)
*How batch normalization, compositional rigor, containers & workflow engines turn noisy assays into FAIR ML features.*

### Noise, Batch & Compositional Bias (523 works · [dossier](wiki/ml_noise_bias.md))
- **Addresses:** Raw biological assays suffer from batch effects, library-size shifts, zero-inflation & simplex compositionality that create spurious patterns before modeling.
- **Principle:** Surrogate variable analysis (sva/ComBat), TMM/variance stabilization, empirical Bayes shrinkage (limma/DESeq2) & log-ratio transforms remove technical nuisance.
- **Drives / Connects:** `→ debiases batches` **Cell Identity, Lineage & Plasticity** (108 shared / 75 cites) · `→ co-addressed with` **Chromatin, Enhancers & Splicing** (110 shared / 14 cites) · `→ cleans for` **Missing Data, FDR & Calibration** (74 shared / 17 cites) · `→ normalizes runs` **Proteome & Translation Dynamics** (40 shared / 40 cites)

### Reproducible Pipelines & FAIR Data (2,275 works · [dossier](wiki/ml_data_engineering.md))
- **Addresses:** Ad-hoc scripts, unversioned dependencies, mismatched identifiers & single-core loops prevent multi-terabyte cross-cohort ML training and reproducibility.
- **Principle:** Declarative workflow engines (Nextflow/nf-core/Snakemake), GPU/columnar stores (Polars-bio), containers & FAIR biomedical ontologies standardize inputs.
- **Drives / Connects:** `→ co-addressed with` **Proteome & Translation Dynamics** (157 shared / 118 cites) · `→ co-addressed with` **Cell Identity, Lineage & Plasticity** (173 shared / 51 cites) · `→ equips tools` **Clinical LLMs, Explainability & Agents** (189 shared / 28 cites) · `→ co-addressed with` **Chromatin, Enhancers & Splicing** (146 shared / 10 cites)

## 2. Statistical Rigor: How do we handle missingness, multiple testing & uncertainty? (1,120 primary works)
*How MNAR imputation, FDR control, hierarchical Bayes & sample-size calibration prevent false discoveries.*

### Missing Data, FDR & Calibration (1,544 works · [dossier](wiki/ml_stats_uncertainty.md))
- **Addresses:** Non-random missingness (MNAR), multiple hypothesis testing across 20,000 features, underpowered cohorts & uncalibrated probabilities cause generalization failure.
- **Principle:** Hierarchical Bayesian priors, informative missingness models, Benjamini-Hochberg FDR/q-value control & sample-size power theory calibrate statistical inference.
- **Drives / Connects:** `→ models MNAR` **Proteome & Translation Dynamics** (108 shared / 84 cites) · `→ co-addressed with` **Cell Identity, Lineage & Plasticity** (95 shared / 41 cites) · `→ co-addressed with` **Brain, Neural Circuits & Behavior** (83 shared / 13 cites) · `→ bounds` **Causal Inference & Counterfactuals** (84 shared / 4 cites)

## 3. Representation AI: How do neural networks learn DNA, protein & tissue representations? (618 primary works)
*How genomic/protein foundation models, 3D structure prediction & vision models learn invariant biological representations.*

### Sequence & 3D Foundation Models (548 works · [dossier](wiki/ml_sequence_structure_ai.md))
- **Addresses:** Raw DNA nucleotides and protein sequences lack labeled functional annotations for nearly all missense variants, enhancers & novel protein folds.
- **Principle:** Self-supervised genomic & protein transformers (AlphaGenome, Evo2, Enformer, ESM, AlphaMissense), AlphaFold/OpenFold & Foldseek learn structure and function from sequence.
- **Drives / Connects:** `→ co-addressed with` **Clinical LLMs, Explainability & Agents** (54 shared / 60 cites) · `→ predicts cis-effects` **Chromatin, Enhancers & Splicing** (64 shared / 29 cites) · `→ accelerates binders` **Biomarkers, Risk & Drug Discovery ML** (24 shared / 38 cites) · `→ predicts fold` **Proteome & Translation Dynamics** (24 shared / 20 cites)

### Medical Vision & OOD Generalization (239 works · [dossier](wiki/ml_medical_vision.md))
- **Addresses:** Clinical vision models frequently memorize hospital scanner/stain shortcuts (spurious correlations) and collapse under out-of-distribution (OOD) deployment shifts.
- **Principle:** Self-supervised histopathology/radiology encoders (WSI/CXR), cross-center domain invariance, OOD uncertainty auditing & multimodal imaging alignment generalize across hospitals.
- **Drives / Connects:** `→ feeds copilots` **Clinical LLMs, Explainability & Agents** (49 shared / 71 cites) · `→ augments` **Biomarkers, Risk & Drug Discovery ML** (29 shared / 20 cites) · `→ segments histology` **Spatial Tissue Architecture** (6 shared / 6 cites)

## 4. Causal Inference: How do we separate true cause-and-effect from confounding? (440 primary works)
*How Mendelian randomization, doubly robust estimators & collider-bias control isolate causal targets from correlation.*

### Causal Inference & Counterfactuals (535 works · [dossier](wiki/ml_causal_inference.md))
- **Addresses:** Supervised ML predictors exploit observational confounding, selection/collider bias & the Table-2 fallacy, failing when interventions change the data distribution.
- **Principle:** Genetic instrumental variables (pQTL Mendelian randomization), doubly robust/g-formula estimators & target-trial emulation recover interventional causal effects.
- **Drives / Connects:** `→ disentangles MR` **Complex Traits, Rare Disease & Aging** (55 shared / 37 cites) · `→ validates` **Biomarkers, Risk & Drug Discovery ML** (23 shared / 2 cites)

## 5. Clinical & Agentic AI: How do predictive models, drug ML & LLMs guide decisions? (2,082 primary works)
*How calibrated risk models, ADMET/drug discovery ML, explainable LLMs & scientific agents translate into clinical action.*

### Biomarkers, Risk & Drug Discovery ML (669 works · [dossier](wiki/ml_clinical_prediction.md))
- **Addresses:** Clinical translation stalls when prognostic risk scores fail prospective hospital calibration and Phase II/III drug targets lack human efficacy or ADMET safety.
- **Principle:** Time-to-event clinical ML (TRIPOD+AI), plasma/liquid biomarkers, EHR models (MIMIC) & graph/multi-omic drug-target & ADMET models (Open Targets/ChEMBL/DepMap) guide decisions.
- **Drives / Connects:** `→ grounds` **Clinical LLMs, Explainability & Agents** (83 shared / 87 cites)

### Clinical LLMs, Explainability & Agents (2,000 works · [dossier](wiki/ml_reasoning_agents.md))
- **Addresses:** Black-box predictions, fragmented literature & ungrounded hallucinations limit trust in autonomous scientific hypothesis generation and clinical decision support.
- **Principle:** Medical reasoning LLMs (Med-PaLM/AMIE), interpretable attribution, strict clinical benchmarks (MedQA/HealthBench) & tool-grounded MCP AI co-scientists keep models verifiable.
- **Drives / Connects:** `→ synthesizes` **Gene & Protein Regulatory Networks** (19 shared / 29 cites)

