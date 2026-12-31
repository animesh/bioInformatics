# GWAS & Polygenic Score Catalogs (GWAS Catalog / PGS Catalog)

- **Pillar & Stage:** Basics of Biology · **5. Disease & Medicine** (`dataset`) · **Grounded Works:** **15**
- **Core Question:** Why do living systems fail in cancer, infection & aging?
- **What It Addresses:** Benchmark & reference resource anchoring 'Complex Traits, Rare Disease & Aging'.
- **First-Principles Mechanism:** Canonical benchmark/atlas referenced by 15 works, anchored to 'Complex Traits, Rare Disease & Aging'.
- **Top Source Folders:** `variants` (7), `GWAS` (3), `proteogenomics` (2), `network` (1), `cOmics` (1), `Copilot` (1)

## Verbatim Evidence & Citations

> "The platform provides various methods to compute gene set enrichment, and the results are visualized in several interactive ways. This protocol provides a summary of the key features of Enrichr, which include using Enrichr programmatically and embedding an Enrichr button on any website."
> — [Enrichr](https://doi.org/10.1002/cpz1.90) (Edward Y. Chen, 2021) · `Abstract` · local: `network/Enrichr.html`

> "We integrated pQTL and genetic associations with diseases and other traits and found that 12% of 45,334 lead associations in the GWAS Catalog are with variants in high linkage disequilibrium with pQTL. We identified 938 genes encoding potential drug targets with variants that influence levels of possible biomarkers."
> — [Large-scale integration of the plasma proteome with genetics and disease](https://doi.org/10.1038/s41588-021-00978-w) (Ferkingstad, Egil et al., 2021) · `OpenAlex Abstract` · local: `proteogenomics/Large-scale integration of the plasma proteome with genetics and disease _ Nature Genetics.html`

> "We present the Polygenic Score (PGS) Catalog ( https://www.PGSCatalog.org ), an open resource of published scores (including variants, alleles and weights) and consistently curated metadata required for reproducibility and independent applications."
> — [The Polygenic Score Catalog as an open database for reproducibility and systematic evaluation](https://doi.org/10.1038/s41588-021-00783-5) (Samuel A. Lambert et al., 2021) · `OpenAlex Abstract` · local: `GWAS/polygenic_scores_screening/The Polygenic Score Catalog as an open database for reproducibility and systematic evaluation _ Nature Genetics.html`

> "Here, in a collaboration between the Clinical Genome Resource (ClinGen) Complex Disease Working Group and the Polygenic Score (PGS) Catalog, we present the Polygenic Risk Score Reporting Standards (PRS-RS), in which we update the Genetic Risk Prediction Studies (GRIPS) Statement to reflect the present state of the field."
> — [Improving reporting standards for polygenic scores in risk prediction studies](https://doi.org/10.1038/s41586-021-03243-6) (Hannah Wand et al., 2021) · `OpenAlex Abstract` · local: `GWAS/polygenic_scores_screening/Improving reporting standards for polygenic scores in risk prediction studies _ Nature.html`

> "Our findings demonstrate the value of integrating complementary proteomic technologies with genomics even at moderate scale to identify new mediators of metabolic diseases with the potential for therapeutic interventions."
> — [Proteogenomic links to human metabolic diseases](https://doi.org/10.1038/s42255-023-00753-7) (Koprulu, Mine et al., 2023) · `OpenAlex Abstract` · local: `proteogenomics/Proteogenomic links to human metabolic diseases _ Nature Metabolism.html`

> "The post-GWAS analysis allowed us to identify causal genetic variants in phenotypes at the SNP, locus, and gene levels, as well as genetic overlap with brain health-related traits. We further generalized our GWAS in Adolescent Brain Cognitive Development (ABCD) cohort."
> — [The genetic architecture of human amygdala volumes and their overlap with common brain disorders](https://doi.org/10.1038/s41398-023-02387-5) (Ou, Ya-Nan et al., 2023) · `OpenAlex Abstract` · local: `GWAS/polygenic_scores_screening/The genetic architecture of human amygdala volumes and their overlap with common brain disorders _ Translational Psychiatry.html`

> "The objective of this study was to identify critical pathways associated with allergic constitution."
> — [Molecular characterization of allergic constitution based... : Medicine](https://doi.org/10.1097/MD.0000000000036892) (Pengcheng Sun et al., 2024) · `OpenAlex Abstract` · local: `cOmics/Medicine.html`

> "- Release v0.5.0 — Validation & Benchmark Infrastructure · ClawBio/ClawBio"
> — [Release v0.5.0 — Validation & Benchmark Infrastructure · ClawBio/ClawBio](https://github.com/ClawBio/ClawBio/releases/tag/v0.5.0) · `Abstract` · local: `Copilot/Release v0.5.0 — Validation & Benchmark Infrastructure · ClawBio_ClawBio.html`

> "This new format specification has been created by the developers of the most widely used variant annotation programs (SnpEff, ANNOVAR and ENSEMBL's VEP) and attempts to: provide a common framework for variant annotation, make pipeline development easier, facilitate benchmarking, and improve some known problems in variant annotations."
> — **SnpEff** · `Summary` · local: `variants/SnpEff/html/SnpEff_manual.html`

> "For older version of this page, see: Manual page for SnpSift version 4.0 Once your genomic variants have been annotated, you need to filter them out in order to find the "interesting / relevant variants". Given the large data files, this is not a trivial task (e.g."
> — **SnpSift** · `Summary` · local: `variants/SnpEff/html/SnpSift.version_4_1.html`

## Top Grounded Literature & Code

| Year | Title | Citations | Verified Source / OA / Code | Local Path |
| :--- | :--- | ---: | :--- | :--- |
| 2021 | Enrichr | 3742 | [DOI](https://doi.org/10.1002/cpz1.90) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC8152575/) · [code](https://github.com/nybell/drugsets) | `network/Enrichr.html` |
| 2021 | Large-scale integration of the plasma proteome with genetics and disease | 1848 | [DOI](https://doi.org/10.1038/s41588-021-00978-w) · [code](https://github.com/lh3/bwa) | `proteogenomics/Large-scale integration of the plasma proteome with genetics and disease _ Nature Genetics.html` |
| 2021 | The Polygenic Score Catalog as an open database for reproducibility and systematic ev | 763 | [DOI](https://doi.org/10.1038/s41588-021-00783-5) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC11165303/) | `GWAS/polygenic_scores_screening/The Polygenic Score Catalog as an open database for reproducibility and systematic evaluation _ Nature Genetics.html` |
| 2021 | Improving reporting standards for polygenic scores in risk prediction studies | 506 | [DOI](https://doi.org/10.1038/s41586-021-03243-6) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC8609771/) | `GWAS/polygenic_scores_screening/Improving reporting standards for polygenic scores in risk prediction studies _ Nature.html` |
| 2023 | Proteogenomic links to human metabolic diseases | 70 | [DOI](https://doi.org/10.1038/s42255-023-00753-7) · [code](https://github.com/MRC-Epid/pGWAS_Olink_EPIC) | `proteogenomics/Proteogenomic links to human metabolic diseases _ Nature Metabolism.html` |
| 2023 | The genetic architecture of human amygdala volumes and their overlap with common brai | 13 | [DOI](https://doi.org/10.1038/s41398-023-02387-5) · [OA](https://www.nature.com/articles/s41398-023-02387-5.pdf) · [code](https://github.com/precimed/mostest) | `GWAS/polygenic_scores_screening/The genetic architecture of human amygdala volumes and their overlap with common brain disorders _ Translational Psychiatry.html` |
| 2024 | Molecular characterization of allergic constitution based... : Medicine | 6 | [DOI](https://doi.org/10.1097/MD.0000000000036892) · [OA](https://doi.org/10.1097/md.0000000000036892) · [code](https://cran.r-project.org/package=msigdbr) | `cOmics/Medicine.html` |
| - | Release v0.5.0 — Validation & Benchmark Infrastructure · ClawBio/ClawBio | 0 | [source](https://github.com/ClawBio/ClawBio/releases/tag/v0.5.0) · [code](https://github.com/ClawBio/ClawBio) | `Copilot/Release v0.5.0 — Validation & Benchmark Infrastructure · ClawBio_ClawBio.html` |
| - | SnpEff | 0 | - | `variants/SnpEff/html/SnpEff_manual.html` |
| - | SnpSift | 0 | - | `variants/SnpEff/html/SnpSift.version_4_1.html` |
| - | SnpEff | 0 | - | `variants/SnpEff/html/features.html` |
| - | SnpEff | 0 | - | `variants/SnpEff/html/SnpEff_manual.4_1.html` |
| - | SnpEff | 0 | - | `variants/SnpEff/html/SnpEff_manual.version_4_0.html` |
| - | SnpSift | 0 | - | `variants/SnpEff/html/SnpSift.html` |
| - | SnpSift | 0 | - | `variants/SnpEff/html/SnpSift.version_4_0.html` |
