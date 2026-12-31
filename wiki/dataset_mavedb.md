# MaveDB

- **Pillar & Stage:** Basics of Machine Learning · **3. Representation AI** (`dataset`) · **Grounded Works:** **8**
- **Core Question:** How do neural networks learn DNA, protein & tissue representations?
- **What It Addresses:** Benchmark & reference resource anchoring 'Sequence & 3D Foundation Models'.
- **First-Principles Mechanism:** Canonical benchmark/atlas referenced by 8 works, anchored to 'Sequence & 3D Foundation Models'.
- **Top Source Folders:** `variants` (8)

## Verbatim Evidence & Citations

> "Protein Language Models (pLMs) use the latest deep learning (DL) algorithms to leverage growing databases of protein sequences. These methods learn to predict missing or masked amino acids from the context of entire sequence regions."
> — [Embeddings from protein language models predict conservation and variant effects](https://doi.org/10.1007/s00439-021-02411-y) (Marquet, Céline et al., 2021) · `OpenAlex Abstract` · local: `variants/variant_effect_prediction/Embeddings from protein language models predict conservation and variant effects _ SpringerLink.html`

> "The assessment of variant effect predictor (VEP) performance is fraught with biases introduced by benchmarking against clinical observations."
> — [Updated benchmarking of variant effect predictors using deep mutational scanning](https://doi.org/10.15252/msb.202211474) (Livesey, Benjamin J et al., 2023) · `OpenAlex Abstract` · local: `variants/variant_effect_prediction/Updated benchmarking of variant effect predictors using deep mutational scanning _ Molecular Systems Biology.html`

> "Accurate prediction of the functional impact of missense variants is important for disease gene discovery, clinical genetic diagnostics, therapeutic strategies, and protein engineering. Previous efforts have focused on predicting a binary pathogenicity classification, but the functional impact of missense variants is multi-dimensional."
> — [PreMode predicts mode-of-action of missense variants by deep graph representation learning of protein sequence and structural context](https://doi.org/10.1038/s41467-025-62318-4) (Zhong, Guojie et al., 2025) · `OpenAlex Abstract` · local: `variants/proteogenomics_protein_variants/PreMode predicts mode-of-action of missense variants by deep graph representation learning of protein sequence and structural context _ Nature Communications.html`

> "The most common input format is a VCF file but other formats are supported including dbSNP identifiers, 23&Me and Ancestry.com file formats. The analysis performed by OpenCRAVAT depends upon user-selected annotation and visualization options, available for download from the free OpenCRAVAT Store."
> — [Intro to OpenCRAVAT](https://open-cravat.readthedocs.io/en/latest/Home.html) · `Body text` · local: `variants/bioinformatics_workflows_tools/Intro to OpenCRAVAT — open-cravat documentation.html`

> "However, these models lack standardized performance assessments, leading to considerable variability in model evaluations. This poses the question: How effectively do deep learning methods classify unknown GVs and align them with clinically-verified GVs?"
> — [GV-Rep: A Large-Scale Dataset for Genetic Variant Representation Learning](https://arxiv.org/abs/2407.16940v1) (Zehui Li et al., 2024) · `Abstract` · local: `variants/clinical_rare_disease/GV-Rep_ A Large-Scale Dataset for Genetic Variant Representation Learning.html`

> "Here, we integrate large-scale experimental measurements and neural network models to provide evidence that allostery is a widespread cause of loss-of-function variant pathogenicity in human genetic diseases. In addition, our analyses reveal a conserved distance-dependent decay of allosteric mutational effects outside of protein active sites."
> — [Allostery is a widespread cause of loss-of-function variant pathogenicity](https://doi.org/10.1101/2025.06.20.660737) (Xiaotian Liao et al., 2025) · `Abstract` · local: `variants/clinical_rare_disease/Allostery is a widespread cause of loss-of-function variant pathogenicity _ bioRxiv.html`

> "DECIPHER helps the clinical community share and compare human genome variants and phenotypes in a database of tens of thousands of patients worldwide"
> — [DECIPHER v11.33: Mapping the clinical genome](https://www.deciphergenomics.org/) · `Abstract` · local: `variants/clinical_rare_disease/DECIPHER v11.33_ Mapping the clinical genome.html`

> "This ClinGen integration also underpins our search feature, enabling users to search for variants of interest across MaveDB datasets."
> — [About MaveDB](https://www.mavedb.org/about) · `Body text` · local: `variants/variant_effect_prediction/MaveDB.html`

## Top Grounded Literature & Code

| Year | Title | Citations | Verified Source / OA / Code | Local Path |
| :--- | :--- | ---: | :--- | :--- |
| 2021 | Embeddings from protein language models predict conservation and variant effects | 214 | [DOI](https://doi.org/10.1007/s00439-021-02411-y) · [OA](https://link.springer.com/content/pdf/10.1007/s00439-021-02411-y.pdf) · [code](https://github.com/Rostlab/VESPA) | `variants/variant_effect_prediction/Embeddings from protein language models predict conservation and variant effects _ SpringerLink.html` |
| 2023 | Updated benchmarking of variant effect predictors using deep mutational scanning | 136 | [DOI](https://doi.org/10.15252/msb.202211474) · [OA](https://onlinelibrary.wiley.com/doi/pdfdirect/10.15252/msb.202211474) · [code](https://github.com/debbiemarkslab/EVcouplings) | `variants/variant_effect_prediction/Updated benchmarking of variant effect predictors using deep mutational scanning _ Molecular Systems Biology.html` |
| 2025 | PreMode predicts mode-of-action of missense variants by deep graph representation lea | 20 | [DOI](https://doi.org/10.1038/s41467-025-62318-4) · [OA](https://www.nature.com/articles/s41467-025-62318-4.pdf) · [code](https://github.com/chloechsu/combining-evolutionary-and-assay-labelled-data) | `variants/proteogenomics_protein_variants/PreMode predicts mode-of-action of missense variants by deep graph representation learning of protein sequence and structural context _ Nature Communications.html` |
| - | Intro to OpenCRAVAT | 0 | [source](https://open-cravat.readthedocs.io/en/latest/Home.html) · [code](https://github.com/KarchinLab/open-cravat-readthedocs) | `variants/bioinformatics_workflows_tools/Intro to OpenCRAVAT — open-cravat documentation.html` |
| 2024 | GV-Rep: A Large-Scale Dataset for Genetic Variant Representation Learning | 0 | [DOI](https://arxiv.org/abs/2407.16940v1) · [code](https://github.com/bowang-lab/genomic-FM) | `variants/clinical_rare_disease/GV-Rep_ A Large-Scale Dataset for Genetic Variant Representation Learning.html` |
| 2025 | Allostery is a widespread cause of loss-of-function variant pathogenicity | 0 | [DOI](https://doi.org/10.1101/2025.06.20.660737) · [code](https://github.com/lehner-lab/allostery_pathogenicity) | `variants/clinical_rare_disease/Allostery is a widespread cause of loss-of-function variant pathogenicity _ bioRxiv.html` |
| - | DECIPHER v11.33: Mapping the clinical genome | 0 | [source](https://www.deciphergenomics.org/) · [code](https://github.com/ImperialCardioGenetics/variantfx) | `variants/clinical_rare_disease/DECIPHER v11.33_ Mapping the clinical genome.html` |
| - | About MaveDB | 0 | [source](https://www.mavedb.org/about) · [code](https://github.com/VariantEffect/mavedb-api) | `variants/variant_effect_prediction/MaveDB.html` |
