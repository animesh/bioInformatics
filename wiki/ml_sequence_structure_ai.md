# Sequence & 3D Foundation Models

- **Pillar & Stage:** Basics of Machine Learning · **3. Representation AI** (`idea`) · **Grounded Works:** **548**
- **Core Question:** How do neural networks learn DNA, protein & tissue representations?
- **What It Addresses:** Raw DNA nucleotides and protein sequences lack labeled functional annotations for nearly all missense variants, enhancers & novel protein folds.
- **First-Principles Mechanism:** Self-supervised genomic & protein transformers (AlphaGenome, Evo2, Enformer, ESM, AlphaMissense), AlphaFold/OpenFold & Foldseek learn structure and function from sequence.
- **Top Source Folders:** `variants` (135), `Structure` (104), `proteomics` (34), `Medicine` (30), `Colab Notebooks` (30), `LLM` (26), `DIA` (22), `Diffusion` (16)

## Inter-Concept Scientific Connections

### Upstream Inputs & Calibrations
- `← supervises` **[Evolution, Selection & Ancestry](./bio_evolution_ancestry.md)** — Evolutionary MSA and purifying constraint supervise DNA/protein language model representations. (*64 co-addressed papers · 79 cross-citations*)
- `← co-addressed with` **[Reproducible Pipelines & FAIR Data](./ml_data_engineering.md)** — Empirically coupled across 55 co-addressed papers and 10 cross-concept citations. (*55 co-addressed papers · 10 cross-citations*)
- `← calibrates` **[Missing Data, FDR & Calibration](./ml_stats_uncertainty.md)** — Calibrated uncertainty and FDR filtering safeguard deep biological sequence/structure training. (*19 co-addressed papers · 1 cross-citations*)

### Downstream Applications & Effects
- `→ co-addressed with` **[Clinical LLMs, Explainability & Agents](./ml_reasoning_agents.md)** — Empirically coupled across 54 co-addressed papers and 60 cross-concept citations. (*54 co-addressed papers · 60 cross-citations*)
- `→ predicts cis-effects` **[Chromatin, Enhancers & Splicing](./bio_gene_regulation.md)** — Deep genomic models (AlphaGenome/Enformer) predict chromatin and splice effects directly from DNA. (*64 co-addressed papers · 29 cross-citations*)
- `→ accelerates binders` **[Biomarkers, Risk & Drug Discovery ML](./ml_clinical_prediction.md)** — 3D structure prediction and generative protein design accelerate therapeutic binder engineering. (*24 co-addressed papers · 38 cross-citations*)
- `→ predicts fold` **[Proteome & Translation Dynamics](./bio_proteome_quant.md)** — AlphaFold 3D structures and protein LMs bridge measured peptide abundance to structural mechanism. (*24 co-addressed papers · 20 cross-citations*)
- `→ prioritizes for` **[Causal Inference & Counterfactuals](./ml_causal_inference.md)** — Variant pathogenicity and 3D structure scores supply strong functional priors for causal fine-mapping. (*2 co-addressed papers · 1 cross-citations*)

## Verbatim Evidence & Citations

> "Highly accurate protein structure prediction with AlphaFold In the format provided by the authors and unedited Supplementary information https://doi.org/10.1038/s41586-021-03819-2 ACCELERATED ARTICLE PREVIEW Supplementary Information for: Highly accurate protein structure prediction with AlphaFold John Jumper11*+, Richard Evans1*, Alexander Pritzel1*, Tim Green1*, Michael Figurnov1*, Olaf Ronneber"
> — [Supplementary Information for Highly accurate protein structure prediction with AlphaFold](https://doi.org/10.1038/s41586-021-03819-2) (AlphaFold team, 2021) · `Abstract / Summary` · local: `neuro/AF2supp.pdf`

> "†Genes mutated in the discovery screen were sequenced in 24 additional tumor samples of the affected tumor type. ‡Intronic mutations within 4 bp of exon/intron boundary."
> — [The Consensus Coding Sequences of Human Breast and Colorectal Cancers](https://doi.org/10.1126/science.1133427) (Tobias Sjöblom et al., 2006) · `OpenAlex Abstract` · local: `Oncology/cancer_genomics_evolution_atlases/neoplasm/268.pdf`

> "As structure prediction methods are generating millions of publicly available protein structures, searching these databases is becoming a bottleneck. Foldseek aligns the structure of a query protein against a database by describing tertiary amino acid interactions within proteins as sequences over a structural alphabet."
> — [Fast and accurate protein structure search with Foldseek](https://doi.org/10.1038/s41587-023-01773-0) (van Kempen, Michel et al., 2023) · `OpenAlex Abstract` · local: `Structure/Fast and accurate protein structure search with Foldseek _ Nature Biotechnology.html`

> "## Access AlphaMissense predictions: Predictions for human major transcripts and isoforms are provided [here](https://console.cloud.google.com/storage/browser/dm_alphamissense). You can use these files with the Ensembl VEP tool and [AlphaMissense plug-in](https://www.ensembl.org/info/docs/tools/vep/script/vep_plugins.html)."
> — [Accurate proteome-wide missense variant effect prediction with AlphaMissense](https://doi.org/10.1126/science.adg7492) (Jun Cheng et al., 2023) · `GitHub README` · local: `variants/variant_effect_prediction/Accurate proteome-wide missense variant effect prediction with AlphaMissense _ Science.html`

> "Here we show that language models trained at scale on evolutionary data can ..."
> — [Simulating 500 million years of evolution with a language model](https://doi.org/10.1126/science.ads0018) (Thomas Hayes et al., 2025) · `Abstract` · local: `LLM/Simulating 500 million years of evolution with a language model _ Science.html`

> "Deep-learning language models have shown promise in various biotechnological applications, including protein design and engineering."
> — [Large language models generate functional protein sequences across diverse families](https://doi.org/10.1038/s41587-022-01618-2) (Madani, Ali et al., 2023) · `OpenAlex Abstract` · local: `DIA/Large language models generate functional protein sequences across diverse families _ Nature Biotechnology.html`

> "Here, we developed an ‘omics-based’ framework to evaluate ARG risk considering human-associated-enrichment, gene mobility, and host pathogenicity."
> — [An omics-based framework for assessing the health risk of antimicrobial resistance genes](https://doi.org/10.1038/s41467-021-25096-3) (Zhang, An-Ni et al., 2021) · `OpenAlex Abstract` · local: `Medicine/genomics_omics/An omics-based framework for assessing the health risk of antimicrobial resistance genes _ Nature Communications.html`

> "Recent developments in computational methods for protein structure predictions have reached the accuracy of experimentally determined models. Although this has been independently verified, the implementation of these methods across structural-biology applications remains to be tested."
> — [A structural biology community assessment of AlphaFold2 applications](https://doi.org/10.1038/s41594-022-00849-w) (Akdel, Mehmet et al., 2022) · `OpenAlex Abstract` · local: `Structure/A structural biology community assessment of AlphaFold2 applications _ Nature Structural & Molecular Biology.html`

> "Genomic studies have revealed thousands of common gen..."
> — [Searching for missing heritability: Designing rare variant association studies](https://doi.org/10.1073/pnas.1322563111) (Zuk, Or et al., 2014) · `OpenAlex Abstract` · local: `Medicine/genomics_omics/Searching for missing heritability_ Designing rare variant association studies _ PNAS.html`

> "Experimental data on nearly half a million computational designs and hundreds of thousands of point mutants provide detailed feedback on the strengths and limitations of the method and of our current understanding of protein–protein interactions, and should guide improvements of both."
> — [Design of protein-binding proteins from the target structure alone](https://doi.org/10.1038/s41586-022-04654-9) (Cao, Longxing et al., 2022) · `OpenAlex Abstract` · local: `Structure/Design of protein-binding proteins from the target structure alone _ Nature.html`

## Top Grounded Literature & Code

| Year | Title | Citations | Verified Source / OA / Code | Local Path |
| :--- | :--- | ---: | :--- | :--- |
| 2021 | Supplementary Information for Highly accurate protein structure prediction with Alpha | 51371 | [DOI](https://doi.org/10.1038/s41586-021-03819-2) · [OA](https://www.nature.com/articles/s41586-021-03819-2.pdf) | `neuro/AF2supp.pdf` |
| 2006 | The Consensus Coding Sequences of Human Breast and Colorectal Cancers | 3674 | [DOI](https://doi.org/10.1126/science.1133427) | `Oncology/cancer_genomics_evolution_atlases/neoplasm/268.pdf` |
| 2023 | Fast and accurate protein structure search with Foldseek | 3236 | [DOI](https://doi.org/10.1038/s41587-023-01773-0) · [OA](https://www.nature.com/articles/s41587-023-01773-0.pdf) · [code](https://github.com/simd-everywhere/simde) | `Structure/Fast and accurate protein structure search with Foldseek _ Nature Biotechnology.html` |
| 2023 | Accurate proteome-wide missense variant effect prediction with AlphaMissense | 2585 | [DOI](https://doi.org/10.1126/science.adg7492) · [OA](https://www.science.org/history/c51c2d58-93ae-4963-a7e4-c0d7c3bc4342/science.adg7492.v1.pdf) · [code](https://github.com/deepmind/alphamissense) | `variants/variant_effect_prediction/Accurate proteome-wide missense variant effect prediction with AlphaMissense _ Science.html` |
| 2025 | Simulating 500 million years of evolution with a language model | 1550 | [DOI](https://doi.org/10.1126/science.ads0018) · [OA](https://doi.org/10.1101/2024.07.01.600583) · [code](https://github.com/evolutionaryscale/esm) | `LLM/Simulating 500 million years of evolution with a language model _ Science.html` |
| 2023 | Large language models generate functional protein sequences across diverse families | 1483 | [DOI](https://doi.org/10.1038/s41587-022-01618-2) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC10400306/pdf/nihms-1915837.pdf) · [code](https://github.com/salesforce/ctrl) | `DIA/Large language models generate functional protein sequences across diverse families _ Nature Biotechnology.html` |
| 2021 | An omics-based framework for assessing the health risk of antimicrobial resistance ge | 1055 | [DOI](https://doi.org/10.1038/s41467-021-25096-3) · [OA](https://www.nature.com/articles/s41467-021-25096-3.pdf) · [code](https://github.com/caozhichongchong/arg_ranker) | `Medicine/genomics_omics/An omics-based framework for assessing the health risk of antimicrobial resistance genes _ Nature Communications.html` |
| 2022 | A structural biology community assessment of AlphaFold2 applications | 778 | [DOI](https://doi.org/10.1038/s41594-022-00849-w) · [OA](https://www.nature.com/articles/s41594-022-00849-w.pdf) · [code](https://github.com/aozalevsky/alphafold2_vs_swissmodel) | `Structure/A structural biology community assessment of AlphaFold2 applications _ Nature Structural & Molecular Biology.html` |
| 2014 | Searching for missing heritability: Designing rare variant association studies | 729 | [DOI](https://doi.org/10.1073/pnas.1322563111) · [OA](https://www.pnas.org/content/pnas/111/4/E455.full.pdf) | `Medicine/genomics_omics/Searching for missing heritability_ Designing rare variant association studies _ PNAS.html` |
| 2022 | Design of protein-binding proteins from the target structure alone | 708 | [DOI](https://doi.org/10.1038/s41586-022-04654-9) · [OA](https://www.nature.com/articles/s41586-022-04654-9.pdf) · [code](https://github.com/rifdock/rifdock) | `Structure/Design of protein-binding proteins from the target structure alone _ Nature.html` |
| 2022 | Design of protein binding proteins from target structure alone | 708 | [DOI](https://doi.org/10.1038/s41586-022-04654-9) · [OA](https://www.nature.com/articles/s41586-022-04654-9.pdf) | `Structure/Design of protein binding proteins from target structure alone _ Nature.html` |
| 2014 | DISEASES: Text mining and data integration of disease–gene associations | 665 | [DOI](https://doi.org/10.1016/j.ymeth.2014.11.020) · [OA](https://www.sciencedirect.com/science/article/pii/S1046202314003831/pdf) | `Medicine/genomics_omics/DISEASES_ Text mining and data integration of disease–gene associations - ScienceDirect.html` |
| 2023 | Predicting multiple conformations via sequence clustering and AlphaFold2 | 664 | [DOI](https://doi.org/10.1038/s41586-023-06832-9) · [code](https://github.com/HWaymentSteele/AF_Cluster) | `Medicine/genomics_omics/Predicting multiple conformations via sequence clustering and AlphaFold2 _ Nature.html` |
| 2020 | Evidence for 28 genetic disorders discovered by combining healthcare and research dat | 656 | [DOI](https://doi.org/10.1038/s41586-020-2832-5) · [OA](https://www.ncbi.nlm.nih.gov/pmc/articles/7116826) · [code](https://github.com/queenjobo/DeNovoWEST) | `Medicine/genomics_omics/Evidence for 28 genetic disorders discovered by combining healthcare and research data _ Nature.html` |
| 2012 | Principles for designing ideal protein structures | 636 | [DOI](https://doi.org/10.1038/nature11600) · [OA](http://europepmc.org/articles/PMC3705962) | `Structure/Principles for designing ideal protein structures _ Nature.html` |
