# Complex Traits, Rare Disease & Aging

- **Pillar & Stage:** Basics of Biology · **5. Disease & Medicine** (`idea`) · **Grounded Works:** **633**
- **Core Question:** Why do living systems fail in cancer, infection & aging?
- **What It Addresses:** Chronic disease and aging combine thousands of small-effect polygenic loci with rare Mendelian mutations and progressive multi-organ wear.
- **First-Principles Mechanism:** Biobank GWAS/WES (UK Biobank/FinnGen), polygenic scores (PGS), clinical curation (ClinVar/ACMG) & organ-specific aging clocks map lifelong disease risk.
- **Top Source Folders:** `variants` (227), `Medicine` (122), `GWAS` (82), `neuro` (24), `Ancestry` (16), `Ageing` (16), `Alzheimers` (11), `cOmics` (10)

## Inter-Concept Scientific Connections

### Upstream Inputs & Calibrations
- `← co-addressed with` **[Evolution, Selection & Ancestry](./bio_evolution_ancestry.md)** — Empirically coupled across 172 co-addressed papers and 160 cross-concept citations. (*172 co-addressed papers · 160 cross-citations*)
- `← manifests in` **[Brain, Neural Circuits & Behavior](./bio_neurobiology.md)** — Synaptic degeneration, circadian drift & polygenic brain risk drive late-life cognitive decline. (*126 co-addressed papers · 36 cross-citations*)
- `← co-addressed with` **[Chromatin, Enhancers & Splicing](./bio_gene_regulation.md)** — Empirically coupled across 100 co-addressed papers and 21 cross-concept citations. (*100 co-addressed papers · 21 cross-citations*)
- `← disentangles MR` **[Causal Inference & Counterfactuals](./ml_causal_inference.md)** — Genetic instruments separate causal risk drivers from age/lifestyle confounding in biobank cohorts. (*55 co-addressed papers · 37 cross-citations*)
- `← co-addressed with` **[Reproducible Pipelines & FAIR Data](./ml_data_engineering.md)** — Empirically coupled across 70 co-addressed papers and 22 cross-concept citations. (*70 co-addressed papers · 22 cross-citations*)
- `← co-addressed with` **[Genome Assembly & Variant Calling](./bio_genome_variation.md)** — Empirically coupled across 68 co-addressed papers and 23 cross-concept citations. (*68 co-addressed papers · 23 cross-citations*)
- `← co-addressed with` **[Missing Data, FDR & Calibration](./ml_stats_uncertainty.md)** — Empirically coupled across 67 co-addressed papers and 10 cross-concept citations. (*67 co-addressed papers · 10 cross-citations*)

### Downstream Applications & Effects
- `→ stratifies risk` **[Biomarkers, Risk & Drug Discovery ML](./ml_clinical_prediction.md)** — Polygenic scores and organ-aging clocks stratify population screening and clinical prognosis. (*54 co-addressed papers · 37 cross-citations*)

## Verbatim Evidence & Citations

> "Genome-wide association studies of individuals from an isolated population (data from the Finnish biobank study FinnGen) and consequent meta-analyses facilitate the identification of previously unknown coding variant associations for both rare and common diseases."
> — [FinnGen provides genetic insights from a well-phenotyped isolated population](https://doi.org/10.1038/s41586-022-05473-8) (Kurki, Mitja I. et al., 2023) · `OpenAlex Abstract` · local: `Medicine/genomics_omics/FinnGen provides genetic insights from a well-phenotyped isolated population _ Nature.html`

> "FinnGen provides genetic insights from a well-phenotyped isolated p"
> — [FinnGen provides genetic insights from a well-phenotyped isolated population](https://doi.org/10.1038/s41586-022-05473-8) (Mitja Kurki et al., 2023) · `Body text` · local: `Medicine/genomics_omics/FinnGen provides genetic insights from a well-phenotyped isolated population - PubMed.html`

> "The platform provides various methods to compute gene set enrichment, and the results are visualized in several interactive ways. This protocol provides a summary of the key features of Enrichr, which include using Enrichr programmatically and embedding an Enrichr button on any website."
> — [Enrichr](https://doi.org/10.1002/cpz1.90) (Edward Y. Chen, 2021) · `Abstract` · local: `network/Enrichr.html`

> "Abstract The National Institute on Aging and the Alzheimer's Association convened three separate work groups in 2011 and single work groups in 2012 and 2018 to create recommendations for the diagno..."
> — [Revised criteria for diagnosis and staging of Alzheimer's disease: Alzheimer's Association Workgroup](https://doi.org/10.1002/alz.13859) (Clifford R. Jack et al., 2024) · `OpenAlex Abstract` · local: `Alzheimers/Revised criteria for diagnosis and staging of Alzheimer's disease_ Alzheimer's Association Workgroup - Jack - Alzheimer's & Dementia - Wiley Online Library.html`

> "## Access AlphaMissense predictions: Predictions for human major transcripts and isoforms are provided [here](https://console.cloud.google.com/storage/browser/dm_alphamissense). You can use these files with the Ensembl VEP tool and [AlphaMissense plug-in](https://www.ensembl.org/info/docs/tools/vep/script/vep_plugins.html)."
> — [Accurate proteome-wide missense variant effect prediction with AlphaMissense](https://doi.org/10.1126/science.adg7492) (Jun Cheng et al., 2023) · `GitHub README` · local: `variants/variant_effect_prediction/Accurate proteome-wide missense variant effect prediction with AlphaMissense _ Science.html`

> "Genome-wide association studies (GWAS) test hundreds of thousands of genetic variants across many genomes to find those statistically associated with a specific trait or disease. This methodology has generated a myriad of robust associations for a range of traits and diseases, and the number of associated variants is expected to grow steadily as GWAS sample sizes increase."
> — [Genome-wide association studies](https://doi.org/10.1038/s43586-021-00056-9) (Uffelmann, Emil et al., 2021) · `OpenAlex Abstract` · local: `GWAS/polygenic_scores_screening/Genome-wide association studies _ Nature Reviews Methods Primers.html`

> "Here we provide a detailed summary of this initiative, including technical and biological validations, insights into proteomic disease signatures, and prediction modelling for various demographic and health indicators."
> — [Plasma proteomic associations with genetics and health in the UK Biobank](https://doi.org/10.1038/s41586-023-06592-6) (Sun, Benjamin B. et al., 2023) · `OpenAlex Abstract` · local: `Plasma/Plasma proteomic associations with genetics and health in the UK Biobank _ Nature.html`

> "We quantified the genetic sharing of 25 brain d..."
> — [Analysis of shared heritability in common disorders of the brain](https://doi.org/10.1126/science.aap8757) (Verneri Anttila et al., 2018) · `OpenAlex Abstract` · local: `neuro/Analysis of shared heritability in common disorders of the brain _ Science.html`

> "We demonstrate that this genome-wide constraint map improves the identification and interpretation of functional human genetic variation."
> — [A genomic mutational constraint map using variation in 76,156 human genomes](https://doi.org/10.1038/s41586-023-06045-0) (Chen, Siwei et al., 2023) · `OpenAlex Abstract` · local: `variants/gwas_population_genetics/A genomic mutational constraint map using variation in 76,156 human genomes _ Nature.html`

> "We integrated pQTL and genetic associations with diseases and other traits and found that 12% of 45,334 lead associations in the GWAS Catalog are with variants in high linkage disequilibrium with pQTL. We identified 938 genes encoding potential drug targets with variants that influence levels of possible biomarkers."
> — [Large-scale integration of the plasma proteome with genetics and disease](https://doi.org/10.1038/s41588-021-00978-w) (Ferkingstad, Egil et al., 2021) · `OpenAlex Abstract` · local: `proteogenomics/Large-scale integration of the plasma proteome with genetics and disease _ Nature Genetics.html`

## Top Grounded Literature & Code

| Year | Title | Citations | Verified Source / OA / Code | Local Path |
| :--- | :--- | ---: | :--- | :--- |
| 2023 | FinnGen provides genetic insights from a well-phenotyped isolated population | 5469 | [DOI](https://doi.org/10.1038/s41586-022-05473-8) · [code](https://github.com/hail-is/hail) | `Medicine/genomics_omics/FinnGen provides genetic insights from a well-phenotyped isolated population _ Nature.html` |
| 2023 | FinnGen provides genetic insights from a well-phenotyped isolated population | 5469 | [DOI](https://doi.org/10.1038/s41586-022-05473-8) | `Medicine/genomics_omics/FinnGen provides genetic insights from a well-phenotyped isolated population - PubMed.html` |
| 2021 | Enrichr | 3742 | [DOI](https://doi.org/10.1002/cpz1.90) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC8152575/) · [code](https://github.com/nybell/drugsets) | `network/Enrichr.html` |
| 2024 | Revised criteria for diagnosis and staging of Alzheimer's disease: Alzheimer's Associ | 3557 | [DOI](https://doi.org/10.1002/alz.13859) | `Alzheimers/Revised criteria for diagnosis and staging of Alzheimer's disease_ Alzheimer's Association Workgroup - Jack - Alzheimer's & Dementia - Wiley Online Library.html` |
| 2023 | Accurate proteome-wide missense variant effect prediction with AlphaMissense | 2585 | [DOI](https://doi.org/10.1126/science.adg7492) · [OA](https://www.science.org/history/c51c2d58-93ae-4963-a7e4-c0d7c3bc4342/science.adg7492.v1.pdf) · [code](https://github.com/deepmind/alphamissense) | `variants/variant_effect_prediction/Accurate proteome-wide missense variant effect prediction with AlphaMissense _ Science.html` |
| 2021 | Genome-wide association studies | 2466 | [DOI](https://doi.org/10.1038/s43586-021-00056-9) · [OA](https://www.nature.com/articles/s43586-021-00056-9.pdf) · [code](https://github.com/genetics-statistics/GEMMA) | `GWAS/polygenic_scores_screening/Genome-wide association studies _ Nature Reviews Methods Primers.html` |
| 2023 | Plasma proteomic associations with genetics and health in the UK Biobank | 2210 | [DOI](https://doi.org/10.1038/s41586-023-06592-6) · [OA](https://www.nature.com/articles/s41586-023-06592-6.pdf) | `Plasma/Plasma proteomic associations with genetics and health in the UK Biobank _ Nature.html` |
| 2018 | Analysis of shared heritability in common disorders of the brain | 2141 | [DOI](https://doi.org/10.1126/science.aap8757) · [OA](https://lirias.kuleuven.be/bitstream/20.500.12942/749409/2/Analysis%20of%20shared%20heritability%20in%20common%20disorders%20of%20the%20brain.pdf) | `neuro/Analysis of shared heritability in common disorders of the brain _ Science.html` |
| 2023 | A genomic mutational constraint map using variation in 76,156 human genomes | 2120 | [DOI](https://doi.org/10.1038/s41586-023-06045-0) · [OA](https://www.ncbi.nlm.nih.gov/pmc/articles/11629659) · [code](https://github.com/hail-is/hail) | `variants/gwas_population_genetics/A genomic mutational constraint map using variation in 76,156 human genomes _ Nature.html` |
| 2021 | Large-scale integration of the plasma proteome with genetics and disease | 1848 | [DOI](https://doi.org/10.1038/s41588-021-00978-w) · [code](https://github.com/lh3/bwa) | `proteogenomics/Large-scale integration of the plasma proteome with genetics and disease _ Nature Genetics.html` |
| 2014 | A polygenic burden of rare disruptive mutations in schizophrenia | 1562 | [DOI](https://doi.org/10.1038/nature12975) · [OA](https://eprints.whiterose.ac.uk/118432/1/nihms588038.pdf) | `Medicine/neuroscience/A polygenic burden of rare disruptive mutations in schizophrenia _ Nature.html` |
| 2023 | A foundation model for generalizable disease detection from retinal images | 1513 | [DOI](https://doi.org/10.1038/s41586-023-06555-x) · [OA](https://www.nature.com/articles/s41586-023-06555-x.pdf) · [code](https://github.com/rmaphoh/RETFound_MAE) | `Medicine/medical_imaging/A foundation model for generalizable disease detection from retinal images _ Nature.html` |
| 2024 | Genomic data in the All of Us Research Program | 1116 | [DOI](https://doi.org/10.1038/s41586-023-06957-x) · [OA](https://www.nature.com/articles/s41586-023-06957-x.pdf) · [code](https://github.com/broadinstitute/gatk) | `Ancestry/Genomic data in the All of Us Research Program _ Nature.html` |
| 2021 | Exome sequencing and analysis of 454,787 UK Biobank participants | 999 | [DOI](https://doi.org/10.1038/s41586-021-04103-z) · [OA](https://www.nature.com/articles/s41586-021-04103-z.pdf) | `GWAS/disease_biobanks_drug_genetics/Exome sequencing and analysis of 454,787 UK Biobank participants _ Nature.html` |
| 2022 | A saturated map of common genetic variants associated with human height | 977 | [DOI](https://doi.org/10.1038/s41586-022-05275-y) · [OA](https://www.nature.com/articles/s41586-022-05275-y.pdf) · [code](https://github.com/loic-yengo/ScriptsForYengo2022_HeightGWAS) | `variants/gwas_population_genetics/A saturated map of common genetic variants associated with human height _ Nature.html` |
