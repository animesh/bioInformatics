# Reproducible Pipelines & FAIR Data

- **Pillar & Stage:** Basics of Machine Learning · **1. Data & Noise** (`idea`) · **Grounded Works:** **2275**
- **Core Question:** How do we clean raw biological measurements & scale pipelines?
- **What It Addresses:** Ad-hoc scripts, unversioned dependencies, mismatched identifiers & single-core loops prevent multi-terabyte cross-cohort ML training and reproducibility.
- **First-Principles Mechanism:** Declarative workflow engines (Nextflow/nf-core/Snakemake), GPU/columnar stores (Polars-bio), containers & FAIR biomedical ontologies standardize inputs.
- **Top Source Folders:** `variants` (296), `Medicine` (244), `hpc` (151), `DashBoard` (138), `DIA` (109), `LLM` (103), `Colab Notebooks` (72), `singleCell` (66)

## Inter-Concept Scientific Connections

### Downstream Applications & Effects
- `→ co-addressed with` **[Proteome & Translation Dynamics](./bio_proteome_quant.md)** — Empirically coupled across 157 co-addressed papers and 118 cross-concept citations. (*157 co-addressed papers · 118 cross-citations*)
- `→ co-addressed with` **[Cell Identity, Lineage & Plasticity](./bio_cell_states.md)** — Empirically coupled across 173 co-addressed papers and 51 cross-concept citations. (*173 co-addressed papers · 51 cross-citations*)
- `→ equips tools` **[Clinical LLMs, Explainability & Agents](./ml_reasoning_agents.md)** — MCP tool servers, FAIR portals and ontologies equip agentic co-scientists. (*189 co-addressed papers · 28 cross-citations*)
- `→ co-addressed with` **[Chromatin, Enhancers & Splicing](./bio_gene_regulation.md)** — Empirically coupled across 146 co-addressed papers and 10 cross-concept citations. (*146 co-addressed papers · 10 cross-citations*)
- `→ standardizes` **[Genome Assembly & Variant Calling](./bio_genome_variation.md)** — Containerized Nextflow/GIAB pipelines standardize reproducible genome assembly and variant calling. (*113 co-addressed papers · 17 cross-citations*)
- `→ scales` **[Noise, Batch & Compositional Bias](./ml_noise_bias.md)** — Reproducible workflows and FAIR schemas feed standardized assays into batch/count normalization. (*113 co-addressed papers · 10 cross-citations*)
- `→ co-addressed with` **[Missing Data, FDR & Calibration](./ml_stats_uncertainty.md)** — Empirically coupled across 102 co-addressed papers and 20 cross-concept citations. (*102 co-addressed papers · 20 cross-citations*)
- `→ co-addressed with` **[Biomarkers, Risk & Drug Discovery ML](./ml_clinical_prediction.md)** — Empirically coupled across 67 co-addressed papers and 46 cross-concept citations. (*67 co-addressed papers · 46 cross-citations*)
- `→ co-addressed with` **[Complex Traits, Rare Disease & Aging](./bio_complex_aging.md)** — Empirically coupled across 70 co-addressed papers and 22 cross-concept citations. (*70 co-addressed papers · 22 cross-citations*)
- `→ co-addressed with` **[Gene & Protein Regulatory Networks](./bio_regulatory_networks.md)** — Empirically coupled across 57 co-addressed papers and 27 cross-concept citations. (*57 co-addressed papers · 27 cross-citations*)
- `→ co-addressed with` **[Brain, Neural Circuits & Behavior](./bio_neurobiology.md)** — Empirically coupled across 64 co-addressed papers and 6 cross-concept citations. (*64 co-addressed papers · 6 cross-citations*)
- `→ co-addressed with` **[Sequence & 3D Foundation Models](./ml_sequence_structure_ai.md)** — Empirically coupled across 55 co-addressed papers and 10 cross-concept citations. (*55 co-addressed papers · 10 cross-citations*)

## Verbatim Evidence & Citations

> "Highly accurate protein structure prediction with AlphaFold In the format provided by the authors and unedited Supplementary information https://doi.org/10.1038/s41586-021-03819-2 ACCELERATED ARTICLE PREVIEW Supplementary Information for: Highly accurate protein structure prediction with AlphaFold John Jumper11*+, Richard Evans1*, Alexander Pritzel1*, Tim Green1*, Michael Figurnov1*, Olaf Ronneber"
> — [Supplementary Information for Highly accurate protein structure prediction with AlphaFold](https://doi.org/10.1038/s41586-021-03819-2) (AlphaFold team, 2021) · `Abstract / Summary` · local: `neuro/AF2supp.pdf`

> "Even though automated functional annotation of genes represents a fundamental step in most genomic and metagenomic workflows, it remains challenging a"
> — [eggNOG-mapper v2: Functional Annotation, Orthology Assignments, and Domain Prediction at the Metagenomic Scale](https://doi.org/10.1093/molbev/msab293) (Cantalapiedra, Carlos P et al., 2021) · `OpenAlex Abstract` · local: `microbiome/eggNOG-mapper v2_ Functional Annotation, Orthology Assignments, and Domain Prediction at the Metagenomic Scale _ Molecular Biology and Evolution _ Oxford Academic.html`

> "Furthermore, we provide quantification algo- rithms for all common forms of tandem mass tags (TMT)19 and isobaric tags for relative and absolute quantitation (iTRAQ)20 labeling, including higher-plex TMT with more than one reporter per nominal mass21 and multinotch MS3 quantification22."
> — [The MaxQuant computational platform for mass spectrometry&ndash;based shotgun proteomics](https://doi.org/10.1038/nprot.2016.136) (Stefka Tyanova, 2016) · `PDF Page 1` · local: `MZ1/maxQuant.pdf`

> "We developed the Genomic Regions Enrichment of Annotations Tool (GREAT) to analyze the functional significance of cis-regulatory regions identified by localized measurements of DNA binding events across an entire genome."
> — [GREAT improves functional interpretation of cis-regulatory regions](https://doi.org/10.1038/nbt.1630) (McLean, Cory Y et al., 2010) · `OpenAlex Abstract` · local: `variants/functional_genomics_rna_splicing/GREAT improves functional interpretation of cis-regulatory regions _ Nature Biotechnology.html`

> "# nf-core/rnaseq: Citations ## [nf-core](https://pubmed.ncbi.nlm.nih.gov/32055031/) > Ewels PA, Peltzer A, Fillinger S, Patel H, Alneberg J, Wilm A, Garcia MU, Di Tommaso P, Nahnsen S. The nf-core framework for community-curated bioinformatics pipelines."
> — [nf-core/rnaseq: Citations](https://doi.org/10.1038/s41587-020-0439-x) (Philip Ewels et al., 2020) · `Summary` · local: `mhcquant/CITATIONS.md`

> "The use of retrieval-augmented generation (RAG) to retrieve relevant information from an external knowledge source enables large language models (LLMs) to answer questions over private and/or previously unseen document collections."
> — [From Local to Global: A Graph RAG Approach to Query-Focused Summarization](https://arxiv.org/abs/2404.16130v1) (Darren Edge et al., 2024) · `Abstract` · local: `LLM/From Local to Global_ A Graph RAG Approach to Query-Focused Summarization.html`

> "We present ilastik, an easy-to-use interactive tool that brings machine-learning-based (bio)image analysis to end users without substantial computational expertise. It contains pre-defined workflows for image segmentation, object classification, counting and tracking."
> — [ilastik: interactive machine learning for (bio)image analysis](https://doi.org/10.1038/s41592-019-0582-9) (Stuart Berg et al., 2019) · `OpenAlex Abstract` · local: `Medicine/medical_imaging/ilastik_ interactive machine learning for (bio)image analysis - PubMed.html`

> "This paper presents the first comprehensive framework for fully automatic scientific discovery, enabling frontier large language models to perform research independently and communicate their findings."
> — [The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery](https://arxiv.org/abs/2408.06292) (Lu, Chris et al., 2024) · `OpenAlex Abstract` · local: `LLM/[2408.06292] The AI Scientist_ Towards Fully Automated Open-Ended Scientific Discovery.html`

> "We evaluate BioGPT on six biomedical natural language processing tasks and demonstrate that our model outperforms previous models on most tasks. Especially, we get 44.98%, 38.42% and 40.76% F1 score on BC5CDR, KD-DTI and DDI end-to-end relation extraction tasks, respectively, and 78.2% accuracy on PubMedQA, creating a new record."
> — [BioGPT: generative pre-trained transformer for biomedical text generation and mining](https://doi.org/10.1093/bib/bbac409) (Renqian Luo et al., 2022) · `OpenAlex Abstract` · local: `Medicine/clinical_ai_llms/biogpt.pdf`

> "EEG revealed significant differences in brain connectivity: Brain-only participants exhibited the strongest, most distributed networks; Search Engine users showed moderate engagement; and LLM users displayed the weakest connectivity. Cognitive activity scaled down in relation to external tool use."
> — [Your Brain on ChatGPT: Accumulation of Cognitive Debt when Using an AI Assistant for Essay Writing Task](https://arxiv.org/abs/2506.08872) (Kosmyna, Nataliya et al., 2025) · `OpenAlex Abstract` · local: `LLM/[2506.08872] Your Brain on ChatGPT_ Accumulation of Cognitive Debt when Using an AI Assistant for Essay Writing Task.html`

## Top Grounded Literature & Code

| Year | Title | Citations | Verified Source / OA / Code | Local Path |
| :--- | :--- | ---: | :--- | :--- |
| 2021 | Supplementary Information for Highly accurate protein structure prediction with Alpha | 51371 | [DOI](https://doi.org/10.1038/s41586-021-03819-2) · [OA](https://www.nature.com/articles/s41586-021-03819-2.pdf) | `neuro/AF2supp.pdf` |
| 2021 | eggNOG-mapper v2: Functional Annotation, Orthology Assignments, and Domain Prediction | 5943 | [DOI](https://doi.org/10.1093/molbev/msab293) · [OA](https://academic.oup.com/mbe/article-pdf/38/12/5825/41714617/msab293.pdf) · [code](https://github.com/eggnogdb/eggnog-mapper) | `microbiome/eggNOG-mapper v2_ Functional Annotation, Orthology Assignments, and Domain Prediction at the Metagenomic Scale _ Molecular Biology and Evolution _ Oxford Academic.html` |
| 2016 | The MaxQuant computational platform for mass spectrometry&ndash;based shotgun proteom | 5027 | [DOI](https://doi.org/10.1038/nprot.2016.136) | `MZ1/maxQuant.pdf` |
| 2010 | GREAT improves functional interpretation of cis-regulatory regions | 4880 | [DOI](https://doi.org/10.1038/nbt.1630) · [OA](https://www.ncbi.nlm.nih.gov/pmc/articles/4840234) | `variants/functional_genomics_rna_splicing/GREAT improves functional interpretation of cis-regulatory regions _ Nature Biotechnology.html` |
| 2020 | nf-core/rnaseq: Citations | 4609 | [DOI](https://doi.org/10.1038/s41587-020-0439-x) · [OA](https://www.biorxiv.org/content/biorxiv/early/2019/05/26/610741.full.pdf) | `mhcquant/CITATIONS.md` |
| 2024 | From Local to Global: A Graph RAG Approach to Query-Focused Summarization | 3976 | [DOI](https://arxiv.org/abs/2404.16130v1) · [OA](https://arxiv.org/pdf/2404.16130) · [code](https://github.com/neo4j/NaLLM) | `LLM/From Local to Global_ A Graph RAG Approach to Query-Focused Summarization.html` |
| 2019 | ilastik: interactive machine learning for (bio)image analysis | 3808 | [DOI](https://doi.org/10.1038/s41592-019-0582-9) · [OA](http://archiv.ub.uni-heidelberg.de/volltextserver/28283/7/Berg_ilastik_2020.pdf) | `Medicine/medical_imaging/ilastik_ interactive machine learning for (bio)image analysis - PubMed.html` |
| 2024 | The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery | 2124 | [DOI](https://arxiv.org/abs/2408.06292) · [OA](https://arxiv.org/pdf/2408.06292) · [code](https://github.com/SakanaAI/AI-Scientist) | `LLM/[2408.06292] The AI Scientist_ Towards Fully Automated Open-Ended Scientific Discovery.html` |
| 2022 | BioGPT: generative pre-trained transformer for biomedical text generation and mining | 2047 | [DOI](https://doi.org/10.1093/bib/bbac409) · [OA](https://arxiv.org/pdf/2210.10341) | `Medicine/clinical_ai_llms/biogpt.pdf` |
| 2025 | Your Brain on ChatGPT: Accumulation of Cognitive Debt when Using an AI Assistant for  | 2015 | [DOI](https://arxiv.org/abs/2506.08872) · [OA](https://arxiv.org/pdf/2506.08872) | `LLM/[2506.08872] Your Brain on ChatGPT_ Accumulation of Cognitive Debt when Using an AI Assistant for Essay Writing Task.html` |
| 2020 | CheckV assesses the quality and completeness of metagenome-assembled viral genomes | 1971 | [DOI](https://doi.org/10.1038/s41587-020-00774-7) · [OA](https://www.nature.com/articles/s41587-020-00774-7.pdf) · [code](https://github.com/ekzhu/SetSimilaritySearch) | `microbiome/CheckV assesses the quality and completeness of metagenome-assembled viral genomes _ Nature Biotechnology.html` |
| 2023 | A draft human pangenome reference | 1419 | [DOI](https://doi.org/10.1038/s41586-023-05896-x) · [OA](https://www.nature.com/articles/s41586-023-05896-x.pdf) · [code](https://github.com/human-pangenomics/hpp_production_workflows) | `variants/structural_variants_pangenomes/A draft human pangenome reference _ Nature.html` |
| 2022 | decoupleR: ensemble of computational methods to infer biological activities from omic | 1413 | [DOI](https://doi.org/10.1093/bioadv/vbac016) · [OA](https://academic.oup.com/bioinformaticsadvances/article-pdf/2/1/vbac016/42951437/vbac016.pdf) · [code](https://bioconductor.org/packages/decoupleR/) | `cOmics/decoupleR_ ensemble of computational methods to infer biological activities from omics data _ Bioinformatics Advances _ Oxford Academic.html` |
| 2026 | Accelerating scientific discovery with Co-Scientist | 1387 | [DOI](https://doi.org/10.1038/s41586-026-10644-y) · [OA](https://www.nature.com/articles/s41586-026-10644-y_reference.pdf) | `MCP/Accelerating scientific discovery with Co-Scientist _ Nature.html` |
| 2024 | Yi: Open Foundation Models by 01.AI | 1368 | [DOI](https://arxiv.org/abs/2403.04652) · [OA](https://arxiv.org/pdf/2403.04652) | `LLM/[2403.04652] Yi_ Open Foundation Models by 01.AI.html` |
