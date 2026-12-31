import csv
import gzip
import json
import math
import os
import random
import re
from collections import Counter, defaultdict
from pathlib import Path

import igraph as ig
import leidenalg
import networkx as nx
import numpy as np
from scipy import sparse

from graphify.analyze import god_nodes, suggest_questions, surprising_connections
from graphify.build import build_from_json
from graphify.cluster import cluster as graphify_cluster, score_all
from graphify.diagnostics import diagnose_extraction
from graphify.export import attach_hyperedges, to_graphml, to_json
from graphify.report import generate
from graphify.validate import assert_valid
from graphify.wiki import to_wiki

OUT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATALOG_JSON = os.path.join(OUT_ROOT, "unified_literature_catalog.json")
CATALOG_JSON_GZ = os.path.join(OUT_ROOT, "unified_literature_catalog.json.gz")
CATALOG_CSV = os.path.join(OUT_ROOT, "unified_literature_catalog.csv")


def load_catalog_obj():
    if os.path.exists(CATALOG_JSON):
        with open(CATALOG_JSON, "r", encoding="utf-8") as f:
            return json.load(f)
    if os.path.exists(CATALOG_JSON_GZ):
        with gzip.open(CATALOG_JSON_GZ, "rt", encoding="utf-8") as f:
            return json.load(f)
    raise FileNotFoundError(f"Neither {CATALOG_JSON} nor {CATALOG_JSON_GZ} found.")

# ---------------------------------------------------------------------------
# 2 Pillars (Basics of Biology & Basics of Machine Learning) x 5 Aligned Stages
# Tuple: (key, short, question, color, stage_col, desc, pillar)
# ---------------------------------------------------------------------------
AXES = [
    # --- Pillar 1: Basics of Biology ---
    (
        "bio_s1_dna",
        "1. DNA & Evolution",
        "What is written in the genome & shaped by evolution?",
        "#F97316",
        0,
        "How complete pangenome references, accurate variant calling, natural selection & ancestry decode inherited DNA.",
        "biology",
    ),
    (
        "bio_s2_rna",
        "2. RNA & Regulation",
        "How are genes switched on, spliced & wired into circuits?",
        "#EAB308",
        1,
        "How chromatin accessibility, enhancers, alternative splicing & regulatory interactomes route genomic instructions.",
        "biology",
    ),
    (
        "bio_s3_protein",
        "3. Proteins & Chemistry",
        "How do proteins, PTMs & metabolites execute biochemistry?",
        "#10B981",
        2,
        "How mRNA-protein translation, post-translational signaling, HLA peptides & microbial metabolism execute cellular function.",
        "biology",
    ),
    (
        "bio_s4_cell",
        "4. Cells & Organs",
        "How do molecules organize into cells, tissues & brains?",
        "#06B6D4",
        3,
        "How molecular states coalesce into cell lineages, spatial tissue architectures & neural circuits.",
        "biology",
    ),
    (
        "bio_s5_disease",
        "5. Disease & Medicine",
        "Why do living systems fail in cancer, infection & aging?",
        "#F43F5E",
        4,
        "How somatic cancer evolution, host-pathogen immunity & polygenic/rare aging break physiological homeostasis.",
        "biology",
    ),
    # --- Pillar 2: Basics of Machine Learning ---
    (
        "ml_s1_data",
        "1. Data & Noise",
        "How do we clean raw biological measurements & scale pipelines?",
        "#6366F1",
        0,
        "How batch normalization, compositional rigor, containers & workflow engines turn noisy assays into FAIR ML features.",
        "ml",
    ),
    (
        "ml_s2_stats",
        "2. Statistical Rigor",
        "How do we handle missingness, multiple testing & uncertainty?",
        "#8B5CF6",
        1,
        "How MNAR imputation, FDR control, hierarchical Bayes & sample-size calibration prevent false discoveries.",
        "ml",
    ),
    (
        "ml_s3_repr",
        "3. Representation AI",
        "How do neural networks learn DNA, protein & tissue representations?",
        "#A855F7",
        2,
        "How genomic/protein foundation models, 3D structure prediction & vision models learn invariant biological representations.",
        "ml",
    ),
    (
        "ml_s4_causal",
        "4. Causal Inference",
        "How do we separate true cause-and-effect from confounding?",
        "#EC4899",
        3,
        "How Mendelian randomization, doubly robust estimators & collider-bias control isolate causal targets from correlation.",
        "ml",
    ),
    (
        "ml_s5_clinical",
        "5. Clinical & Agentic AI",
        "How do predictive models, drug ML & LLMs guide decisions?",
        "#3B82F6",
        4,
        "How calibrated risk models, ADMET/drug discovery ML, explainable LLMs & scientific agents translate into clinical action.",
        "ml",
    ),
]

# ---------------------------------------------------------------------------
# 21 Non-Redundant First-Principles Concepts (13 Biology + 8 Machine Learning)
# ---------------------------------------------------------------------------
BASE_IDEAS = [
    # --- Basics of Biology (13) ---
    {
        "id": "bio_genome_variation",
        "pillar": "biology",
        "axis": "bio_s1_dna",
        "stage_col": 0,
        "row": 0,
        "label": "Genome Assembly & Variant Calling",
        "short": "Genome & Variant Calling",
        "problem": "Linear haploid genomes omit complex repeats while sequencing errors and low-allele-fraction mosaicism distort genetic calls.",
        "mechanism": "Telomere-to-telomere assemblies (T2T-CHM13), pangenome graphs (HPRC), deep variant callers (DeepVariant/GATK) & GIAB benchmarks resolve true sequence variation.",
        "pattern": r"\b(pangenome|hprc|t2t-chm13|chm13|telomere-to-telomere|structural variant|genome assembly|de novo assembly|long[- ]read|nanopore|pacbio|haplotype[- ]resolved|synteny|variation graph|pggb|minigraph|minimap2|mummer|copy number|cnv|deepvariant|deepsomatic|gatk|haplotypecaller|mutect|clair3|dragen|varscan|variant call|giab|hg002|hap\.py|vcfeval|samtools|bcftools|htslib|snpeff|snpsift|fastvep|vcf|mosaic mutation|sequencing error|read mapping|basecall)\b",
        "hints": {"variants", "genomics"},
    },
    {
        "id": "bio_evolution_ancestry",
        "pillar": "biology",
        "axis": "bio_s1_dna",
        "stage_col": 0,
        "row": 1,
        "label": "Evolution, Selection & Ancestry",
        "short": "Evolution & Ancestry",
        "problem": "Neutral drift, demographic bottlenecks and population stratification confound which genes are truly essential vs. population-specific.",
        "mechanism": "Population allele catalogs (gnomAD), ancient DNA, phylogenetic orthology & mutational constraint isolate sequences under purifying selection.",
        "pattern": r"\b(mutational constraint|purifying selection|constraint map|loss[- ]of[- ]function|gnomad|1000 genomes|ancestry|ancient dna|admixture|neandertal|population structure|eigenanalysis|phylogen|coalescent|evolutionary|vertebrate|ortholog|homolog|diamond|tree of life|comparative genomics|germline mutation rate)\b",
        "hints": {"Ancestry", "phylogeny", "variants", "GWAS"},
    },
    {
        "id": "bio_gene_regulation",
        "pillar": "biology",
        "axis": "bio_s2_rna",
        "stage_col": 1,
        "row": 0,
        "label": "Chromatin, Enhancers & Splicing",
        "short": "Chromatin & Splicing",
        "problem": "Over 90% of complex-trait variants lie outside exons, altering cell-type enhancers, chromatin accessibility or RNA splicing rather than coding sequence.",
        "mechanism": "Chromatin assays (ATAC/ChIP), 3D enhancer-promoter loops, eQTL/sQTL maps (ENCODE/GTEx) & splicing rules explain when and which RNA isoforms are expressed.",
        "pattern": r"\b(enhancer|promoter|chromatin|epigenom|epigenetic|atac-?seq|chip-?seq|methylation|transcription factor|tfbs|cis-?regulatory|eqtl|sqtl|alternative splicing|spliceai|splice junction|splicing|isoform|gencode|encode|gtex|uorf|polycomb|non-?coding rna|transcriptional regulation|gene expression control|mrna|transcriptom|rna-?seq)\b",
        "hints": {"transcriptomics", "variants", "enrichment"},
    },
    {
        "id": "bio_regulatory_networks",
        "pillar": "biology",
        "axis": "bio_s2_rna",
        "stage_col": 1,
        "row": 1,
        "label": "Gene & Protein Regulatory Networks",
        "short": "Regulatory Networks",
        "problem": "Single-gene lists miss epistasis, pleiotropy and genetic buffering where distinct perturbations converge onto shared cellular circuits.",
        "mechanism": "Gene regulatory networks (GRNs), physical protein interactomes, co-expression topology & pathway enrichment (GSEA) localize functional disease modules.",
        "pattern": r"\b(interactome|disease module|network medicine|network biology|gene regulatory network|grn|co-expression|wgcna|enrichment map|gene set enrichment|gsea|pathway enrichment|protein[- ]protein interaction|systems biology|pathway analysis|regulon|biocypher)\b",
        "hints": {"network", "enrichment", "cOmics"},
    },
    {
        "id": "bio_proteome_quant",
        "pillar": "biology",
        "axis": "bio_s3_protein",
        "stage_col": 2,
        "row": 0,
        "label": "Proteome & Translation Dynamics",
        "short": "Proteome Quantification",
        "problem": "mRNA abundance correlates imperfectly with active protein abundance due to translation efficiency, turnover & splice/variant peptides missed by standard search.",
        "mechanism": "Data-independent mass spectrometry (DIA-NN/MaxLFQ/diaPASEF), ribosome profiling & customized proteogenomic libraries (PEFF/vcf2prot) quantify functional proteomes.",
        "pattern": r"\b(proteom|proteogenom|mass spectrom|lc-?ms|tandem mass|data[- ]independent acquisition|dia-nn|diann|diapasef|maxlfq|maxquant|ionquant|spectronaut|swath|label[- ]free|shotgun proteom|peptide identification|spectral librar|peff|vcf2prot|msstats|protein abundance|translation dynamics|riboformer|pride|proteomexchange)\b",
        "hints": {"DIA", "MZ1", "proteomics", "proteogenomics", "Plasma"},
    },
    {
        "id": "bio_ptm_signaling",
        "pillar": "biology",
        "axis": "bio_s3_protein",
        "stage_col": 2,
        "row": 1,
        "label": "PTM Signaling & Immunopeptidomics",
        "short": "PTMs & Peptidomics",
        "problem": "Rapid cellular decisions operate via reversible phosphorylation, glycosylation, proteoform cleavage & HLA peptide display invisible to transcriptomics.",
        "mechanism": "Phosphoproteomics, kinase-substrate mapping, native top-down MS & HLA immunopeptidomics resolve dynamic signal transduction & surface antigen presentation.",
        "pattern": r"\b(post[- ]translational|ptm|phosphoproteom|phosphorylation|kinase|substrate specificit|ubiquit|acetyl|glycosyl|glycoproteom|peptidom|immunopeptidom|top[- ]down proteomics|proteoform|hla class|epitope|secretome|extracellular vesicle|exosome|native mass spectrom)\b",
        "hints": {"PTM", "Peptidome", "MZ1"},
    },
    {
        "id": "bio_metabolism_microbiome",
        "pillar": "biology",
        "axis": "bio_s3_protein",
        "stage_col": 2,
        "row": 2,
        "label": "Metabolism & Microbiome Ecology",
        "short": "Metabolism & Microbiome",
        "problem": "Small-molecule metabolic fluxes and microbial communities co-regulate host physiology, yet chemical diversity & compositional counts resist simple annotation.",
        "mechanism": "Untargeted LC-MS metabolomics, spectral library matching (GNPS/MassIVE), biosynthetic cluster mining (antiSMASH) & metagenomic profiling map metabolic ecology.",
        "pattern": r"\b(metabolom|lipidom|metabolite|microbiome|metagenom|16s rrna|microbiota|dysbiosis|gnps|massive|metabolights|antismash|biosynthetic gene cluster|eggnog|kraken|metaphlan|gut|activity metabolomics|metabolic pathway|small-?molecule)\b",
        "hints": {"metabolomics", "microbiome"},
    },
    {
        "id": "bio_cell_states",
        "pillar": "biology",
        "axis": "bio_s4_cell",
        "stage_col": 3,
        "row": 0,
        "label": "Cell Identity, Lineage & Plasticity",
        "short": "Cell Identity & Lineage",
        "problem": "Bulk tissue measurements average over heterogeneous cell types, transient progenitor bifurcations and transcriptional plasticity under perturbation.",
        "mechanism": "Single-cell atlases (HCA/CELLxGENE), trajectory/pseudotime inference, deconvolution & CRISPR perturbation screens map cells as continuous dynamical manifolds.",
        "pattern": r"\b(single[- ]cell|scrna|cell state|cell type|cell identity|deconvolution|trajectory|pseudotime|seurat|scanpy|perturbation|crispr|cell2sentence|human cell atlas|cellxgene|doublet|lineage tracing|differentiation|organoid|atlas of cells)\b",
        "hints": {"singleCell", "cOmics"},
    },
    {
        "id": "bio_spatial_tissue",
        "pillar": "biology",
        "axis": "bio_s4_cell",
        "stage_col": 3,
        "row": 1,
        "label": "Spatial Tissue Architecture",
        "short": "Spatial Tissue Niches",
        "problem": "Tissue dissociation erases morphological context, morphogen gradients & physical cell-cell niches that govern organ physiology and tumor immunity.",
        "mechanism": "Spatial transcriptomics (Visium/Xenium), cell2location deconvolution, multiplexed protein imaging & instance segmentation (CellSAM/SubCell) map molecular states in situ.",
        "pattern": r"\b(spatial transcriptom|spatial omics|spatially resolved|cell2location|visium|xenium|multiplexed imaging|tissue architecture|tumor microenvironment|tme|cell segmentation|nuclei segmentation|cellsam|micro-sam|subcell|histomorpholog|microscopy|ilastik|qupath|labkit|bioimage|mass spectrometry imaging|maldi imaging|human protein atlas)\b",
        "hints": {"Spatial", "ImageQuant", "Pathology"},
    },
    {
        "id": "bio_neurobiology",
        "pillar": "biology",
        "axis": "bio_s4_cell",
        "stage_col": 3,
        "row": 2,
        "label": "Brain, Neural Circuits & Behavior",
        "short": "Neural Circuits & Brain",
        "problem": "Neurological and psychiatric disorders span decades of silent synaptic and proteinopathy drift before behavioral or cognitive symptoms emerge.",
        "mechanism": "Tau/amyloid fluid biomarkers, cortico-striatal circuit mapping, structural/functional neuroimaging & circadian/psychiatric genetics connect molecules to cognition.",
        "pattern": r"\b(alzheimer|dementia|tau|amyloid|parkinson|autism|obsessive[- ]compulsive|ocd|cortico[- ]striatal|sleep|circadian|neurodegenerat|psychiatric|depression|neuron|brain|eeg|fmri|axonal|vagus nerve|cognitive|psychology|wandering mind)\b",
        "hints": {"neuro", "Alzheimers", "OCD"},
    },
    {
        "id": "bio_cancer_evolution",
        "pillar": "biology",
        "axis": "bio_s5_disease",
        "stage_col": 4,
        "row": 0,
        "label": "Cancer Evolution & Drug Resistance",
        "short": "Cancer & Drug Resistance",
        "problem": "Tumors evolve through somatic driver acquisition, chromosomal instability & non-genetic cell plasticity that drive relapse under therapy.",
        "mechanism": "Multi-cancer clonal reconstruction (TCGA/PCAWG), mutational signatures, ferroptosis/TCA vulnerabilities & combination therapy expose collateral tumor sensitivities.",
        "pattern": r"\b(somatic mutation|driver gene|cancer genome|clonal hematopoiesis|clonal evolution|cell-of-origin|multicellular|aneuploidy|tumor suppressor|oncogene|mutational signature|tcga|pcawg|cosmic|cbioportal|myeloma|mgus|leukemia|metasta|carcinogenesis|resistance continuum|drug resistance|cellular adaptation|ferroptosis|tca cycle|succinate|cancer epigenetics|endogenous retrovirus|synthetic lethal|glioblastoma|relapse)\b",
        "hints": {"Oncology", "Myeloma", "variants"},
    },
    {
        "id": "bio_immunity_pathogens",
        "pillar": "biology",
        "axis": "bio_s5_disease",
        "stage_col": 4,
        "row": 1,
        "label": "Immunity, Pathogens & Host Defense",
        "short": "Immunity & Pathogens",
        "problem": "Rapidly mutating pathogens, antimicrobial resistance & tumor immune evasion continuously outpace static host defenses and vaccines.",
        "mechanism": "T-cell/CAR-T/checkpoint exhaustion profiling, antigen/antibody repertoires & genomic epidemiology (SARS-CoV-2/AMR) decode the host-pathogen evolutionary arms race.",
        "pattern": r"\b(immunotherap|t[- ]cell|car-?t|checkpoint|cytotox|immune response|immune profiling|antibody|vaccine|antigen|sars-?cov-?2|covid-?19|long covid|pandemic|viral|pathogen|antimicrobial resistance|amr|malaria|infectious disease|hematolog|cytokine)\b",
        "hints": {"Immuno", "corona", "Oncology", "Medicine"},
    },
    {
        "id": "bio_complex_aging",
        "pillar": "biology",
        "axis": "bio_s5_disease",
        "stage_col": 4,
        "row": 2,
        "label": "Complex Traits, Rare Disease & Aging",
        "short": "Complex Traits & Aging",
        "problem": "Chronic disease and aging combine thousands of small-effect polygenic loci with rare Mendelian mutations and progressive multi-organ wear.",
        "mechanism": "Biobank GWAS/WES (UK Biobank/FinnGen), polygenic scores (PGS), clinical curation (ClinVar/ACMG) & organ-specific aging clocks map lifelong disease risk.",
        "pattern": r"\b(gwas|genome-wide association|polygenic|prs|pgs|heritability|fine-?mapping|ld score|uk biobank|finngen|all of us|rare disease|mendelian|clinvar|decipher|omim|acmg|monogenic|diagnostic yield|aging|ageing|longevity|organ aging|cardiometabolic|multimorbid|epigenetic clock)\b",
        "hints": {"GWAS", "Ageing", "Plasma", "Medicine"},
    },

    # --- Basics of Machine Learning (8) ---
    {
        "id": "ml_noise_bias",
        "pillar": "ml",
        "axis": "ml_s1_data",
        "stage_col": 0,
        "row": 0,
        "label": "Noise, Batch & Compositional Bias",
        "short": "Noise, Batch & Normalization",
        "problem": "Raw biological assays suffer from batch effects, library-size shifts, zero-inflation & simplex compositionality that create spurious patterns before modeling.",
        "mechanism": "Surrogate variable analysis (sva/ComBat), TMM/variance stabilization, empirical Bayes shrinkage (limma/DESeq2) & log-ratio transforms remove technical nuisance.",
        "pattern": r"\b(batch effect|unwanted variation|sva|combat|normalization|scaling normalization|variance stabilization|harmonization|logs with zeros|zero[- ]inflated|compositional|differential expression|deseq2|edger|limma|technical artifact|library size|control genes|preprocessing)\b",
        "hints": {"Batch", "Norm", "diffExpr", "microbiome", "regression", "EDA"},
    },
    {
        "id": "ml_data_engineering",
        "pillar": "ml",
        "axis": "ml_s1_data",
        "stage_col": 0,
        "row": 1,
        "label": "Reproducible Pipelines & FAIR Data",
        "short": "FAIR Pipelines & Ontologies",
        "problem": "Ad-hoc scripts, unversioned dependencies, mismatched identifiers & single-core loops prevent multi-terabyte cross-cohort ML training and reproducibility.",
        "mechanism": "Declarative workflow engines (Nextflow/nf-core/Snakemake), GPU/columnar stores (Polars-bio), containers & FAIR biomedical ontologies standardize inputs.",
        "pattern": r"\b(nextflow|nf-core|snakemake|bioconductor|bashbone|polars|workflow|pipeline|container|docker|singularity|gpu|bigquery|cloud computing|fair data|ontology|ontologies|umls|snomed|knowledge graph|benchmark suite|software engineering|open science|data portal|sparql)\b",
        "hints": {"Bioinformatics", "hpc", "variants", "Medicine", "CICD", "Computing"},
    },
    {
        "id": "ml_stats_uncertainty",
        "pillar": "ml",
        "axis": "ml_s2_stats",
        "stage_col": 1,
        "row": 0,
        "label": "Missing Data, FDR & Calibration",
        "short": "Missingness, FDR & Calibration",
        "problem": "Non-random missingness (MNAR), multiple hypothesis testing across 20,000 features, underpowered cohorts & uncalibrated probabilities cause generalization failure.",
        "mechanism": "Hierarchical Bayesian priors, informative missingness models, Benjamini-Hochberg FDR/q-value control & sample-size power theory calibrate statistical inference.",
        "pattern": r"\b(missing data|missing value|imputation|mnar|mar|false discovery rate|fdr|benjamini|q-?value|multiple testing|power analysis|sample size|mixed[- ]effect|bayesian|uncertainty|calibration|competing risks|replication|reproducibility|null effect|p-?value|statistical test)\b",
        "hints": {"NA", "FDR", "sample", "bayes", "diffExpr", "Survival", "Statistics", "probability", "TFP"},
    },
    {
        "id": "ml_sequence_structure_ai",
        "pillar": "ml",
        "axis": "ml_s3_repr",
        "stage_col": 2,
        "row": 0,
        "label": "Sequence & 3D Foundation Models",
        "short": "Sequence & 3D AI Models",
        "problem": "Raw DNA nucleotides and protein sequences lack labeled functional annotations for nearly all missense variants, enhancers & novel protein folds.",
        "mechanism": "Self-supervised genomic & protein transformers (AlphaGenome, Evo2, Enformer, ESM, AlphaMissense), AlphaFold/OpenFold & Foldseek learn structure and function from sequence.",
        "pattern": r"\b(alphamissense|alphagenome|enformer|borzoi|chrombpnet|bpnet|basenji|evo2|gpn|caduceus|hyenadna|nucleotide transformer|dna language model|genomic language model|missense|pathogenicity|revel|cadd|esm-?1v|esm2|deep mutational scan|saturation mutagenesis|mavedb|variant effect prediction|alphafold|openfold|protein structure|protein folding|foldseek|plm-?blast|protein design|progen|protein language model|protein embedding|uniprot|pdb|mmseqs)\b",
        "hints": {"Structure", "variants", "proteomics", "phylogeny", "DL", "ML", "GNN", "Diffusion"},
    },
    {
        "id": "ml_medical_vision",
        "pillar": "ml",
        "axis": "ml_s3_repr",
        "stage_col": 2,
        "row": 1,
        "label": "Medical Vision & OOD Generalization",
        "short": "Clinical Vision & Domain Shift",
        "problem": "Clinical vision models frequently memorize hospital scanner/stain shortcuts (spurious correlations) and collapse under out-of-distribution (OOD) deployment shifts.",
        "mechanism": "Self-supervised histopathology/radiology encoders (WSI/CXR), cross-center domain invariance, OOD uncertainty auditing & multimodal imaging alignment generalize across hospitals.",
        "pattern": r"\b(digital pathology|histopatholog|whole[- ]slide|wsi|radiology|chest x-?ray|radiograph|ct scan|mri|ultrasound|ophthalmolog|endoscop|cancers of unknown primary|medical image|chexpert|camelyon|pannuke|brats|adni|medical center differences|domain shift|out[- ]of[- ]distribution|ood|fairness)\b",
        "hints": {"Pathology", "Medicine", "ImageQuant", "DL", "ML"},
    },
    {
        "id": "ml_causal_inference",
        "pillar": "ml",
        "axis": "ml_s4_causal",
        "stage_col": 3,
        "row": 0,
        "label": "Causal Inference & Counterfactuals",
        "short": "Causal Inference & MR",
        "problem": "Supervised ML predictors exploit observational confounding, selection/collider bias & the Table-2 fallacy, failing when interventions change the data distribution.",
        "mechanism": "Genetic instrumental variables (pQTL Mendelian randomization), doubly robust/g-formula estimators & target-trial emulation recover interventional causal effects.",
        "pattern": r"\b(causal inference|mendelian randomization|mendelian randomisation|confound|collider|selection bias|table 2 fallacy|propensity score|doubly robust|g-?formula|gformula|instrumental variable|pqtl|olink|scallop|counterfactual|target trial|treatment effect|randomized trial|randomised|covariate adjustment)\b",
        "hints": {"causal", "Survival", "proteogenomics", "Plasma", "GWAS", "epidemiology", "Statistics"},
    },
    {
        "id": "ml_clinical_prediction",
        "pillar": "ml",
        "axis": "ml_s5_clinical",
        "stage_col": 4,
        "row": 0,
        "label": "Biomarkers, Risk & Drug Discovery ML",
        "short": "Risk Prediction & Drug ML",
        "problem": "Clinical translation stalls when prognostic risk scores fail prospective hospital calibration and Phase II/III drug targets lack human efficacy or ADMET safety.",
        "mechanism": "Time-to-event clinical ML (TRIPOD+AI), plasma/liquid biomarkers, EHR models (MIMIC) & graph/multi-omic drug-target & ADMET models (Open Targets/ChEMBL/DepMap) guide decisions.",
        "pattern": r"\b(early cancer detection|early detection|biomarker|liquid biopsy|plasma proteom|prognostic|survival analysis|clinical prediction model|tripod|risk prediction|electronic health record|ehr|emr|mimic|physionet|wearable|biosensor|ecg|triage|readmission|drug discovery|drug repurpos|drug target|target validation|druggable|drug-drug interaction|ddi|chemprop|cheminformatic|admet|off-target|open targets|chembl|pubchem|ccle|gdsc|depmap|cancerrxgene|drug sensitivity|pharmacology|docking)\b",
        "hints": {"Biomarker", "Plasma", "Survival", "Drug", "Medicine", "Oncology", "network", "ISLR", "BioDataML"},
    },
    {
        "id": "ml_reasoning_agents",
        "pillar": "ml",
        "axis": "ml_s5_clinical",
        "stage_col": 4,
        "row": 1,
        "label": "Clinical LLMs, Explainability & Agents",
        "short": "Reasoning LLMs & Agents",
        "problem": "Black-box predictions, fragmented literature & ungrounded hallucinations limit trust in autonomous scientific hypothesis generation and clinical decision support.",
        "mechanism": "Medical reasoning LLMs (Med-PaLM/AMIE), interpretable attribution, strict clinical benchmarks (MedQA/HealthBench) & tool-grounded MCP AI co-scientists keep models verifiable.",
        "pattern": r"\b(large language model|llm|gpt-?4|chatgpt|med-?palm|amie|biogpt|clinical reasoning|differential diagnosis|medical qa|medqa|pubmedqa|healthbench|foundation model|ai scientist|co-?scientist|autonomous.*discover|scientific discovery|agentic|model context protocol|mcp|cognitive debt|explainable|interpretability|shap|deep learning)\b",
        "hints": {"LLM", "MCP", "DL", "ExplainAI", "Medicine", "ML", "Optimization"},
    },
]

# Curated First-Principles Edges: (src, tgt, verb, rationale, is_backbone)
IDEA_RELATIONS = [
    # --- Biology Forward Causal Backbone (Top Track) ---
    ("bio_genome_variation", "bio_evolution_ancestry", "measures", "Resolved haplotypes and variant catalogs quantify divergence, constraint and ancestry structure.", True),
    ("bio_genome_variation", "bio_gene_regulation", "alters", "Genetic variants disrupt transcription factor motifs, chromatin accessibility and splice junctions.", True),
    ("bio_evolution_ancestry", "bio_gene_regulation", "conserves", "Purifying selection highlights evolutionarily conserved enhancers, promoters and splice sites.", True),
    ("bio_gene_regulation", "bio_regulatory_networks", "wires", "Cis-regulatory logic and transcription factors wire context-specific gene regulatory networks.", True),
    ("bio_gene_regulation", "bio_proteome_quant", "translates to", "Alternative splicing and mRNA expression drive protein synthesis under translational control.", True),
    ("bio_regulatory_networks", "bio_cell_states", "programs", "Coordinated regulatory modules stabilize distinct cellular identities and lineage bifurcations.", True),
    ("bio_proteome_quant", "bio_ptm_signaling", "anchors", "Baseline protein abundance calibrates stoichiometry for site-specific PTMs and HLA peptides.", True),
    ("bio_proteome_quant", "bio_cell_states", "builds", "Stoichiometric protein complexes constitute the physical machinery defining cell state.", True),
    ("bio_ptm_signaling", "bio_immunity_pathogens", "presents to", "Kinase cascades and HLA-presented peptides govern T-cell recognition and host defense.", True),
    ("bio_metabolism_microbiome", "bio_cell_states", "fuels", "Metabolic fluxes and microbial small molecules tune epigenetic and transcriptional cell states.", True),
    ("bio_cell_states", "bio_spatial_tissue", "assembles into", "Individual cell states self-organize into structured multicellular tissue microenvironments.", True),
    ("bio_cell_states", "bio_cancer_evolution", "escapes into", "Loss of lineage constraints and cell-state plasticity drive malignant tumor progression.", True),
    ("bio_spatial_tissue", "bio_immunity_pathogens", "shapes", "Tissue niches and immune exclusion barriers dictate checkpoint efficacy and pathogen clearance.", True),
    ("bio_neurobiology", "bio_complex_aging", "manifests in", "Synaptic degeneration, circadian drift & polygenic brain risk drive late-life cognitive decline.", True),

    # --- ML Forward Pipeline Backbone (Bottom Track) ---
    ("ml_data_engineering", "ml_noise_bias", "scales", "Reproducible workflows and FAIR schemas feed standardized assays into batch/count normalization.", True),
    ("ml_noise_bias", "ml_stats_uncertainty", "cleans for", "Batch and compositional normalization removes technical nuisance before error calibration.", True),
    ("ml_stats_uncertainty", "ml_sequence_structure_ai", "calibrates", "Calibrated uncertainty and FDR filtering safeguard deep biological sequence/structure training.", True),
    ("ml_stats_uncertainty", "ml_causal_inference", "bounds", "Power calculations and hierarchical priors quantify finite-sample uncertainty in causal models.", True),
    ("ml_sequence_structure_ai", "ml_causal_inference", "prioritizes for", "Variant pathogenicity and 3D structure scores supply strong functional priors for causal fine-mapping.", True),
    ("ml_medical_vision", "ml_clinical_prediction", "augments", "OOD-robust radiology and pathology embeddings strengthen multimodal clinical risk scores.", True),
    ("ml_causal_inference", "ml_clinical_prediction", "validates", "Mendelian randomization and target-trial emulation de-risk biomarkers and Phase II/III drug targets.", True),
    ("ml_clinical_prediction", "ml_reasoning_agents", "grounds", "Calibrated biomarkers, survival risk & ADMET scores ground trustworthy clinical LLMs and agents.", True),

    # --- Core Vertical Biology <-> ML Bridges (Middle Corridor) ---
    ("ml_data_engineering", "bio_genome_variation", "standardizes", "Containerized Nextflow/GIAB pipelines standardize reproducible genome assembly and variant calling.", True),
    ("ml_stats_uncertainty", "bio_gene_regulation", "controls FDR", "Multiple-testing q-values and mixed models prevent false eQTL/sQTL and differential splicing hits.", True),
    ("ml_sequence_structure_ai", "bio_proteome_quant", "predicts fold", "AlphaFold 3D structures and protein LMs bridge measured peptide abundance to structural mechanism.", True),
    ("ml_medical_vision", "bio_spatial_tissue", "segments histology", "Cell/tissue vision foundation models turn stained pathology slides into quantitative spatial phenotypes.", True),
    ("ml_causal_inference", "bio_complex_aging", "disentangles MR", "Genetic instruments separate causal risk drivers from age/lifestyle confounding in biobank cohorts.", True),
    ("bio_cancer_evolution", "ml_clinical_prediction", "guides targets", "Clonal evolution and collateral resistance expose biomarkers and synthetic-lethal drug targets.", True),
    ("bio_complex_aging", "ml_clinical_prediction", "stratifies risk", "Polygenic scores and organ-aging clocks stratify population screening and clinical prognosis.", True),
    ("ml_reasoning_agents", "bio_regulatory_networks", "synthesizes", "Biomedical LLMs and AI co-scientists query knowledge graphs and interactomes to propose hypotheses.", True),

    # --- Secondary Rich Mechanistic Links ---
    ("bio_genome_variation", "bio_cancer_evolution", "detects clones", "High-sensitivity somatic calling tracks subclonal cancer drivers and mosaicism.", False),
    ("bio_evolution_ancestry", "ml_sequence_structure_ai", "supervises", "Evolutionary MSA and purifying constraint supervise DNA/protein language model representations.", False),
    ("ml_sequence_structure_ai", "bio_gene_regulation", "predicts cis-effects", "Deep genomic models (AlphaGenome/Enformer) predict chromatin and splice effects directly from DNA.", False),
    ("ml_sequence_structure_ai", "ml_clinical_prediction", "accelerates binders", "3D structure prediction and generative protein design accelerate therapeutic binder engineering.", False),
    ("bio_metabolism_microbiome", "bio_immunity_pathogens", "modulates", "Microbial short-chain fatty acids and metabolites modulate systemic immunity.", False),
    ("bio_metabolism_microbiome", "bio_cancer_evolution", "rewires", "TCA-cycle shifts and lipid ferroptosis pathways mediate metabolic tumor resistance.", False),
    ("ml_noise_bias", "bio_cell_states", "debiases batches", "Batch integration prevents donor/protocol artifacts from masquerading as novel single-cell states.", False),
    ("ml_noise_bias", "bio_proteome_quant", "normalizes runs", "Cross-run intensity normalization stabilizes DIA-MS protein quantification.", False),
    ("ml_noise_bias", "bio_metabolism_microbiome", "fixes simplex bias", "Compositional log-ratio transforms resolve spurious correlations in relative microbiome counts.", False),
    ("ml_stats_uncertainty", "bio_proteome_quant", "models MNAR", "Left-censored missingness and peptide FDR control safeguard proteomics quantification.", False),
    ("ml_stats_uncertainty", "ml_clinical_prediction", "prevents overfit", "Strict calibration and competing-risk bounds ensure TRIPOD+AI risk models generalize.", False),
    ("ml_stats_uncertainty", "ml_reasoning_agents", "benchmarks trust", "Confidence calibration and statistical benchmarks govern safe medical LLM evaluation.", False),
    ("bio_neurobiology", "ml_clinical_prediction", "informs prognosis", "Plasma tau/amyloid and brain imaging track pre-symptomatic neurodegenerative prognosis.", False),
    ("bio_immunity_pathogens", "ml_clinical_prediction", "guides immunotherapy", "T-cell exhaustion and neoantigen profiles guide checkpoint, vaccine & antimicrobial discovery.", False),
    ("bio_regulatory_networks", "ml_clinical_prediction", "prioritizes drugs", "Interactome disease modules pinpoint drug repurposing candidates and combinations.", False),
    ("ml_data_engineering", "ml_reasoning_agents", "equips tools", "MCP tool servers, FAIR portals and ontologies equip agentic co-scientists.", False),
    ("bio_cell_states", "bio_neurobiology", "maps brain types", "Single-cell cortical atlases define vulnerable neuronal & glial subtypes in brain disease.", False),
    ("ml_medical_vision", "ml_reasoning_agents", "feeds copilots", "Multimodal radiology/pathology encoders feed diagnostic reasoning copilots.", False),
]

GUIDED_TRAILS = [
    {
        "id": "central_dogma",
        "label": "Central Dogma (DNA → Clinic)",
        "summary": "Follow biological information from inherited DNA variation through chromatin & protein synthesis to cells and disease phenotypes.",
        "steps": ["bio_genome_variation", "bio_gene_regulation", "bio_proteome_quant", "bio_cell_states", "bio_complex_aging"],
    },
    {
        "id": "ml_pipeline",
        "label": "ML Pipeline (Data → Agent)",
        "summary": "Follow how Machine Learning turns noisy raw assays into calibrated statistics, foundation models, causal truth & clinical AI.",
        "steps": ["ml_noise_bias", "ml_stats_uncertainty", "ml_sequence_structure_ai", "ml_causal_inference", "ml_clinical_prediction"],
    },
    {
        "id": "ai_decodes_dna",
        "label": "How AI Decodes the Genome",
        "summary": "See how evolution & variant catalogs train sequence AI (AlphaGenome/AlphaMissense) to decode non-coding enhancers and disease risk.",
        "steps": ["bio_genome_variation", "bio_evolution_ancestry", "ml_sequence_structure_ai", "bio_gene_regulation", "bio_complex_aging"],
    },
    {"id": "cancer_therapy",
        "label": "Cancer Evolution → Therapy",
        "summary": "Trace somatic mutations and plastic cell states into tumor evolution, causal target validation, and precision oncology ML.",
        "steps": ["bio_genome_variation", "bio_cell_states", "bio_cancer_evolution", "ml_causal_inference", "ml_clinical_prediction"],
    },
]

# 7 Historical Eras (Foundations <=1999 -> Agentic Co-Scientists 2025-2026)
TIMELINE_ERAS = [
    {"idx": 0, "id": "era_0", "label": "Foundations", "span": "≤1999", "min_y": 1900, "max_y": 1999, "color": "#94A3B8", "theme": "Statistical rigor, N-of-1 trials & genetic complexity"},
    {"idx": 1, "id": "era_1", "label": "Omics & Population Dawn", "span": "2000–2009", "min_y": 2000, "max_y": 2009, "color": "#F97316", "theme": "Expression profiling, stabilization, ancestry & disease networks"},
    {"idx": 2, "id": "era_2", "label": "Single-Cell, Variants & Deep RL", "span": "2010–2016", "min_y": 2010, "max_y": 2016, "color": "#EAB308", "theme": "TMM RNA-seq, SnpEff, cBioPortal, Drop-seq & deep networks"},
    {"idx": 3, "id": "era_3", "label": "Transformers, DIA & Integration", "span": "2017–2019", "min_y": 2017, "max_y": 2019, "color": "#10B981", "theme": "Attribution AI, compositional rigor, Seurat v3 & transfer learning"},
    {"idx": 4, "id": "era_4", "label": "AlphaFold, Pangenomes & Spatial", "span": "2020–2022", "min_y": 2020, "max_y": 2022, "color": "#06B6D4", "theme": "3D protein folding, T2T complete genome, spatial & DIA-NN"},
    {"idx": 5, "id": "era_5", "label": "Foundation Models & Clinical AI", "span": "2023–2024", "min_y": 2023, "max_y": 2024, "color": "#8B5CF6", "theme": "Pangenomes, pQTLs, Foldseek, AlphaMissense, Med-PaLM & TRIPOD+AI"},
    {"idx": 6, "id": "era_6", "label": "Agentic Co-Scientists & BioAI", "span": "2025–2026", "min_y": 2025, "max_y": 2026, "color": "#3B82F6", "theme": "ESM3, AlphaGenome, diagnostic LLMs & multi-agent co-scientists"},
]

# Curated Breakthrough Milestones grounded directly to catalog records:
# (m_id, era_idx, pillar, kind_tag, short_title, impact, title_regex)
TIMELINE_MILESTONE_SPECS = [
    # Era 0: <=1999
    ("m_least_squares", 0, "ml", "Invention", "Least Squares & Regression", "Laid the mathematical foundation for linear modeling and statistical estimation across biology and ML.", r"gauss and the invention of least squares"),
    ("m_n_of_1_trials", 0, "biology", "Method", "N-of-1 Clinical Trials", "Formalized randomized crossover designs for testing interventions in individual patients.", r"clinician's guide for conducting randomized trials in individual patients"),
    ("m_ontology_systems", 0, "ml", "Framework", "Complex Systems Ontology", "Articulated multi-level causal and ontological hierarchies later formalized in biomedical KGs.", r"^the ontology of complex systems"),
    ("m_epistasis", 0, "biology", "Discovery", "Transcriptional Epistasis", "Showed epistasis and pleiotropy emerge naturally from cis-regulatory transcriptional networks.", r"^epistasis and pleiotropy as natural properties"),
    ("m_robust_bayes", 0, "ml", "Invention", "Robust Bayesian Inference", "Quantified posterior sensitivity and heavy-tailed location/scale calibration.", r"^on robust bayesian analysis"),

    # Era 1: 2000-2009
    ("m_qpcr", 1, "biology", "Invention", "2^-ΔΔCT Gene Expression", "Standardized quantitative PCR normalization across transcriptional perturbation studies.", r"analysis of relative gene expression data using real-time quantitative pcr"),
    ("m_vsn", 1, "ml", "Invention", "Variance Stabilization (VSN)", "Solved intensity-dependent variance heteroscedasticity in high-throughput microarrays.", r"variance stabilization applied to microarray data calibration"),
    ("m_eigen_ancestry", 1, "biology", "Discovery", "Ancestry Eigenanalysis", "Removed population-stratification confounding in GWAS via principal components.", r"^population structure and eigenanalysis$"),
    ("m_disease_network", 1, "biology", "Discovery", "Human Disease Network", "Mapped shared genetic origins across human disorders into an interconnected diseasome.", r"^the human disease network"),
    ("m_minet", 1, "ml", "Tool", "minet Mutual Info GRNs", "Introduced information-theoretic gene regulatory network reconstruction in R/Bioconductor.", r"minet:.*mutual information"),

    # Era 2: 2010-2016
    ("m_tmm", 2, "ml", "Invention", "TMM RNA-seq Normalization", "Corrected library-size and RNA composition bias in count-based differential expression.", r"scaling normalization method for differential expression analysis of rna-seq"),
    ("m_cbioportal", 2, "biology", "Atlas", "cBioPortal Cancer Genomics", "Unified multi-omic somatic mutation, copy-number and clinical survival exploration in cancer.", r"cbio cancer genomics portal"),
    ("m_snpeff", 2, "biology", "Tool", "SnpEff Variant Annotation", "Standardized rapid genomic variant annotation and predicted coding/splicing consequences.", r"^snpeff:"),
    ("m_cancer_landscapes", 2, "biology", "Discovery", "Cancer Genome Landscapes", "Defined mutational driver genes, signaling pathways & clonal evolution across solid tumors.", r"^cancer genome landscapes$"),
    ("m_dropseq", 2, "biology", "Invention", "Drop-seq Single-Cell RNA", "Scaled genome-wide single-cell profiling to thousands of droplets per tissue sample.", r"highly parallel genome-wide expression profiling of individual cells"),
    ("m_alphago", 2, "ml", "Invention", "Deep RL & Tree Search (AlphaGo)", "Demonstrated deep neural value/policy networks with search—precursor to AlphaFold & AI scientists.", r"mastering the game of go with deep neural networks"),

    # Era 3: 2017-2019
    ("m_integrated_grad", 3, "ml", "Invention", "Integrated Gradients XAI", "Provided axiomatic feature attribution for interpreting deep sequence & medical models.", r"axiomatic attribution for deep networks"),
    ("m_comp_micro", 3, "ml", "Discovery", "Compositional Microbiome Math", "Proved relative sequencing counts lie on a simplex and require log-ratio modeling.", r"^microbiome datasets are compositional"),
    ("m_seurat", 3, "biology", "Invention", "Seurat v3 Multi-Omic Integration", "Aligned single-cell states across cohorts, protocols and modalities via canonical anchors.", r"^comprehensive integration of single-cell data$"),
    ("m_ilastik", 3, "ml", "Tool", "ilastik Interactive Bioimaging", "Brought interactive pixel/object machine learning segmentation to biological microscopy.", r"^ilastik: interactive machine learning"),
    ("m_t5", 3, "ml", "Invention", "T5 Unified Transfer Learning", "Unified NLP tasks into text-to-text transformers, paving the way for clinical & Bio-LLMs.", r"exploring the limits of transfer learning with a unified text-to-text"),
    ("m_covid_repo", 3, "biology", "Atlas", "Global Viral Surveillance Atlas", "Demonstrated real-time genomic & epidemiological tracking at planetary pandemic scale.", r"2019 novel coronavirus covid-19"),

    # Era 4: 2020-2022
    ("m_sars_interactome", 4, "biology", "Discovery", "SARS-CoV-2 Host Interactome", "Mapped physical viral-host protein interactions to systematically repurpose drugs.", r"^a sars-cov-2 protein interaction map reveals targets"),
    ("m_samtools", 4, "biology", "Tool", "SAMtools & BCFtools Standard", "Cemented reproducible compressed CRAM/VCF/BCF standards for population-scale genomes.", r"^twelve years of samtools and bcftools$"),
    ("m_alphafold2", 4, "ml", "Invention", "AlphaFold 2 Protein Folding", "Solved 50-year protein structure prediction from MSA & equivariant attention to atomic accuracy.", r"highly accurate protein structure prediction with alphafold"),
    ("m_diamond", 4, "ml", "Tool", "DIAMOND Tree-of-Life Alignment", "Accelerated ultra-fast protein homology search across billions of evolutionary sequences.", r"sensitive protein alignments at tree-of-life scale"),
    ("m_t2t", 4, "biology", "Discovery", "T2T-CHM13 Complete Genome", "Closed the remaining 8% heterochromatic & centromeric gaps in the human reference genome.", r"^the complete sequence of a human genome$"),
    ("m_cell2loc", 4, "biology", "Invention", "cell2location Spatial Mapping", "Integrated single-cell references with spatial transcriptomics to resolve tissue niches.", r"^cell2location maps fine-grained cell types"),
    ("m_diann", 4, "ml", "Invention", "DIA-NN Deep Proteomics", "Applied neural networks and interference correction to high-throughput DIA-PASEF mass spectrometry.", r"dia-pasef data analysis using fragpipe and dia-nn"),
    ("m_deepvariant", 4, "ml", "Tool", "DeepVariant Neural Variant Calling", "Replaced hand-tuned genotyping heuristics with convolutional neural image pileup callers.", r"comparison of gatk and deepvariant"),

    # Era 5: 2023-2024
    ("m_hprc", 5, "biology", "Atlas", "Human Pangenome Reference", "Replaced single-ancestry linear reference with haplotype-resolved pangenome graphs.", r"^a draft human pangenome reference$"),
    ("m_finngen", 5, "biology", "Atlas", "FinnGen Biobank Genetics", "Combined population isolate haplotypes with lifelong EHR registries across 224k+ individuals.", r"^finngen provides genetic insights"),
    ("m_ukb_pqtl", 5, "biology", "Discovery", "UK Biobank Plasma pQTLs", "Connected genetic variation directly to thousands of circulating plasma proteins & disease.", r"^plasma proteomic associations with genetics and health"),
    ("m_foldseek", 5, "ml", "Invention", "Foldseek 3D Structure Search", "Made searching millions of AlphaFold structures as fast as sequence BLAST.", r"^fast and accurate protein structure search with foldseek$"),
    ("m_alphamissense", 5, "ml", "Invention", "AlphaMissense Variant AI", "Predicted proteome-wide missense pathogenicity by fusing folding priors & evolutionary tuning.", r"accurate proteome-wide missense variant effect prediction"),
    ("m_medpalm", 5, "ml", "Invention", "Med-PaLM Clinical LLM Reasoning", "Achieved expert-level clinical QA & reasoning evaluation across MedQA benchmarks.", r"^large language models encode clinical knowledge$"),
    ("m_medsam", 5, "ml", "Invention", "MedSAM Foundation Vision", "Generalized promptable segment-anything architecture across radiology & pathology modalities.", r"^segment anything in medical images$"),
    ("m_tripod_ai", 5, "ml", "Framework", "TRIPOD+AI Clinical Standard", "Established transparent reporting, calibration & fairness standards for clinical prediction AI.", r"^tripod\+ai statement"),
    ("m_graphrag", 5, "ml", "Invention", "GraphRAG Global Synthesis", "Combined community knowledge graphs with LLM retrieval for corpus-wide synthesis.", r"^from local to global: a graph rag"),

    # Era 6: 2025-2026
    ("m_esm3", 6, "ml", "Invention", "ESM3 Multimodal Protein LM", "Simulated 500M years of protein evolution to co-generate sequence, structure and function.", r"^simulating 500 million years of evolution"),
    ("m_amie", 6, "ml", "Invention", "AMIE Diagnostic Dialogue AI", "Demonstrated multi-turn diagnostic reasoning matching or exceeding primary-care clinicians.", r"^towards conversational diagnostic artificial intelligence$"),
    ("m_antismash8", 6, "biology", "Tool", "antiSMASH 8.0 Chemical Ecology", "Expanded biosynthetic gene cluster discovery across microbial secondary metabolism.", r"^antismash 8\.0"),
    ("m_ai_drug_dev", 6, "biology", "Discovery", "AI-Driven Drug Translation", "Synthesized target validation, generative chemistry & clinical trial failure modes.", r"^artificial intelligence in drug development$"),
    ("m_alphagenome", 6, "ml", "Invention", "AlphaGenome Cis-Regulatory AI", "Predicted multi-modal chromatin, splicing & expression consequences from Mb-scale DNA.", r"predicting non-coding variant effects with alphagenome"),
    ("m_coscientist", 6, "ml", "Invention", "Multi-Agent AI Co-Scientist", "Used tournament debate & tool-grounded agents to propose wet-lab validated hypotheses.", r"^accelerating scientific discovery with co-scientist$"),
]

# Curated Evolutionary Lineage Chains: (src_m_id, tgt_m_id, verb)
TIMELINE_LINEAGE_SPECS = [
    ("m_least_squares", "m_vsn", "grounds"),
    ("m_robust_bayes", "m_vsn", "stabilizes"),
    ("m_vsn", "m_tmm", "evolves into"),
    ("m_tmm", "m_comp_micro", "generalizes to"),
    ("m_comp_micro", "m_diann", "informs quant in"),
    ("m_n_of_1_trials", "m_tripod_ai", "culminates in"),
    ("m_ontology_systems", "m_graphrag", "formalizes into"),
    ("m_epistasis", "m_disease_network", "scales to"),
    ("m_disease_network", "m_sars_interactome", "enables"),
    ("m_qpcr", "m_dropseq", "scales to"),
    ("m_dropseq", "m_seurat", "requires"),
    ("m_seurat", "m_cell2loc", "extends spatially to"),
    ("m_snpeff", "m_deepvariant", "pairs with"),
    ("m_deepvariant", "m_t2t", "improves on"),
    ("m_t2t", "m_hprc", "expands into"),
    ("m_eigen_ancestry", "m_finngen", "scales to"),
    ("m_finngen", "m_ukb_pqtl", "bridges with"),
    ("m_ukb_pqtl", "m_ai_drug_dev", "validates targets for"),
    ("m_cbioportal", "m_cancer_landscapes", "supports"),
    ("m_cancer_landscapes", "m_ai_drug_dev", "guides"),
    ("m_alphago", "m_alphafold2", "inspires"),
    ("m_alphafold2", "m_foldseek", "creates library for"),
    ("m_alphafold2", "m_alphamissense", "feeds priors to"),
    ("m_alphafold2", "m_esm3", "evolves into"),
    ("m_integrated_grad", "m_alphagenome", "interprets"),
    ("m_alphamissense", "m_alphagenome", "extends to DNA in"),
    ("m_t5", "m_medpalm", "specializes into"),
    ("m_medpalm", "m_amie", "advances to"),
    ("m_ilastik", "m_medsam", "scales to"),
    ("m_graphrag", "m_coscientist", "powers"),
    ("m_amie", "m_coscientist", "feeds agents in"),
    ("m_diamond", "m_foldseek", "mirrors in 3D via"),
    ("m_minet", "m_disease_network", "infers edges for"),
    ("m_cell2loc", "m_medsam", "aligns niches with"),
    ("m_diann", "m_ukb_pqtl", "complements"),
    ("m_tripod_ai", "m_amie", "audits"),
]

# Canonical benchmark/atlas datasets anchored cleanly to the 21 First-Principles Concepts
CANONICAL_DATASETS = [
    ("Population Biobanks (UK Biobank / FinnGen / All of Us)", "bio_complex_aging", {"UK Biobank", "FinnGen", "All of Us"}),
    ("Cancer Genomics Atlases (TCGA / PCAWG / COSMIC / CPTAC)", "bio_cancer_evolution", {"TCGA", "PCAWG", "COSMIC", "CPTAC"}),
    ("Protein Databases (UniProt / PDB / AlphaFold DB)", "ml_sequence_structure_ai", {"UniProt", "PDB", "AlphaFold DB"}),
    ("Human Pangenome & T2T-CHM13", "bio_genome_variation", {"Human Pangenome", "Human Pangenome (HPRC)", "T2T-CHM13"}),
    ("GEO & dbGaP Repositories", "bio_gene_regulation", {"GEO", "dbGaP"}),
    ("Population Variant Catalogs (gnomAD / 1000 Genomes)", "bio_evolution_ancestry", {"gnomAD", "1000 Genomes"}),
    ("Functional Genomics Atlases (ENCODE / GTEx / EN-TEx)", "bio_gene_regulation", {"ENCODE", "GTEx", "EN-TEx"}),
    ("Proteomics Repositories (PRIDE / ProteomeXchange)", "bio_proteome_quant", {"PRIDE", "ProteomeXchange"}),
    ("Ensembl", "bio_genome_variation", {"Ensembl"}),
    ("Clinical Variant Databases (ClinVar / OMIM / DECIPHER)", "bio_complex_aging", {"ClinVar", "OMIM", "DECIPHER"}),
    ("Human Protein Atlas & Spatial Atlases (HPA / Visium / Xenium)", "bio_spatial_tissue", {"Human Protein Atlas", "Visium", "Xenium", "IMMUcan"}),
    ("Metabolomics & Mass-Spec Libraries (GNPS / MassIVE / MetaboLights)", "bio_metabolism_microbiome", {"GNPS", "MassIVE", "MetaboLights"}),
    ("GIAB / NIST HG002 Benchmarks", "bio_genome_variation", {"GIAB", "NIST HG002"}),
    ("Human Cell Atlas & Single-Cell Portals (HCA / CELLxGENE)", "bio_cell_states", {"Human Cell Atlas", "CELLxGENE"}),
    ("Cancer Cell & Drug Sensitivity Atlases (CCLE / GDSC / DepMap)", "ml_clinical_prediction", {"CCLE", "GDSC", "DepMap"}),
    ("MIMIC & PhysioNet Clinical Databases", "ml_clinical_prediction", {"MIMIC-III", "MIMIC-IV", "MIMIC-CXR", "eICU", "PhysioNet"}),
    ("Plasma Proteomics Consortia (Olink / SCALLOP)", "ml_causal_inference", {"Olink", "SCALLOP"}),
    ("ChEMBL & PubChem", "ml_clinical_prediction", {"ChEMBL", "PubChem"}),
    ("Medical QA Benchmarks (MedQA / PubMedQA / MedMCQA)", "ml_reasoning_agents", {"MedQA", "PubMedQA", "MedMCQA", "MultiMedQA"}),
    ("Tumor Single-Cell & Spatial Atlases (HTAN / TISCH / 3CA / HMF)", "bio_cancer_evolution", {"HTAN", "TISCH", "3CA", "Hartwig Medical Foundation"}),
    ("Neuroimaging & Pathology Benchmarks (ADNI / CAMELYON / BraTS / ISIC / PanNuke)", "ml_medical_vision", {"ADNI", "CAMELYON16/17", "BraTS", "ISIC", "PanNuke"}),
    ("Chest X-Ray Benchmarks (CheXpert / NIH / PadChest)", "ml_medical_vision", {"CheXpert", "NIH ChestX-ray14", "PadChest"}),
    ("MaveDB", "ml_sequence_structure_ai", {"MaveDB"}),
    ("GWAS & Polygenic Score Catalogs (GWAS Catalog / PGS Catalog)", "bio_complex_aging", {"GWAS Catalog", "PGS Catalog"}),
]

STOPWORDS = {
    "the", "and", "for", "with", "from", "that", "this", "into", "using", "based",
    "via", "across", "study", "analysis", "data", "model", "models", "method", "methods",
    "human", "large", "new", "approach", "system", "framework", "tool", "tools", "paper",
    "research", "science", "github", "http", "https", "www", "html", "com", "org", "biorxiv",
    "nature", "medrxiv", "arxiv", "pdf", "files", "local", "file", "overview", "high", "low",
    "can", "are", "was", "were", "have", "has", "been", "not", "all", "one", "two", "more",
}


def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", (s or "").lower()).strip("_")[:64]


def item_file_type(item_type: str) -> str:
    if item_type in ("journal_article", "preprint", "pdf_paper"):
        return "paper"
    if item_type in ("code_repository", "model_or_dataset_hub", "notebook"):
        return "code"
    if item_type in ("image_or_misc", "dataset_or_model_file"):
        return "image"
    return "document"


def tokenize(text: str) -> list[str]:
    toks = re.findall(r"[a-z][a-z0-9_-]{2,}", (text or "").lower())
    return [t for t in toks if t not in STOPWORDS]


def compute_tfidf_matrix(docs: list[str]) -> sparse.csr_matrix:
    n_docs = len(docs)
    df = Counter()
    doc_tfs = []
    for d in docs:
        tf = Counter(tokenize(d))
        doc_tfs.append(tf)
        for term in tf:
            df[term] += 1
    max_df = max(5, int(n_docs * 0.35))
    filtered_terms = [t for t, c in df.items() if 2 <= c <= max_df]
    vocab = {t: idx for idx, t in enumerate(filtered_terms)}
    rows, cols, vals = [], [], []
    for r_i, tf in enumerate(doc_tfs):
        for term, cnt in tf.items():
            c_i = vocab.get(term)
            if c_i is not None:
                idf = math.log((n_docs + 1.0) / (df[term] + 1.0)) + 1.0
                rows.append(r_i)
                cols.append(c_i)
                vals.append((1.0 + math.log(cnt)) * idf)
    mat = sparse.csr_matrix((vals, (rows, cols)), shape=(n_docs, len(vocab)), dtype=np.float32)
    norms = sparse.linalg.norm(mat, axis=1)
    norms[norms == 0] = 1.0
    inv = sparse.diags(1.0 / norms)
    return (inv @ mat).tocsr()


def main():
    cat_obj = load_catalog_obj()
    records = cat_obj["records"]
    print(f"Loaded {len(records)} items from catalog")

    axis_meta = {
        a[0]: {
            "idx": i,
            "key": a[0],
            "short": a[1],
            "question": a[2],
            "color": a[3],
            "stage": a[4],
            "desc": a[5],
            "pillar": a[6],
        }
        for i, a in enumerate(AXES)
    }
    idea_by_id = {b["id"]: b for b in BASE_IDEAS}
    compiled_ideas = [(b["id"], re.compile(b["pattern"], re.I)) for b in BASE_IDEAS]

    docs = [
        f"{r.get('title','')} {r.get('oa_topic','')} {' '.join(r.get('key_ideas') or [])} {r.get('full_summary','')[:900]} {r.get('venue_or_source','')}"
        for r in records
    ]
    tfidf = compute_tfidf_matrix(docs)

    regex_hits = []
    idea_seed_indices = defaultdict(list)
    for rec_i, r in enumerate(records):
        blob = " ".join([
            r.get("title", ""),
            r.get("oa_topic", ""),
            " ".join(r.get("oa_concepts") or []),
            " ".join(r.get("key_ideas") or []),
            r.get("full_summary", "")[:1400],
            r.get("readme_snippet", "")[:500],
        ])
        hits = [iid for iid, pat in compiled_ideas if pat.search(blob)]
        regex_hits.append(hits)
        for iid in hits:
            idea_seed_indices[iid].append(rec_i)

    centroids = []
    for b in BASE_IDEAS:
        idxs = idea_seed_indices[b["id"]]
        if idxs:
            cvec = np.asarray(tfidf[idxs].mean(axis=0)).ravel()
        else:
            cvec = np.zeros(tfidf.shape[1], dtype=np.float32)
        nrm = float(np.linalg.norm(cvec))
        if nrm > 0:
            cvec = cvec / nrm
        centroids.append(cvec)
    centroid_mat = np.vstack(centroids)

    idea_members = defaultdict(list)
    direct_regex_count = sum(1 for h in regex_hits if h)
    raw_freq = Counter(iid for hits in regex_hits for iid in hits)
    all_sims = np.asarray(tfidf @ centroid_mat.T, dtype=np.float32)

    for rec_i, r in enumerate(records):
        sf_name = r.get("source_folder", r["corpus"])
        hits = list(regex_hits[rec_i])
        sims = all_sims[rec_i]
        scored_all = []
        for b_idx, b in enumerate(BASE_IDEAS):
            sc = float(sims[b_idx]) + (0.06 if sf_name in b["hints"] else 0.0)
            scored_all.append((sc, b_idx, b["id"]))
        scored_all.sort(reverse=True)

        if not hits:
            hits = [scored_all[0][2]]
            if scored_all[1][0] >= max(0.18, scored_all[0][0] * 0.88):
                hits.append(scored_all[1][2])

        sim_by_id = {b["id"]: float(sims[bi]) for bi, b in enumerate(BASE_IDEAS)}
        primary_id = max(
            hits,
            key=lambda iid: (
                1 if sf_name in idea_by_id[iid]["hints"] else 0,
                round(sim_by_id[iid], 3),
                -raw_freq.get(iid, 9999),
            ),
        )
        r["_ideas"] = hits[:4]
        r["_primary_idea"] = primary_id
        r["_axis"] = idea_by_id[primary_id]["axis"]
        for iid in r["_ideas"]:
            idea_members[iid].append(r)

    print(f"Grounded 100% of {len(records)} items into {len(BASE_IDEAS)} First-Principles Concepts (direct regex={direct_regex_count}, TF-IDF centroid={len(records)-direct_regex_count})")
    for b in BASE_IDEAS:
        p_cnt = sum(1 for r in records if r["_primary_idea"] == b["id"])
        print(f"  [{b['pillar'][:3].upper()} S{b['stage_col']+1}] {b['label']}: total={len(idea_members[b['id']])}, primary={p_cnt}")

    # Backfill exact Biology x ML primary_concept & all_concepts into unified_literature_catalog.json/.csv (only when changed)
    catalog_changed = False
    for r in records:
        new_pc = idea_by_id[r["_primary_idea"]]["label"]
        new_ac = [idea_by_id[iid]["label"] for iid in r["_ideas"] if iid in idea_by_id]
        if r.get("primary_concept") != new_pc or r.get("all_concepts") != new_ac:
            r["primary_concept"] = new_pc
            r["all_concepts"] = new_ac
            catalog_changed = True
    if catalog_changed:
        cat_clean = {k: v for k, v in cat_obj.items() if k != "records"}
        cat_clean["records"] = [{k: v for k, v in r.items() if not k.startswith("_")} for r in records]
        if os.path.exists(CATALOG_JSON):
            Path(CATALOG_JSON).write_text(json.dumps(cat_clean, ensure_ascii=False, indent=2), encoding="utf-8")
        compact_bytes = json.dumps(cat_clean, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        Path(CATALOG_JSON_GZ).write_bytes(gzip.compress(compact_bytes, compresslevel=6))
        if os.path.exists(CATALOG_CSV):
            with open(CATALOG_CSV, "r", encoding="utf-8-sig", newline="") as f:
                cols = csv.DictReader(f).fieldnames
            with open(CATALOG_CSV, "w", encoding="utf-8-sig", newline="") as f:
                w = csv.DictWriter(f, fieldnames=cols)
                w.writeheader()
                for r in records:
                    w.writerow({c: ("; ".join(r.get("all_concepts") or []) if c == "all_concepts" else ("; ".join(r.get("code_links") or []) if c == "all_code_links" else ("; ".join(r.get("dataset_links") or []) if c == "all_dataset_links" else ("; ".join(r.get("named_datasets") or []) if c == "named_benchmarks" else (" | ".join(r.get("key_ideas") or []) if c == "key_ideas" else (r.get("article_url", "") if c == "original_source_url" else r.get(c, ""))))))) for c in cols})
    else:
        print("Catalog concept labels unchanged; skipping catalog rewrite.")

    nodes = []
    edges = []
    seen_node_ids = set()
    seen_edges = set()

    def add_node(nid: str, label: str, file_type: str, source_file: str, **extra):
        if nid in seen_node_ids:
            return
        seen_node_ids.add(nid)
        obj = {"id": nid, "label": label[:120], "file_type": file_type, "source_file": source_file.replace("\\", "/")}
        obj.update(extra)
        nodes.append(obj)

    def add_edge(src: str, tgt: str, relation: str, confidence: str, source_file: str):
        if src == tgt or src not in seen_node_ids or tgt not in seen_node_ids:
            return
        key = (src, tgt, relation)
        if key in seen_edges:
            return
        seen_edges.add(key)
        edges.append({
            "source": src,
            "target": tgt,
            "relation": relation,
            "confidence": confidence,
            "source_file": source_file.replace("\\", "/"),
        })

    # 1. 21 First-Principles Concepts (Level 1)
    for bi_idx, b in enumerate(BASE_IDEAS):
        iid = b["id"]
        ax_k = b["axis"]
        mems = idea_members[iid]
        add_node(
            iid,
            b["label"],
            "concept",
            f"anchors/topic_{bi_idx:02d}",
            kind="idea",
            domain=ax_k,
            axis=ax_k,
            pillar=b["pillar"],
            stage_col=b["stage_col"],
            row=b["row"],
            short_label=b["short"],
            problem=b["problem"],
            mechanism=b["mechanism"],
            idea_level=1,
            parent_idea="",
            summary=f"Problem: {b['problem']} Core principle: {b['mechanism']} ({len(mems)} grounded works).",
        )

    # 2. Item Nodes + Grounding Edges
    oa_to_items = defaultdict(list)
    doi_to_items = defaultdict(list)
    url_to_items = defaultdict(list)
    repo_url_to_item = {}
    id_to_item = {}

    for r in records:
        nid = r["id"].lower().replace("-", "_")
        r["_gnid"] = nid
        id_to_item[r["id"]] = r
        ft = item_file_type(r["item_type"])
        sf = r["local_relative_path"].replace("\\", "/")
        r["_sf"] = sf
        p_idea = r["_primary_idea"]
        ax_k = r["_axis"]
        add_node(
            nid,
            r["title"] or r["filename"],
            ft,
            sf,
            kind="item",
            corpus=r["corpus"],
            item_type=r["item_type"],
            domain=ax_k,
            axis=ax_k,
            primary_idea=p_idea,
            parent_idea=p_idea,
            idea_level=2,
            topic=r["topic_folder"],
            year=r.get("year", ""),
            doi=r.get("doi_or_id", ""),
            citations=r.get("cited_by_count", 0),
        )
        for iid in r["_ideas"]:
            add_edge(nid, iid, "addresses_idea", "EXTRACTED" if r.get("oa_id") else "INFERRED", sf)

        if r.get("oa_id"):
            oa_to_items[r["oa_id"]].append(r)
        if r.get("doi_or_id") and (r["doi_or_id"].startswith("10.") or r["doi_or_id"].startswith("arXiv:")):
            doi_to_items[r["doi_or_id"].lower()].append(r)
        if r.get("article_url"):
            url_to_items[r["article_url"].rstrip("/").lower()].append(r)
        if r["item_type"] in ("code_repository", "model_or_dataset_hub") and r.get("code_links"):
            repo_url_to_item[r["code_links"][0].rstrip("/").lower()] = r

    # 3. Canonical Datasets
    ds_lookup = {rn.lower(): (canon_name, p_idea) for canon_name, p_idea, raw_names in CANONICAL_DATASETS for rn in raw_names}
    ds_hits = defaultdict(list)
    ds_primary_idea = {}
    for r in records:
        seen_ds = set()
        for ds in (r.get("named_datasets") or []):
            hit = ds_lookup.get(ds.split(" (")[0].strip().lower())
            if hit and hit[0] not in seen_ds:
                canon_name, p_idea = hit
                seen_ds.add(canon_name)
                ds_hits[canon_name].append(r)
                ds_primary_idea[canon_name] = p_idea

    for ds_idx, (canon_name, lst) in enumerate(ds_hits.items()):
        if len(lst) >= 2:
            did = f"dataset_{slug(canon_name)}"
            p_idea = ds_primary_idea[canon_name]
            ax_k = idea_by_id[p_idea]["axis"]
            add_node(
                did,
                canon_name,
                "concept",
                f"anchors/bench_{ds_idx:02d}",
                kind="dataset",
                domain=ax_k,
                axis=ax_k,
                primary_idea=p_idea,
                parent_idea=p_idea,
                idea_level=2,
                summary=f"Canonical benchmark/atlas referenced by {len(lst)} works, anchored to '{idea_by_id[p_idea]['label']}'.",
            )
            add_edge(did, p_idea, "resource_for", "INFERRED", f"anchors/bench_{ds_idx:02d}")
            for r in lst:
                add_edge(r["_gnid"], did, "uses_dataset", "EXTRACTED", r["_sf"])

    # 4. Prolific Shared Authors (>= 3 papers)
    author_items = defaultdict(list)
    for r in records:
        if r["item_type"] not in ("journal_article", "preprint", "pdf_paper"):
            continue
        for a in (r.get("authors") or "").split(";"):
            a = a.strip()
            if len(a) >= 5 and " " in a:
                author_items[f"author_{slug(a)}"].append((a, r))
    for aid, lst in author_items.items():
        if len(lst) >= 3:
            p_mode = Counter(x[1]["_primary_idea"] for x in lst).most_common(1)[0][0]
            ax_k = idea_by_id[p_mode]["axis"]
            add_node(
                aid, f"Author: {lst[0][0]}", "concept", lst[0][1]["_sf"],
                kind="author", domain=ax_k, axis=ax_k, primary_idea=p_mode, parent_idea=p_mode, idea_level=3,
                summary=f"Author appearing on {len(lst)} papers across {len({x[1]['corpus'] for x in lst})} corpus groups.",
            )
            for _, r in lst:
                add_edge(r["_gnid"], aid, "authored_by", "EXTRACTED", r["_sf"])

    # 5. Saved & Shared External Code Repositories
    ext_repo_items = defaultdict(list)
    for r in records:
        if r["item_type"] in ("journal_article", "preprint", "pdf_paper"):
            for cl in (r.get("code_links") or [])[:2]:
                cl_norm = cl.rstrip("/").lower()
                if cl_norm in repo_url_to_item:
                    add_edge(r["_gnid"], repo_url_to_item[cl_norm]["_gnid"], "has_code", "EXTRACTED", r["_sf"])
                elif r.get("code_verification_status") == "verified_live":
                    ext_repo_items[cl_norm].append((cl, r))
    for cl_norm, lst in ext_repo_items.items():
        if len(lst) >= 2:
            repo_label = lst[0][0].replace("https://", "").replace("http://", "")
            rid = f"extcode_{slug(repo_label)}"
            p_mode = Counter(x[1]["_primary_idea"] for x in lst).most_common(1)[0][0]
            ax_k = idea_by_id[p_mode]["axis"]
            add_node(
                rid, repo_label, "code", lst[0][1]["_sf"],
                kind="shared_code", domain=ax_k, axis=ax_k, primary_idea=p_mode, parent_idea=p_mode, idea_level=3,
                summary=f"Verified external code repository ({lst[0][0]}) linked by {len(lst)} papers.",
            )
            for _, r in lst:
                add_edge(r["_gnid"], rid, "has_code", "EXTRACTED", r["_sf"])

    # 6. Citations, Same-Work, and Bibliographic Coupling
    total_cites = 0
    cross_cites = 0
    cross_idea_cites = Counter()
    cross_idea_cite_bridges = defaultdict(list)
    ref_to_papers = defaultdict(list)
    for r in records:
        refs = r.get("referenced_works") or []
        for ref in refs:
            ref_to_papers[ref].append(r)
            if ref in oa_to_items:
                for tgt in oa_to_items[ref]:
                    if tgt["_gnid"] != r["_gnid"]:
                        add_edge(r["_gnid"], tgt["_gnid"], "cites", "EXTRACTED", r["_sf"])
                        total_cites += 1
                        if tgt["corpus"] != r["corpus"]:
                            cross_cites += 1
                        ia, ib = r["_primary_idea"], tgt["_primary_idea"]
                        if ia != ib:
                            cross_idea_cites[(ia, ib)] += 1
                            cross_idea_cite_bridges[(ia, ib)].append((int(r.get("cited_by_count") or 0) + int(tgt.get("cited_by_count") or 0), r["_gnid"]))
        if r.get("duplicate_or_version_of"):
            canon_id = r["duplicate_or_version_of"].split(" ")[0]
            if canon_id in id_to_item:
                add_edge(r["_gnid"], id_to_item[canon_id]["_gnid"], "same_work_version", "EXTRACTED", r["_sf"])

    rec_idx_by_gnid = {r["_gnid"]: idx for idx, r in enumerate(records)}
    rc_rows, rc_cols = [], []
    ref_col_idx = 0
    for ref, plist in ref_to_papers.items():
        if 2 <= len(plist) <= 45:
            uniq_idxs = {rec_idx_by_gnid[p["_gnid"]] for p in plist}
            if len(uniq_idxs) >= 2:
                for ri in uniq_idxs:
                    rc_rows.append(ri)
                    rc_cols.append(ref_col_idx)
                ref_col_idx += 1
    bib_peers = defaultdict(list)
    if ref_col_idx > 0:
        R_bib = sparse.csr_matrix(
            (np.ones(len(rc_rows), dtype=np.int32), (rc_rows, rc_cols)),
            shape=(len(records), ref_col_idx),
        )
        C_bib = sparse.triu(R_bib @ R_bib.T, k=1).tocoo()
        mask_ge3 = C_bib.data >= 3
        for ui, vi, cnt in zip(C_bib.row[mask_ge3].tolist(), C_bib.col[mask_ge3].tolist(), C_bib.data[mask_ge3].tolist()):
            a, b = records[ui]["_gnid"], records[vi]["_gnid"]
            bib_peers[a].append((cnt, b))
            bib_peers[b].append((cnt, a))
    bib_edges = 0
    for a, lst in bib_peers.items():
        lst.sort(reverse=True)
        for _, b in lst[:4]:
            u, v = (a, b) if a < b else (b, a)
            before = len(edges)
            add_edge(u, v, "shared_references", "EXTRACTED", id_to_item[u.upper().replace("_", "-")]["_sf"] if u.upper().replace("_", "-") in id_to_item else nodes[0]["source_file"])
            if len(edges) > before:
                bib_edges += 1

    cross_same_work = 0
    intra_same_work = 0
    for group_map in (oa_to_items, doi_to_items, url_to_items):
        for _, grp in group_map.items():
            if len(grp) < 2:
                continue
            for i in range(len(grp)):
                for j in range(i + 1, len(grp)):
                    u, v = grp[i], grp[j]
                    if u["_gnid"] == v["_gnid"]:
                        continue
                    if u["corpus"] != v["corpus"]:
                        before = len(edges)
                        add_edge(u["_gnid"], v["_gnid"], "same_work_across_folders", "EXTRACTED", u["_sf"])
                        if len(edges) > before:
                            cross_same_work += 1
                    elif group_map is not url_to_items:
                        before = len(edges)
                        add_edge(u["_gnid"], v["_gnid"], "same_work_version", "EXTRACTED", u["_sf"])
                        if len(edges) > before:
                            intra_same_work += 1

    # 7. Semantic TF-IDF Peer Connections
    item_deg = Counter()
    for e in edges:
        if e["relation"] not in ("addresses_idea",):
            item_deg[e["source"]] += 1
            item_deg[e["target"]] += 1
    low_deg_indices = [i for i, r in enumerate(records) if item_deg[r["_gnid"]] < 2]
    related_edges = 0
    if low_deg_indices:
        tfidf_T = tfidf.T
        for start in range(0, len(low_deg_indices), 400):
            chunk_idx = low_deg_indices[start:start + 400]
            sims = (tfidf[chunk_idx] @ tfidf_T).toarray()
            for row_i, rec_i in enumerate(chunk_idx):
                r = records[rec_i]
                row_sims = sims[row_i]
                row_sims[rec_i] = -1.0
                top_cands = np.argpartition(row_sims, -20)[-20:]
                scored = []
                for j in top_cands:
                    sc = float(row_sims[j])
                    if sc < 0.12:
                        continue
                    boost = 0.05 if records[j]["_primary_idea"] == r["_primary_idea"] else 0.0
                    scored.append((sc + boost, sc, j))
                scored.sort(reverse=True)
                need = max(1, 2 - item_deg[r["_gnid"]])
                added = 0
                for _, _, j in scored:
                    tgt = records[j]
                    before = len(edges)
                    add_edge(r["_gnid"], tgt["_gnid"], "related_work", "INFERRED", r["_sf"])
                    if len(edges) > before:
                        related_edges += 1
                        added += 1
                    if added >= need:
                        break

    # 8. Inter-Concept Connectivity Web (Curated Backbone + Rich Secondary + Strong Empirical Bridges)
    shared_idea_papers = Counter()
    shared_idea_bridges = defaultdict(list)
    for r in records:
        ids = sorted(set(r["_ideas"]))
        for i in range(len(ids)):
            for j in range(i + 1, len(ids)):
                shared_idea_papers[(ids[i], ids[j])] += 1
                shared_idea_bridges[(ids[i], ids[j])].append((int(r.get("cited_by_count") or 0), r["_gnid"]))

    idea_links = []
    connected_pairs = set()

    def build_bridge_ids(a, b):
        pair = (a, b) if a < b else (b, a)
        pool = []
        seen_b = set()
        for _, nid in sorted(shared_idea_bridges[pair], reverse=True):
            if nid not in seen_b:
                seen_b.add(nid)
                pool.append(nid)
            if len(pool) >= 4:
                break
        for dir_p in ((a, b), (b, a)):
            for _, nid in sorted(cross_idea_cite_bridges[dir_p], reverse=True):
                if nid not in seen_b:
                    seen_b.add(nid)
                    pool.append(nid)
                if len(pool) >= 6:
                    break
        return pool

    for src_id, tgt_id, verb, rationale, is_bb in IDEA_RELATIONS:
        pair = (src_id, tgt_id) if src_id < tgt_id else (tgt_id, src_id)
        connected_pairs.add(pair)
        sp_cnt = shared_idea_papers[pair]
        cc_cnt = cross_idea_cites[(src_id, tgt_id)] + cross_idea_cites[(tgt_id, src_id)]
        cross_p = 1 if idea_by_id[src_id]["pillar"] != idea_by_id[tgt_id]["pillar"] else 0
        add_edge(src_id, tgt_id, "idea_connects", "INFERRED", "anchors/topic_web")
        idea_links.append({
            "source": src_id,
            "target": tgt_id,
            "verb": verb,
            "rationale": rationale,
            "shared_papers": int(sp_cnt),
            "cross_cites": int(cc_cnt),
            "bridge_ids": build_bridge_ids(src_id, tgt_id),
            "kind": "mechanistic",
            "backbone": 1 if is_bb else 0,
            "cross_pillar": cross_p,
        })

    empirical_added = 0
    for i in range(len(BASE_IDEAS)):
        for j in range(i + 1, len(BASE_IDEAS)):
            a, b = BASE_IDEAS[i]["id"], BASE_IDEAS[j]["id"]
            pair = (a, b) if a < b else (b, a)
            if pair in connected_pairs:
                continue
            sp_cnt = shared_idea_papers[pair]
            cc_cnt = cross_idea_cites[(a, b)] + cross_idea_cites[(b, a)]
            if sp_cnt >= 55 or cc_cnt >= 45:
                connected_pairs.add(pair)
                if (idea_by_id[a]["stage_col"], -len(idea_members[a])) <= (idea_by_id[b]["stage_col"], -len(idea_members[b])):
                    s_id, t_id = a, b
                else:
                    s_id, t_id = b, a
                cross_p = 1 if idea_by_id[s_id]["pillar"] != idea_by_id[t_id]["pillar"] else 0
                add_edge(s_id, t_id, "idea_connects", "EXTRACTED", "anchors/topic_web")
                idea_links.append({
                    "source": s_id,
                    "target": t_id,
                    "verb": "co-addressed with",
                    "rationale": f"Empirically coupled across {sp_cnt} co-addressed papers and {cc_cnt} cross-concept citations.",
                    "shared_papers": int(sp_cnt),
                    "cross_cites": int(cc_cnt),
                    "bridge_ids": build_bridge_ids(s_id, t_id),
                    "kind": "empirical",
                    "backbone": 0,
                    "cross_pillar": cross_p,
                })
                empirical_added += 1

    # Verify BOTH full 21-concept graph and backbone subset are single connected components
    G_ideas = nx.Graph()
    G_backbone = nx.Graph()
    for b in BASE_IDEAS:
        G_ideas.add_node(b["id"])
        G_backbone.add_node(b["id"])
    for il in idea_links:
        G_ideas.add_edge(il["source"], il["target"])
        if il["backbone"] == 1:
            G_backbone.add_edge(il["source"], il["target"])
    idea_components = nx.number_connected_components(G_ideas)
    bb_components = nx.number_connected_components(G_backbone)
    min_idea_deg = min(dict(G_ideas.degree()).values())
    avg_idea_deg = sum(dict(G_ideas.degree()).values()) / G_ideas.number_of_nodes()
    print(f"21-Concept Web: {len(idea_links)} links ({len(IDEA_RELATIONS)} mechanistic + {empirical_added} empirical), backbone={G_backbone.number_of_edges()}, components={idea_components}, backbone_components={bb_components}, avg_deg={avg_idea_deg:.2f}, min_deg={min_idea_deg}")
    assert idea_components == 1, f"Expected 1 connected component for G_ideas, got {idea_components}"
    assert bb_components == 1, f"Expected 1 connected component for G_backbone, got {bb_components}"

    # 9. Scientific Ecosystem Hyperedges
    hyperedges = []
    hyperedge_specs = [
        ("hyp_seq_constraint", "Genome Sequence AI & Evolutionary Constraint", "ml_s3_repr",
         r"\b(alphagenome|alphamissense|enformer|evo2|gnomad|mutational constraint)\b"),
        ("hyp_pangenome_calling", "Pangenomes, Long Reads & GIAB Variant Benchmarking", "bio_s1_dna",
         r"\b(pangenome|hprc|t2t-chm13|deepvariant|deepsomatic|giab|hg002)\b"),
        ("hyp_proteogenomics_ms", "DIA Mass Spectrometry, Proteogenomics & Plasma Proteomes", "bio_s3_protein",
         r"\b(dia-nn|maxlfq|diapasef|proteogenom|phosphoproteom|plasma proteome|olink)\b"),
        ("hyp_structure_design", "AlphaFold 3D Structure & Generative Protein Design", "ml_s3_repr",
         r"\b(alphafold|openfold|foldseek|progen|esm|protein design)\b"),
        ("hyp_singlecell_spatial", "Single-Cell Plasticity & Spatial Tissue Microenvironments", "bio_s4_cell",
         r"\b(single-cell|cell2location|visium|xenium|cellsam|seurat|scanpy)\b"),
        ("hyp_cancer_resistance", "Clonal Evolution, Tumor Plasticity & Therapy Resistance", "bio_s5_disease",
         r"\b(resistance continuum|ferroptosis|clonal evolution|pcawg|tcga|tumor microenvironment)\b"),
        ("hyp_biobank_mr_causal", "Biobank GWAS, Polygenic Risk & Mendelian Randomization", "ml_s4_causal",
         r"\b(uk biobank|finngen|mendelian randomization|mendelian randomisation|polygenic|pqtl|scallop)\b"),
        ("hyp_omics_rigor", "Batch Correction, Missingness & Statistical Calibration", "ml_s2_stats",
         r"\b(batch effect|sva|combat|false discovery rate|fdr|missing value|compositional)\b"),
        ("hyp_clinical_ai", "Clinical Reasoning LLMs, Robust Pathology & AI Co-Scientists", "ml_s5_clinical",
         r"\b(med-?palm|amie|medqa|whole[- ]slide|pathology foundation|ai scientist|co-?scientist)\b"),
        ("hyp_target_repurposing", "Interactome Drug Repurposing & Target Validation Atlases", "ml_s5_clinical",
         r"\b(drug repurpos|open targets|chemprop|depmap|gdsc|disease module)\b"),
    ]
    node_by_id = {n["id"]: n for n in nodes}
    sem_nodes = [n for n in nodes if n.get("kind") in ("idea", "dataset", "shared_code")]
    for hid, hlabel, h_ax, pat_str in hyperedge_specs:
        pat = re.compile(pat_str, re.I)
        matched_items = []
        for r in records:
            txt = f"{r.get('title','')} {' '.join(r.get('named_datasets') or [])} {r.get('full_summary','')[:500]}"
            if pat.search(txt):
                matched_items.append((r.get("cited_by_count", 0), r["_gnid"]))
        matched_items.sort(reverse=True)
        member_ids = [nid for _, nid in matched_items[:12]]
        for n in sem_nodes:
            if pat.search(n.get("label", "")):
                if n["id"] not in member_ids:
                    member_ids.append(n["id"])
        if len(member_ids) >= 4:
            hyperedges.append({
                "id": hid,
                "label": hlabel,
                "nodes": member_ids,
                "relation": "ecosystem_cluster",
                "confidence": "INFERRED",
                "domain": h_ax,
                "summary": f"Cross-concept ecosystem connecting {len(member_ids)} papers, concepts, and benchmarks around {hlabel}.",
                "source_file": node_by_id[member_ids[0]]["source_file"],
            })

    extraction = {"nodes": nodes, "edges": edges, "hyperedges": hyperedges, "input_tokens": 0, "output_tokens": 0}
    assert_valid(extraction)
    diag = diagnose_extraction(extraction)
    assert diag["unverified_node_count"] == 0 and diag["missing_endpoint_edges"] == 0 and diag["dangling_endpoint_edges"] == 0, diag
    assert diag["self_loop_edges"] == 0 and diag["exact_duplicate_edges"] == 0, diag

    G = build_from_json(extraction)
    attach_hyperedges(G, hyperedges)
    item_nids = [r["_gnid"] for r in records]
    deg1_count = sum(1 for nid in item_nids if G.degree(nid) <= 1)
    n_comp = nx.number_connected_components(G)
    avg_deg = sum(G.degree(nid) for nid in item_nids) / len(item_nids)
    print(f"Schema + diagnostics valid! Nodes: {G.number_of_nodes()}, Edges: {G.number_of_edges()}, Hyperedges: {len(hyperedges)}")
    print(f"Connectivity: components={n_comp}, item avg degree={avg_deg:.2f}, degree==1 leaves={deg1_count}/{len(item_nids)} ({deg1_count/len(item_nids)*100:.2f}%)")
    print(f"Edge breakdown: cites={total_cites} (cross-folder={cross_cites}), shared_refs={bib_edges}, cross_same_work={cross_same_work}, intra_dup={intra_same_work}, related_work={related_edges}")

    ax_idx_map = {a[0]: i for i, a in enumerate(AXES)}
    communities = defaultdict(list)
    for n in nodes:
        communities[ax_idx_map[n.get("axis", "ml_s5_clinical")]].append(n["id"])
    communities = dict(communities)
    labels = {i: f"{'Bio' if a[6]=='biology' else 'ML'} {a[1]}" for i, a in enumerate(AXES)}

    # Leiden clustering (igraph + leidenalg) across all nodes
    all_node_ids = [n["id"] for n in nodes]
    ig_idx = {nid: i for i, nid in enumerate(all_node_ids)}
    igG = ig.Graph(len(all_node_ids), [(ig_idx[u], ig_idx[v]) for u, v in G.edges()])
    leiden_part = leidenalg.find_partition(igG, leidenalg.ModularityVertexPartition, seed=42)
    leiden_raw = defaultdict(list)
    for v_i, c_i in enumerate(leiden_part.membership):
        leiden_raw[c_i].append(all_node_ids[v_i])

    large_cids = {cid for cid, mems in leiden_raw.items() if len(mems) >= 5}
    node_to_lcid = {}
    for cid, mems in leiden_raw.items():
        if cid in large_cids:
            for nid in mems:
                node_to_lcid[nid] = cid
    for cid, mems in leiden_raw.items():
        if cid not in large_cids:
            votes = Counter()
            for nid in mems:
                for nb in G.neighbors(nid):
                    if nb in node_to_lcid:
                        votes[node_to_lcid[nb]] += 1
            tgt_cid = votes.most_common(1)[0][0] if votes else max(large_cids, key=lambda c: len(leiden_raw[c]))
            for nid in mems:
                node_to_lcid[nid] = tgt_cid

    leiden_groups = defaultdict(list)
    for nid, cid in node_to_lcid.items():
        leiden_groups[cid].append(nid)
    sorted_leiden = sorted(leiden_groups.values(), key=len, reverse=True)
    leiden_comms = {i: mems for i, mems in enumerate(sorted_leiden)}
    leiden_map = {nid: i for i, mems in leiden_comms.items() for nid in mems}
    leiden_palette = ["#38BDF8", "#A78BFA", "#10B981", "#F59E0B", "#EC4899", "#F97316", "#06B6D4", "#EAB308", "#14B8A6", "#E15759", "#3B82F6", "#8B5CF6", "#76B7B2", "#94A3B8"]
    leiden_meta = []
    for li, mems in leiden_comms.items():
        ax_cnt = Counter(node_by_id[nid].get("axis", "ml_s5_clinical") for nid in mems)
        top_ax = ax_cnt.most_common(1)[0][0]
        idea_cnt = Counter(node_by_id[nid].get("short_label", node_by_id[nid]["label"]) for nid in mems if node_by_id[nid].get("kind") == "idea")
        top_is = [lbl for lbl, _ in idea_cnt.most_common(2)]
        l_label = f"Cluster {li+1}: {', '.join(top_is)}" if top_is else f"Cluster {li+1}: {axis_meta[top_ax]['short']}"
        leiden_meta.append({
            "idx": li,
            "label": l_label[:72],
            "top_domain": top_ax,
            "color": leiden_palette[li % len(leiden_palette)],
            "count": sum(1 for nid in mems if node_by_id[nid].get("kind") == "item"),
            "total_nodes": len(mems),
            "top_concepts": top_is,
        })

    q_axes = round(nx.community.modularity(G, [set(v) for v in communities.values() if v]), 4)
    q_leiden = round(nx.community.modularity(G, [set(v) for v in leiden_comms.values() if v]), 4)
    g_native = graphify_cluster(G)
    q_graphify = round(nx.community.modularity(G, [set(v) for v in g_native.values() if v]), 4)
    print(f"Modularity comparison: Leiden={q_leiden} ({len(leiden_comms)} clusters) vs Stages-10={q_axes} vs Graphify-default={q_graphify} ({len(g_native)} clusters)")

    pr_vals = igG.pagerank()
    pr = {nid: float(pr_vals[i]) for i, nid in enumerate(all_node_ids)}
    kc_vals = igG.coreness()
    kcore = {nid: int(kc_vals[i]) for i, nid in enumerate(all_node_ids)}
    rng_btw = random.Random(42)
    n_v = len(all_node_ids)
    k_src = min(180, n_v)
    src_sample = rng_btw.sample(range(n_v), k_src)
    btw_raw = igG.betweenness(directed=False, sources=src_sample)
    btw_scale = max(1.0, (n_v - 1) * (n_v - 2) * 0.5 * (k_src / max(n_v, 1)))
    btw = {nid: float(btw_raw[i]) / btw_scale for i, nid in enumerate(all_node_ids)}
    node_metrics = {
        nid: {
            "pr": round(pr.get(nid, 0.0), 6),
            "btw": round(btw.get(nid, 0.0), 6),
            "kcore": int(kcore.get(nid, 0)),
            "leiden": int(leiden_map.get(nid, 0)),
        }
        for nid in all_node_ids
    }
    top_pillars = [
        {"id": nid, "label": node_by_id[nid]["label"], "corpus": node_by_id[nid].get("corpus", ""), "pr": round(pr[nid], 5), "cites": node_by_id[nid].get("citations", 0)}
        for nid in sorted(item_nids, key=lambda x: pr.get(x, 0.0), reverse=True)[:10]
    ]
    top_bridges = [
        {"id": nid, "label": node_by_id[nid]["label"], "corpus": node_by_id[nid].get("corpus", ""), "btw": round(btw[nid], 5), "domain": node_by_id[nid].get("axis", "")}
        for nid in sorted(item_nids, key=lambda x: btw.get(x, 0.0), reverse=True)[:10]
    ]

    cohesion = score_all(G, communities)
    gods = god_nodes(G)
    surprises = surprising_connections(G, communities)
    questions = suggest_questions(G, communities, labels)

    detect_summary = {
        "total_files": len(records),
        "total_words": 0,
        "files": {
            "paper": [r["_sf"] for r in records if item_file_type(r["item_type"]) == "paper"],
            "code": [r["_sf"] for r in records if item_file_type(r["item_type"]) == "code"],
            "document": [r["_sf"] for r in records if item_file_type(r["item_type"]) == "document"],
            "image": [r["_sf"] for r in records if item_file_type(r["item_type"]) == "image"],
        },
    }

    report = generate(G, communities, cohesion, labels, gods, surprises, detect_summary, {"input": 0, "output": 0}, ".")
    Path(os.path.join(OUT_ROOT, "GRAPH_REPORT.md")).write_text(report, encoding="utf-8")
    to_json(G, communities, os.path.join(OUT_ROOT, "graph.json"), force=True, community_labels=labels, original_links=edges)
    to_graphml(G, communities, os.path.join(OUT_ROOT, "graph.graphml"))
    to_wiki(G, communities, os.path.join(OUT_ROOT, "wiki"), community_labels=labels, cohesion=cohesion, god_nodes_data=gods)

    # Remove all stale dossiers in wiki/ before writing fresh First-Principles Concept + Dataset dossiers
    wiki_dir = Path(OUT_ROOT) / "wiki"
    wiki_dir.mkdir(parents=True, exist_ok=True)
    for pat_glob in ("concept_*.md", "idea_*.md", "bio_*.md", "ml_*.md", "dataset_*.md"):
        for stale in wiki_dir.glob(pat_glob):
            stale.unlink()

    rec_by_nid = {r["_gnid"]: r for r in records}
    links_out_of = defaultdict(list)
    links_in_to = defaultdict(list)
    for il in idea_links:
        links_out_of[il["source"]].append({
            "id": il["target"],
            "label": idea_by_id[il["target"]]["label"],
            "verb": il["verb"],
            "rationale": il["rationale"],
            "shared_papers": il["shared_papers"],
            "cross_cites": il["cross_cites"],
            "cross_pillar": il["cross_pillar"],
        })
        links_in_to[il["target"]].append({
            "id": il["source"],
            "label": idea_by_id[il["source"]]["label"],
            "verb": il["verb"],
            "rationale": il["rationale"],
            "shared_papers": il["shared_papers"],
            "cross_cites": il["cross_cites"],
            "cross_pillar": il["cross_pillar"],
        })

    ds_nodes_all = [n for n in nodes if n.get("kind") == "dataset"]
    concepts_index = []

    def make_entry(cid, label, short_lbl, kind, pillar, ax_k, problem, mechanism, item_recs):
        item_recs.sort(
            key=lambda r: (
                1 if (r.get("best_url") or r.get("article_url") or r.get("doi_url")) else 0,
                1 if (r.get("relevant_quote") and r.get("quote_source") != "Document Title") else 0,
                int(r.get("cited_by_count") or 0),
                pr.get(r["_gnid"], 0.0),
            ),
            reverse=True,
        )
        c_break = dict(Counter(r["corpus"] for r in item_recs).most_common())
        f_break = dict(Counter(r.get("source_folder", r["corpus"]) for r in item_recs).most_common(8))
        idea_pool = []
        seen_id_s = set()
        for r in item_recs[:25]:
            for id_s in (r.get("key_ideas") or []):
                k_l = id_s.lower()
                if k_l not in seen_id_s and len(id_s) > 10:
                    seen_id_s.add(k_l)
                    idea_pool.append(id_s)
                if len(idea_pool) >= 6:
                    break
            if len(idea_pool) >= 6:
                break
        top_items = [{
            "id": r["id"],
            "title": r["title"],
            "authors": r.get("authors", ""),
            "corpus": r["corpus"],
            "source_folder": r.get("source_folder", r["corpus"]),
            "year": r.get("year", ""),
            "citations": int(r.get("cited_by_count") or 0),
            "doi_url": r.get("doi_url", ""),
            "best_url": r.get("best_url") or r.get("doi_url") or r.get("open_access_url") or r.get("article_url") or "",
            "original_source_url": r.get("article_url", ""),
            "open_access_url": r.get("open_access_url", ""),
            "code_links": (r.get("code_links") or [])[:2],
            "local_relative_path": r.get("local_relative_path", ""),
            "how_to_reproduce": r.get("how_to_reproduce", ""),
            "relevant_quote": r.get("relevant_quote", ""),
            "quote_source": r.get("quote_source", ""),
            "formatted_citation": r.get("formatted_citation", ""),
        } for r in item_recs[:15]]
        wiki_fname = f"{slug(cid)}.md"
        up_list = sorted(links_in_to.get(cid, []), key=lambda x: -(x["shared_papers"] + x["cross_cites"]))
        dn_list = sorted(links_out_of.get(cid, []), key=lambda x: -(x["shared_papers"] + x["cross_cites"]))
        rel_concepts = []
        seen_r = set()
        for x in sorted(up_list + dn_list, key=lambda v: -(v["shared_papers"] + v["cross_cites"])):
            if x["id"] not in seen_r:
                seen_r.add(x["id"])
                rel_concepts.append({"id": x["id"], "label": x["label"], "shared": x["shared_papers"] + x["cross_cites"], "verb": x["verb"]})
        return {
            "id": cid,
            "label": label,
            "short_label": short_lbl,
            "kind": kind,
            "pillar": pillar,
            "domain": ax_k,
            "domain_label": axis_meta[ax_k]["short"],
            "axis": ax_k,
            "axis_label": axis_meta[ax_k]["question"],
            "problem": problem,
            "mechanism": mechanism,
            "item_count": len(item_recs),
            "primary_count": sum(1 for r in item_recs if r.get("_primary_idea") == cid),
            "corpus_breakdown": c_break,
            "top_source_folders": f_break,
            "upstream_ideas": up_list,
            "downstream_ideas": dn_list,
            "related_concepts": rel_concepts[:10],
            "key_ideas": idea_pool,
            "top_items": top_items,
            "wiki_file": f"wiki/{wiki_fname}",
        }

    for b in BASE_IDEAS:
        concepts_index.append(
            make_entry(b["id"], b["label"], b["short"], "idea", b["pillar"], b["axis"], b["problem"], b["mechanism"], list(idea_members[b["id"]]))
        )
    for dn in sorted(ds_nodes_all, key=lambda n: G.degree(n["id"]), reverse=True):
        mems = [rec_by_nid[nb] for nb in G.neighbors(dn["id"]) if nb in rec_by_nid]
        p_id = dn["primary_idea"]
        concepts_index.append(
            make_entry(
                dn["id"], dn["label"], dn["label"][:32], "dataset", idea_by_id[p_id]["pillar"], dn["axis"],
                f"Benchmark & reference resource anchoring '{idea_by_id[p_id]['label']}'.",
                dn["summary"], mems,
            )
        )

    guide_lines = [
        "# First-Principles Biology & Machine Learning Concepts Guide",
        "",
        f"Self-sufficient guide to **2 Pillars (Basics of Biology & Basics of Machine Learning) · {len(AXES)} Aligned Stages · {len(BASE_IDEAS)} First-Principles Concepts** and **{len(ds_nodes_all)} Canonical Benchmarks** across **{len(records):,}** cataloged items.",
        "",
        "| Concept / Benchmark | Pillar & Stage | Works | What Problem It Addresses | Connected To | Dossier |",
        "| :--- | :--- | ---: | :--- | :--- | :--- |",
    ]
    w_idx_lines = [
        "# Biomedical First-Principles Wiki (Biology × Machine Learning)",
        "",
        "| Concept / Benchmark | Kind | Pillar & Stage | Items | Dossier |",
        "| :--- | :--- | :--- | ---: | :--- |",
    ]
    for ce in concepts_index:
        up_lines = [f"- `← {u['verb']}` **[{u['label']}](./{slug(u['id'])}.md)** — {u['rationale']} (*{u['shared_papers']} co-addressed papers · {u['cross_cites']} cross-citations*)" for u in ce["upstream_ideas"]]
        dn_lines = [f"- `→ {d['verb']}` **[{d['label']}](./{slug(d['id'])}.md)** — {d['rationale']} (*{d['shared_papers']} co-addressed papers · {d['cross_cites']} cross-citations*)" for d in ce["downstream_ideas"]]
        p_lbl = "Basics of Biology" if ce["pillar"] == "biology" else "Basics of Machine Learning"
        md = [
            f"# {ce['label']}",
            "",
            f"- **Pillar & Stage:** {p_lbl} · **{ce['domain_label']}** (`{ce['kind']}`) · **Grounded Works:** **{ce['item_count']}**",
            f"- **Core Question:** {ce['axis_label']}",
            f"- **What It Addresses:** {ce['problem']}",
            f"- **First-Principles Mechanism:** {ce['mechanism']}",
            f"- **Top Source Folders:** " + ", ".join(f"`{k}` ({v})" for k, v in ce["top_source_folders"].items()),
            "",
        ]
        if up_lines or dn_lines:
            md.append("## Inter-Concept Scientific Connections")
            md.append("")
            if up_lines:
                md.append("### Upstream Inputs & Calibrations")
                md.extend(up_lines)
                md.append("")
            if dn_lines:
                md.append("### Downstream Applications & Effects")
                md.extend(dn_lines)
                md.append("")
        md.extend(["## Verbatim Evidence & Citations", ""])
        quoted_shown = 0
        for it in ce["top_items"][:10]:
            q = (it.get("relevant_quote") or "").strip()
            if not q:
                continue
            quoted_shown += 1
            burl = it.get("best_url") or it.get("doi_url") or it.get("original_source_url") or ""
            auth_s = it.get("authors") or ""
            if ";" in auth_s:
                auth_s = auth_s.split(";")[0].strip() + " et al."
            meta_s = ", ".join(x for x in [auth_s, str(it.get("year") or "").strip()] if x)
            link_md = f"[{it['title']}]({burl})" if burl else f"**{it['title']}**"
            md.append(f"> \"{q}\"")
            md.append(f"> — {link_md}" + (f" ({meta_s})" if meta_s else "") + f" · `{it.get('quote_source') or 'Summary'}` · local: `{it['local_relative_path']}`")
            md.append("")
        if quoted_shown == 0:
            md.append("*(No excerpt extracted; consult catalog rows below.)*")
            md.append("")

        md.extend(["## Top Grounded Literature & Code", "", "| Year | Title | Citations | Verified Source / OA / Code | Local Path |", "| :--- | :--- | ---: | :--- | :--- |"])
        for it in ce["top_items"]:
            links = []
            if it.get("doi_url"):
                links.append(f"[DOI]({it['doi_url']})")
            elif it.get("best_url"):
                links.append(f"[source]({it['best_url']})")
            if it["open_access_url"] and it["open_access_url"] != it.get("best_url"):
                links.append(f"[OA]({it['open_access_url']})")
            if it["code_links"]:
                links.append(f"[code]({it['code_links'][0]})")
            t_esc = (it["title"] or "").replace("|", "\\|")[:85]
            md.append(f"| {it['year'] or '-'} | {t_esc} | {it['citations']} | {' · '.join(links) or '-'} | `{it['local_relative_path']}` |")
        Path(os.path.join(OUT_ROOT, ce["wiki_file"])).write_text("\n".join(md) + "\n", encoding="utf-8")

        c_esc = ce["label"].replace("|", "\\|")
        rel_plain = ", ".join(rc["label"][:28] for rc in ce["related_concepts"][:3])
        prob_short = ce["problem"].replace("|", "\\|")[:105]
        stage_tag = f"{'Bio' if ce['pillar']=='biology' else 'ML'} {ce['domain_label']}"
        guide_lines.append(f"| **{c_esc}** | {stage_tag} | {ce['item_count']} | {prob_short} | {rel_plain} | [dossier]({ce['wiki_file']}) |")
        w_idx_lines.append(f"| **{c_esc}** | `{ce['kind']}` | {stage_tag} | {ce['item_count']} | [dossier]({slug(ce['id'])}.md) |")

    Path(os.path.join(OUT_ROOT, "concepts_index.json")).write_text(json.dumps({"total": len(concepts_index), "concepts": concepts_index}, ensure_ascii=False, indent=2), encoding="utf-8")
    Path(os.path.join(OUT_ROOT, "CONCEPTS_GUIDE.md")).write_text("\n".join(guide_lines) + "\n", encoding="utf-8")
    Path(os.path.join(wiki_dir, "concepts_index.md")).write_text("\n".join(w_idx_lines) + "\n", encoding="utf-8")

    # Write EVIDENCE_QUOTES_BY_CONCEPT.md and wiki/evidence_quotes.md
    ev_lines = [
        "# Verbatim Evidence & Citations Across the Full GD Archive",
        "",
        f"Curated verbatim excerpts, document titles, and verified DOIs/hyperlinks across all **{len(records):,}** cataloged records, organized by the **2 Pillars × 5 Aligned Stages (21 First-Principles Concepts)**.",
        "",
        f"For the complete table of all **{len(records):,}** records with `relevant_quote`, `quote_source`, `best_url`, `doi_url`, and `formatted_citation`, see [unified_literature_catalog.csv](./unified_literature_catalog.csv).",
        "",
    ]
    ce_by_id = {ce["id"]: ce for ce in concepts_index}
    for pil_key, pil_hdr in [("biology", "Pillar I — Basics of Biology (13 Concepts)"), ("ml", "Pillar II — Basics of Machine Learning (8 Concepts)")]:
        ev_lines.append(f"## {pil_hdr}")
        ev_lines.append("")
        for b in BASE_IDEAS:
            if b["pillar"] != pil_key:
                continue
            ce = ce_by_id[b["id"]]
            ev_lines.append(f"### {ce['label']} ({ce['item_count']:,} grounded works · [dossier](wiki/{slug(ce['id'])}.md))")
            ev_lines.append(f"*{ce['problem']}*")
            ev_lines.append("")
            for it in ce["top_items"][:15]:
                q = (it.get("relevant_quote") or "").strip()
                if not q:
                    continue
                burl = it.get("best_url") or it.get("doi_url") or it.get("original_source_url") or ""
                auth_s = it.get("authors") or ""
                if ";" in auth_s:
                    auth_s = auth_s.split(";")[0].strip() + " et al."
                meta_s = ", ".join(x for x in [auth_s, str(it.get("year") or "").strip()] if x)
                link_md = f"[{it['title']}]({burl})" if burl else f"**{it['title']}**"
                ev_lines.append(f"> \"{q}\"")
                ev_lines.append(f"> — {link_md}" + (f" ({meta_s})" if meta_s else "") + f" · `{it.get('quote_source') or 'Summary'}` · local: `{it['local_relative_path']}`")
                ev_lines.append("")
    Path(os.path.join(OUT_ROOT, "EVIDENCE_QUOTES_BY_CONCEPT.md")).write_text("\n".join(ev_lines) + "\n", encoding="utf-8")
    Path(os.path.join(wiki_dir, "evidence_quotes.md")).write_text("\n".join(ev_lines).replace("(wiki/", "(./").replace("(./unified_literature_catalog.csv)", "(../unified_literature_catalog.csv)") + "\n", encoding="utf-8")

    # Write IDEA_HIERARCHY.md & wiki/idea_hierarchy.md organized by 2 Pillars -> 10 Stages -> 21 Concepts
    hier_md = [
        "# Biomedical Knowledge Blueprint — 2 Pillars (Biology × Machine Learning) · 10 Stages · 21 First-Principles Concepts",
        "",
        f"Reorganized from first principles of **Biology** and **Machine Learning** across **{len(records):,}** papers, tools, and datasets in **{len({r.get('source_folder', r['corpus']) for r in records})}** folders: **100% grounded** into **13 Basics of Biology + 8 Basics of Machine Learning** connected by **{len(idea_links)}** directional links ({G_backbone.number_of_edges()} core backbone + {len(idea_links)-G_backbone.number_of_edges()} secondary/empirical bridges, `1` connected component, avg concept degree `{avg_idea_deg:.2f}`).",
        "",
    ]
    for pil_key, pil_title in [("biology", "Pillar I — Basics of Biology (Information & Living Systems)"), ("ml", "Pillar II — Basics of Machine Learning (Statistical & Computational Inference)")]:
        pil_items = sum(1 for r in records if idea_by_id[r["_primary_idea"]]["pillar"] == pil_key)
        hier_md.append(f"# {pil_title} ({pil_items:,} primary works)")
        hier_md.append("")
        for ax_key, ax_short, ax_q, _, _, ax_desc, p_k in AXES:
            if p_k != pil_key:
                continue
            ax_ideas = [b for b in BASE_IDEAS if b["axis"] == ax_key]
            ax_items = sum(1 for r in records if r["_axis"] == ax_key)
            hier_md.append(f"## {ax_short}: {ax_q} ({ax_items:,} primary works)")
            hier_md.append(f"*{ax_desc}*\n")
            for b in ax_ideas:
                iid = b["id"]
                hier_md.append(f"### {b['label']} ({len(idea_members[iid]):,} works · [dossier](wiki/{slug(iid)}.md))")
                hier_md.append(f"- **Addresses:** {b['problem']}")
                hier_md.append(f"- **Principle:** {b['mechanism']}")
                conns = sorted(links_out_of[iid], key=lambda x: -(x["shared_papers"] + x["cross_cites"]))
                if conns:
                    c_txt = " · ".join(f"`→ {c['verb']}` **{c['label']}** ({c['shared_papers']} shared / {c['cross_cites']} cites)" for c in conns[:4])
                    hier_md.append(f"- **Drives / Connects:** {c_txt}")
                hier_md.append("")
    Path(os.path.join(OUT_ROOT, "IDEA_HIERARCHY.md")).write_text("\n".join(hier_md) + "\n", encoding="utf-8")
    Path(os.path.join(wiki_dir, "idea_hierarchy.md")).write_text("\n".join(hier_md).replace("(wiki/", "(./") + "\n", encoding="utf-8")
    print(f"Generated IDEA_HIERARCHY.md, CONCEPTS_GUIDE.md, concepts_index.json, and {len(concepts_index)} wiki dossiers")

    # 10. Grounded 7-Era Timeline of Discoveries & Inventions + Lineage + Histograms
    def era_for_year(y_int: int) -> int:
        for er in TIMELINE_ERAS:
            if er["min_y"] <= y_int <= er["max_y"]:
                return er["idx"]
        return 6 if y_int > 2026 else 0

    matched_milestones = []
    used_gnids = set()
    milestone_by_mid = {}

    for m_id, era_idx, pillar, kind_tag, short_title, impact, pat_str in TIMELINE_MILESTONE_SPECS:
        rx = re.compile(pat_str, re.I)
        cands = [r for r in records if rx.search((r.get("title") or "").strip())]
        if not cands:
            continue
        cands.sort(
            key=lambda r: (
                1 if r.get("item_type") in ("journal_article", "preprint", "pdf_paper") else 0,
                1 if r.get("doi_url") else 0,
                1 if str(r.get("year") or "").isdigit() else 0,
                int(r.get("cited_by_count") or 0),
                1 if (r.get("relevant_quote") and r.get("quote_source") != "Document Title") else 0,
            ),
            reverse=True,
        )
        pick = next((c for c in cands if c["_gnid"] not in used_gnids), cands[0])
        used_gnids.add(pick["_gnid"])
        y_raw = str(pick.get("year") or "").strip()
        y_int = int(y_raw) if y_raw.isdigit() else TIMELINE_ERAS[era_idx]["max_y"]
        eff_era = era_for_year(y_int)
        entry = {
            "mid": m_id,
            "nid": pick["_gnid"],
            "id": pick["id"],
            "eraIdx": eff_era,
            "pillar": pillar,
            "kindTag": kind_tag,
            "shortTitle": short_title,
            "title": pick["title"],
            "year": y_int,
            "cites": int(pick.get("cited_by_count") or 0),
            "impact": impact,
            "primaryIdea": pick["_primary_idea"],
            "primaryConcept": idea_by_id[pick["_primary_idea"]]["label"],
            "bestUrl": pick.get("best_url") or pick.get("doi_url") or pick.get("article_url") or "",
            "quote": pick.get("relevant_quote") or "",
            "quoteSource": pick.get("quote_source") or "Summary",
            "localPath": pick.get("local_relative_path", ""),
            "authors": pick.get("authors", ""),
        }
        matched_milestones.append(entry)
        milestone_by_mid[m_id] = entry

    # Guarantee every era has at least 2 milestones (fallback top-cited verified paper if sparse)
    for er in TIMELINE_ERAS:
        ei = er["idx"]
        cur_in_era = [m for m in matched_milestones if m["eraIdx"] == ei]
        if len(cur_in_era) < 2:
            pool = [
                r for r in records
                if r["_gnid"] not in used_gnids
                and str(r.get("year") or "").isdigit()
                and er["min_y"] <= int(str(r["year"])) <= er["max_y"]
                and r.get("item_type") in ("journal_article", "preprint", "pdf_paper")
            ]
            pool.sort(key=lambda r: (int(r.get("cited_by_count") or 0), 1 if r.get("doi_url") else 0), reverse=True)
            for pick in pool[: (2 - len(cur_in_era))]:
                used_gnids.add(pick["_gnid"])
                y_int = int(str(pick["year"]))
                pil = idea_by_id[pick["_primary_idea"]]["pillar"]
                m_id = f"m_auto_{ei}_{len(matched_milestones)}"
                entry = {
                    "mid": m_id,
                    "nid": pick["_gnid"],
                    "id": pick["id"],
                    "eraIdx": ei,
                    "pillar": pil,
                    "kindTag": "Discovery" if pil == "biology" else "Method",
                    "shortTitle": pick["title"][:36],
                    "title": pick["title"],
                    "year": y_int,
                    "cites": int(pick.get("cited_by_count") or 0),
                    "impact": (pick.get("relevant_quote") or pick["title"])[:160],
                    "primaryIdea": pick["_primary_idea"],
                    "primaryConcept": idea_by_id[pick["_primary_idea"]]["label"],
                    "bestUrl": pick.get("best_url") or pick.get("doi_url") or pick.get("article_url") or "",
                    "quote": pick.get("relevant_quote") or "",
                    "quoteSource": pick.get("quote_source") or "Summary",
                    "localPath": pick.get("local_relative_path", ""),
                    "authors": pick.get("authors", ""),
                }
                matched_milestones.append(entry)
                milestone_by_mid[m_id] = entry

    matched_milestones.sort(key=lambda m: (m["eraIdx"], 0 if m["pillar"] == "biology" else 1, m["year"], -m["cites"]))

    # Lineage edges linking matched milestones
    timeline_lineage = []
    seen_lin = set()
    for src_m, tgt_m, verb in TIMELINE_LINEAGE_SPECS:
        if src_m in milestone_by_mid and tgt_m in milestone_by_mid and src_m != tgt_m:
            k = (src_m, tgt_m)
            if k not in seen_lin:
                seen_lin.add(k)
                timeline_lineage.append({
                    "srcMid": src_m,
                    "tgtMid": tgt_m,
                    "srcNid": milestone_by_mid[src_m]["nid"],
                    "tgtNid": milestone_by_mid[tgt_m]["nid"],
                    "verb": verb,
                })

    # Per-year histogram & per-concept year distribution
    year_hist = Counter()
    era_counts = Counter()
    concept_years = defaultdict(Counter)
    for r in records:
        y_s = str(r.get("year") or "").strip()
        if y_s.isdigit():
            yi = int(y_s)
            if 1900 <= yi <= 2026:
                year_hist[str(yi)] += 1
                era_counts[era_for_year(yi)] += 1
                for iid in r["_ideas"]:
                    concept_years[iid][str(yi)] += 1

    eras_enriched = []
    for er in TIMELINE_ERAS:
        er_c = dict(er)
        er_c["recordCount"] = int(era_counts[er["idx"]])
        er_c["milestoneCount"] = sum(1 for m in matched_milestones if m["eraIdx"] == er["idx"])
        eras_enriched.append(er_c)

    timeline_obj = {
        "eras": eras_enriched,
        "milestones": matched_milestones,
        "lineage": timeline_lineage,
        "year_histogram": dict(sorted(year_hist.items())),
        "concept_years": {iid: dict(sorted(cnts.items())) for iid, cnts in concept_years.items()},
    }
    print(f"Timeline built: {len(eras_enriched)} eras, {len(matched_milestones)} grounded milestones, {len(timeline_lineage)} evolutionary lineage links")

    # Write TIMELINE_OF_DISCOVERIES.md & wiki/timeline.md
    tl_md = [
        "# Timeline of Discoveries & Inventions (1981 – 2026)",
        "",
        f"Chronological synthesis of **{len(matched_milestones)}** landmark discoveries, tools, atlases & AI inventions across **{len(records):,}** cataloged works, linked by **{len(timeline_lineage)}** evolutionary lineage connections across **7 Scientific & ML Eras**.",
        "",
        "## Era Overview",
        "",
        "| Era | Span | Theme | Grounded Records | Milestones |",
        "| :--- | :--- | :--- | ---: | ---: |",
    ]
    for er in eras_enriched:
        tl_md.append(f"| **{er['label']}** | `{er['span']}` | {er['theme']} | {er['recordCount']:,} | {er['milestoneCount']} |")
    tl_md.append("")
    for er in eras_enriched:
        tl_md.append(f"## {er['label']} ({er['span']}) — {er['theme']}")
        tl_md.append("")
        m_in_er = [m for m in matched_milestones if m["eraIdx"] == er["idx"]]
        for m in m_in_er:
            pil_tag = "Biology" if m["pillar"] == "biology" else "Machine Learning"
            link_s = f"[{m['title']}]({m['bestUrl']})" if m["bestUrl"] else f"**{m['title']}**"
            tl_md.append(f"### [{m['year']}] {m['shortTitle']} (`{pil_tag} · {m['kindTag']}` · {m['cites']:,} cites)")
            tl_md.append(f"- **Source:** {link_s} · Concept: **{m['primaryConcept']}** · local: `{m['localPath']}`")
            tl_md.append(f"- **Significance:** {m['impact']}")
            if m["quote"]:
                tl_md.append(f"> \"{m['quote']}\" (`{m['quoteSource']}`)")
            tl_md.append("")
    tl_md.extend(["## Evolutionary Lineage (How Earlier Inventions Enabled Later Breakthroughs)", ""])
    for ln in timeline_lineage:
        sm = milestone_by_mid[ln["srcMid"]]
        tm = milestone_by_mid[ln["tgtMid"]]
        tl_md.append(f"- **{sm['year']} {sm['shortTitle']}** `→ {ln['verb']}` **{tm['year']} {tm['shortTitle']}**")
    Path(os.path.join(OUT_ROOT, "TIMELINE_OF_DISCOVERIES.md")).write_text("\n".join(tl_md) + "\n", encoding="utf-8")
    Path(os.path.join(wiki_dir, "timeline.md")).write_text("\n".join(tl_md) + "\n", encoding="utf-8")

    # VOSviewer Online JSON export
    M_ax = nx.Graph()
    for i in range(len(AXES)):
        M_ax.add_node(i)
    for u, v in G.edges():
        du = ax_idx_map[node_by_id[u].get("axis", "ml_s5_clinical")]
        dv = ax_idx_map[node_by_id[v].get("axis", "ml_s5_clinical")]
        if du != dv:
            M_ax.add_edge(du, dv)
    ax_pos = nx.spring_layout(M_ax, seed=7, k=2.0, iterations=100, scale=1.0)
    vos_items = []
    vos_id_map = {}
    for idx_i, r in enumerate(records, 1):
        nid = r["_gnid"]
        vos_id_map[nid] = idx_i
        di = ax_idx_map[r["_axis"]]
        cx, cy = ax_pos[di]
        ang = (idx_i * 2.3999632) % (2 * math.pi)
        rad = 0.08 + 0.16 * ((idx_i % 19) / 19.0)
        yr_num = int(r["year"]) if str(r.get("year", "")).isdigit() else 2024
        vos_items.append({
            "id": r["id"],
            "label": r["title"][:90],
            "description": r.get("full_summary", "")[:500],
            "url": r.get("article_url") or r.get("doi_url") or "",
            "x": round(float(cx + rad * math.cos(ang)), 4),
            "y": round(float(cy + rad * math.sin(ang)), 4),
            "cluster": int(leiden_map.get(nid, 0)) + 1,
            "weights": {
                "Citations": max(1, int(r.get("cited_by_count") or 0)),
                "Links": int(G.degree(nid)),
                "PageRank": round(pr.get(nid, 0.0) * 10000, 3),
            },
            "scores": {
                "Year": yr_num,
                "Betweenness": round(btw.get(nid, 0.0) * 1000, 3),
                "k-core": int(kcore.get(nid, 0)),
            },
        })
    vos_links = []
    seen_vos = set()
    for e in edges:
        s, t = e["source"], e["target"]
        if s in vos_id_map and t in vos_id_map and e["relation"] in ("cites", "shared_references", "same_work_across_folders", "same_work_version", "related_work"):
            a, b = min(vos_id_map[s], vos_id_map[t]), max(vos_id_map[s], vos_id_map[t])
            if (a, b) not in seen_vos:
                seen_vos.add((a, b))
                w = 3.0 if e["relation"] in ("cites", "same_work_across_folders") else (2.0 if e["relation"] == "shared_references" else 1.0)
                vos_links.append({"source_id": records[a - 1]["id"], "target_id": records[b - 1]["id"], "strength": w})
    Path(os.path.join(OUT_ROOT, "vosviewer_network.json")).write_text(
        json.dumps({"network": {"items": vos_items, "links": vos_links}}, ensure_ascii=False),
        encoding="utf-8",
    )

    axes_out = [
        {
            "idx": i,
            "key": a[0],
            "short": a[1],
            "label": a[1],
            "question": a[2],
            "color": a[3],
            "stage": a[4],
            "desc": a[5],
            "pillar": a[6],
            "item_count": sum(1 for r in records if r["_axis"] == a[0]),
        }
        for i, a in enumerate(AXES)
    ]
    base_ideas_out = [
        {
            "idx": i,
            "id": b["id"],
            "pillar": b["pillar"],
            "axis": b["axis"],
            "axis_idx": ax_idx_map[b["axis"]],
            "stage_col": b["stage_col"],
            "row": b["row"],
            "label": b["label"],
            "short": b["short"],
            "color": axis_meta[b["axis"]]["color"],
            "problem": b["problem"],
            "mechanism": b["mechanism"],
            "total_items": len(idea_members[b["id"]]),
            "primary_items": sum(1 for r in records if r["_primary_idea"] == b["id"]),
        }
        for i, b in enumerate(BASE_IDEAS)
    ]

    Path(os.path.join(OUT_ROOT, ".graphify_extract.json")).write_text(json.dumps(extraction, ensure_ascii=False), encoding="utf-8")
    Path(os.path.join(OUT_ROOT, ".graphify_analysis.json")).write_text(
        json.dumps({
            "axes": axes_out,
            "domains": axes_out,
            "base_ideas": base_ideas_out,
            "idea_links": idea_links,
            "trails": GUIDED_TRAILS,
            "timeline": timeline_obj,
            "leiden_clusters": leiden_meta,
            "leiden_communities": {str(k): v for k, v in leiden_comms.items()},
            "node_metrics": node_metrics,
            "top_pillars": top_pillars,
            "top_bridges": top_bridges,
            "hyperedges": hyperedges,
            "diagnostics": {k: v for k, v in diag.items() if k != "producer_suppression"},
            "communities": {str(k): v for k, v in communities.items()},
            "community_labels": {str(k): v for k, v in labels.items()},
            "cohesion": {str(k): v for k, v in cohesion.items()},
            "gods": gods,
            "surprises": surprises,
            "questions": questions,
            "stats": {
                "corpus_counts": dict(Counter(r["corpus"] for r in records)),
                "source_folder_count": len({r.get("source_folder", r["corpus"]) for r in records}),
                "total_items": len(records),
                "total_nodes": G.number_of_nodes(),
                "total_edges": G.number_of_edges(),
                "total_hyperedges": len(hyperedges),
                "total_cites": total_cites,
                "cross_folder_cites": cross_cites,
                "shared_references": bib_edges,
                "related_work": related_edges,
                "cross_folder_same_work": cross_same_work,
                "intra_folder_dups": intra_same_work,
                "deg1_leaves": deg1_count,
                "avg_item_degree": round(avg_deg, 2),
                "axes_count": len(AXES),
                "base_ideas_count": len(BASE_IDEAS),
                "biology_ideas_count": sum(1 for b in BASE_IDEAS if b["pillar"] == "biology"),
                "ml_ideas_count": sum(1 for b in BASE_IDEAS if b["pillar"] == "ml"),
                "idea_links_count": len(idea_links),
                "backbone_links_count": G_backbone.number_of_edges(),
                "idea_web_components": idea_components,
                "backbone_components": bb_components,
                "idea_web_avg_degree": round(avg_idea_deg, 2),
                "trails_count": len(GUIDED_TRAILS),
                "timeline_eras_count": len(eras_enriched),
                "timeline_milestones_count": len(matched_milestones),
                "timeline_lineage_count": len(timeline_lineage),
                "valid_years_count": sum(era_counts.values()),
                "leiden_clusters": len(leiden_comms),
                "leiden_modularity": q_leiden,
                "manual_modularity": q_axes,
                "graphify_default_modularity": q_graphify,
                "max_kcore": int(max(kcore.values())) if kcore else 0,
                "kcore_8plus": sum(1 for nid in item_nids if kcore.get(nid, 0) >= 8),
                "canonical_concepts": len(BASE_IDEAS),
                "canonical_datasets": len(ds_nodes_all),
                "prolific_authors": sum(1 for n in nodes if n.get("kind") == "author"),
            },
        }, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
