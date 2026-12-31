# Graph Report - GD  (2026-12-31)

## Corpus Check
- 10913 files · ~0 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 12228 nodes · 48868 edges · 10 communities
- Extraction: 56% EXTRACTED · 44% INFERRED · 0% AMBIGUOUS · INFERRED: 21445 edges (avg confidence: 0.5)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Bio 1. DNA & Evolution
- Bio 2. RNA & Regulation
- Bio 3. Proteins & Chemistry
- Bio 4. Cells & Organs
- Bio 5. Disease & Medicine
- ML 1. Data & Noise
- ML 2. Statistical Rigor
- ML 3. Representation AI
- ML 4. Causal Inference
- ML 5. Clinical & Agentic AI

## God Nodes (most connected - your core abstractions)
1. `Supplementary Information for Highly accurate protein structure prediction with AlphaFold` - 163 edges
2. `animesh/PoCA` - 153 edges
3. `Acquisition and Analysis of DIA-Based Proteomic Data: A Comprehensive Survey in 2023` - 148 edges
4. `Best practices for single-cell analysis across modalities` - 126 edges
5. `Genome-wide association studies` - 99 edges
6. `Comprehensive Integration of Single-Cell Data` - 99 edges
7. `Applications of single-cell RNA sequencing in drug discovery and development` - 92 edges
8. `Mass-spectrometry-based proteomics: from single cells to clinical applications` - 91 edges
9. `Accurate Proteome-wide Label-free Quantification by Delayed Normalization and Maximal Peptide Ratio Extraction, Termed M` - 89 edges
10. `Current best practices in single‐cell RNA‐seq analysis: a tutorial | Molecular Systems Biology` - 86 edges

## Surprising Connections (you probably didn't know these)
- `Is French-style health care the answer? Why we should stop idealising other health systems` --related_work--> `How are RCTs developed and conducted in the NHS? Talk first presented at the White Rose CPD Master Class: Design & Condu`  [INFERRED]
  Medicine/ehr_digital_health/Is French-style health care the answer_ Why we should stop idealising other health systems _ Nuffield Trust.html → Statistics/notesBMJ/www-users.york.ac.uk/~mb55/talks/trialsinnhs.pdf
- `Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics` --related_work--> `Under the hood`  [INFERRED]
  ML/GPT3CaseHistory.pdf → Medicine/ehr_digital_health/CLU - the technology behind autonomous coding - Nym Health.html
- `genomeSeqVar4Med` --related_work--> `ECG_DL`  [INFERRED]
  variants/clinical_rare_disease/genomeSeqVar4Med.png → Medicine/medical_imaging/ECG_DL.017
- `Multi-omics integration from a large human biobank identifies key molecular mechanisms and signatures of atherosclerotic` --related_work--> `Effect of Evolocumab on Progression of Coronary Disease in Statin-Treated Patients: The GLAGOV Randomized Clinical Trial`  [INFERRED]
  cOmics/atherosclerosis.pdf → Medicine/clinical_trials_biostats/Effect of Evolocumab on Progression of Coronary Disease in Statin-Treated Patients_ The GLAGOV Randomized Clinical Trial _ Cardiology _ JAMA _ JAMA Network.html
- `Growing our donated organ supply` --related_work--> `Algorithms for Optimization`  [INFERRED]
  Medicine/neuroscience/Growing our donated organ supply _ MIT News _ Massachusetts Institute of Technology.html → Optimization/optimization.pdf

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Genome Sequence AI & Evolutionary Constraint** — var_0059, var_0028, med_0026, med_0296, med_0611, var_0331, var_0752, var_0641, var_0577, var_0015, var_0054, var_0243, dataset_population_variant_catalogs_gnomad_1000_genomes [INFERRED]
- **Pangenomes, Long Reads & GIAB Variant Benchmarking** — var_0025, var_0344, var_0667, var_0690, var_0660, var_0126, var_0040, var_0752, var_0692, var_0111, gd2_0421, var_0180, dataset_human_pangenome_t2t_chm13, dataset_giab_nist_hg002_benchmarks [INFERRED]
- **DIA Mass Spectrometry, Proteogenomics & Plasma Proteomes** — gd_2590, gd_2625, gd_2181, gd2_2101, gd_2569, gwas_0073, gd_2566, gd_2179, med_0138, gd_2555, gd_1054, gd_2844, dataset_plasma_proteomics_consortia_olink_scallop [INFERRED]
- **AlphaFold 3D Structure & Generative Protein Design** — gd_1508, gd_1328, var_0059, gd_1992, gd_1314, gd_2846, gd_1307, gd_1362, var_0718, gd_2479, var_0097, gd_1324, dataset_protein_databases_uniprot_pdb_alphafold_db, extcode_github_com_facebookresearch_esm [INFERRED]
- **Single-Cell Plasticity & Spatial Tissue Microenvironments** — gd_4037, gd_4082, gd_4051, gd_4306, gd_2911, gd_4111, gd_4005, gd_4040, var_0186, med_0219, gd_4100, var_0437, dataset_human_cell_atlas_single_cell_portals_hca_cellxgene, dataset_human_protein_atlas_spatial_atlases_hpa_visium_xenium, dataset_tumor_single_cell_spatial_atlases_htan_tisch_3ca_hmf, extcode_github_com_scverse_scanpy, extcode_github_com_satijalab_seurat_data [INFERRED]
- **Clonal Evolution, Tumor Plasticity & Therapy Resistance** — med_0729, onc_0010, var_0147, gd_3070, med_0053, var_0506, med_0579, med_0691, gd_0714, onc_0015, gd2_1728, gd_2641, dataset_cancer_genomics_atlases_tcga_pcawg_cosmic_cptac [INFERRED]
- **Biobank GWAS, Polygenic Risk & Mendelian Randomization** — med_0317, med_0316, gd2_1742, gd_2571, gd_2625, med_0056, med_0039, gd_0947, gwas_0034, var_0039, gd2_2101, med_0777, dataset_population_biobanks_uk_biobank_finngen_all_of_us, dataset_plasma_proteomics_consortia_olink_scallop, dataset_gwas_polygenic_score_catalogs_gwas_catalog_pgs_catalog [INFERRED]
- **Batch Correction, Missingness & Statistical Calibration** — gd_0114, gd_3869, gd2_0048, gd2_0038, gd_3904, gd_3936, gd_2297, gd_0227, gd_3235, gd_3315, gd_0458, gd_0220, ml_noise_bias, ml_stats_uncertainty [INFERRED]
- **Clinical Reasoning LLMs, Robust Pathology & AI Co-Scientists** — med_0826, med_0825, gd_0303, gd_0325, med_0760, med_0053, med_0756, gd_2872, path_0022, med_0337, path_0027, med_0313, dataset_medical_qa_benchmarks_medqa_pubmedqa_medmcqa [INFERRED]
- **Interactome Drug Repurposing & Target Validation Atlases** — gd2_1742, gd_0744, gd_3267, gd_1070, gd_0045, gd_0688, var_0688, var_0015, med_0031, gd_3270, gd_0207, med_0057, dataset_cancer_cell_drug_sensitivity_atlases_ccle_gdsc_depmap [INFERRED]

## Communities (10 total, 0 thin omitted)

### Community 0 - "Bio 1. DNA & Evolution"
Cohesion: 0.01
Nodes (1053): AMFR dysfunction causes autosomal recessive spastic paraplegia in human that is amenable to statin treatment in a precli, Integrating population genetics, stem cell biology and cellular genomics to study complex human diseases, Global navigation, No evidence for Peto’s paradox in terrestrial vertebrates, Personalized genome assembly for accurate cancer somatic mutation discovery using tumor-normal paired reference samples, Protein and genomic language models uncover the unexplored diversity of bacterial immunity, Race and Genetic Ancestry in Medicine — A Time for Reckoning with Racism, Refuge of spandrels (+1045 more)

### Community 1 - "Bio 2. RNA & Regulation"
Cohesion: 0.01
Nodes (688): CLIMB: High-dimensional association detection in large scale genomic data, Circular single-stranded DNA as a programmable vector for gene regulation in cell-free protein expression systems, Connecting Argumentation Frameworks and Biological Networks, Deregulated Regulators: Disease-Causing cis Variants in Transcription Factor Genes, Detection and extraction of similar features in disease-related gene groups, Machine learning applications in genetics and genomics, Mapping the Human Proteome with Physical Access to DNA, Radioprotection of healthy tissue via nanoparticle-delivered mRNA encoding for a damage-suppressor protein found in tard (+680 more)

### Community 2 - "Bio 3. Proteins & Chemistry"
Cohesion: 0.01
Nodes (1291): A Gram-negative-selective antibiotic that spares the gut microbiome, A large-scale LC-MS dataset of murine liver proteome from time course of heavy water metabolic labeling, Analysis of Complexome Profiles with the Gaussian Interaction Profiler (GIP) Reveals Novel Protein Complexes in Plasmodi, Clinical genomic profiling in the management of patients with soft tissue and bone sarcoma, Clinical glycoprotein mass spectrometry: The future of disease detection and monitoring, Copy of Zoom - GNPS Dashboard 2021, MYC-Targeting Inhibitors Generated from a Stereodiversified Bicyclic Peptide Library, Membrane phosphoinositides allosterically tune β-arrestin dynamics to facilitate GPCR core engagement (+1283 more)

### Community 3 - "Bio 4. Cells & Organs"
Cohesion: 0.00
Nodes (1575): Debugging the Doctor Brain, A New Look at P Values for Randomized Clinical Trials, AI model predicts which breast-cancer drugs work best, An atlas of protein-protein associations of human tissues prioritizes candidate disease genes, CRISPR-Cas9 Editing of the HBG1 and HBG2 Promoters to Treat Sickle Cell Disease, Cardiac vagal activity changes moderated the association of cognitive and cerebral hemodynamic variations in the prefron, Cellular atlases are unlocking the mysteries of the human body, Circulating tumor cell-blood cell crosstalk: Biology and clinical relevance (+1567 more)

### Community 4 - "Bio 5. Disease & Medicine"
Cohesion: 0.00
Nodes (1158): COVID-19 Disease Map: building a computational... - Marek Ostaszewki - ISCBacademy Webinar, Unleashing Our Immune Response to Quash Cancer, Datasets (25,807), A Bayesian framework for longitudinal EHR and genetic discovery, A New Atlas Reveals Hidden Details of The Human Body Like Never Before, A SARS-CoV-2 protein interaction map reveals targets for drug repurposing, A brief history of human disease genetics, A complex systems approach to aging biology (+1150 more)

### Community 5 - "ML 1. Data & Noise"
Cohesion: 0.00
Nodes (1877): Looking back at a failed drug pipeline through the lens of human genetics, 1.10: Nutrition- Basics, A comprehensive large-scale biomedical knowledge graph for AI-powered data-driven biomedical research, A platform for the biomedical application of large language models, Kampmann Lab, AI in Biology Demos - a hf4h Collection, Ah, Peptides. Where to Begin?, Alzheimer’s disease: insights from a network medicine perspective (+1869 more)

### Community 6 - "ML 2. Statistical Rigor"
Cohesion: 0.00
Nodes (1156): Bayesian meta-analysis in brms | A. Solomon Kurz, Data Visualization Techniques for Healthcare Data Analysis — Part III…, Diets for weight management in adults with type 2 diabetes: an umbrella review of published meta-analyses and systematic, Effect Size Calculator, Embracing Bayesian Methods in Clinical Trials: FDA’s Long-Awaited Draft Guidance, Evaluating methods for Lasso selective inference in biomedical research: a comparative simulation study, Evaluation of performance measures in predictive artificial intelligence models to support medical decisions: overview a, Is the placebo powerless? Update of a systematic review with 52 new randomized trials comparing placebo with no treatmen (+1148 more)

### Community 7 - "ML 3. Representation AI"
Cohesion: 0.01
Nodes (692): What key statistical tools dedicated to clinical trial biostatistics exist in R but are missing (or too limited) in Pyth, A Big Week in Medical A.I., A Dataset for Understanding Radiologist-Artificial Intelligence Collaboration, A deep-learning framework to predict cancer treatment response from histopathology images through imputed transcriptomic, A follow up on o1's Medical Capabilities + major concern about it's utility in Medical Diagnosis, A foundation model for joint segmentation, detection and recognition of biomedical objects across nine modalities, A fully open AI foundation model applied to chest radiography, A machine learning approach to the development and prospective evaluation of a pediatric lung sound classification model (+684 more)

### Community 8 - "ML 4. Causal Inference"
Cohesion: 0.01
Nodes (458): Clopidogrel versus aspirin for secondary prevention of coronary artery disease: a systematic review and individual patie, Maarten van Smeden on Twitter, Gifsplanation via Latent Shift Talk - MIDL2021, Guidelines for Reporting Observational Research in Urology: The Importance of Clear Reference to Causality, How side effects can improve treatment efficacy: a randomized trial, Impact of chronic GLP-1 RA and SGLT-2I therapy on in-hospital outcome of diabetic patients with acute myocardial infarct, Interpreting p values and interval estimates based on practical relevance: guidance for the sports medicine clinician, Is the evidence-based medicine movement counter-productive: are randomised controlled trials the best approach to establ (+450 more)

### Community 9 - "ML 5. Clinical & Agentic AI"
Cohesion: 0.00
Nodes (2219): DeSIDE-DDI: Interpretable prediction of drug-drug... - Eunyoung Kim - CAMDA - Poster - ISMB 2022, 10 technologies that won't exist in 5 years, 6.7930[6.871]/HST.956: Machine Learning for Healthcare, 6.871/HST.956: Machine Learning for Healthcare, A 12-gene pharmacogenetic panel to prevent adverse drug reactions: an open-label, multicentre, controlled, cluster-rando, A Better Mastodon Client, A Cell-free DNA Blood-Based Test for Colorectal Cancer Screening, A Framework for Autonomous AI-Driven Drug Discovery (+2211 more)

## Knowledge Gaps
- **27 isolated node(s):** `Diagnosis of iron deficiency and iron deficiency anemia in adults - UpToDate`, `Follow the author`, `prentice.kalbfleisch.1979`, `HoffmanCritique`, `Biological Processes as Exploratory Dynamics` (+22 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 27 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)