# Cancer Evolution & Drug Resistance

- **Pillar & Stage:** Basics of Biology · **5. Disease & Medicine** (`idea`) · **Grounded Works:** **341**
- **Core Question:** Why do living systems fail in cancer, infection & aging?
- **What It Addresses:** Tumors evolve through somatic driver acquisition, chromosomal instability & non-genetic cell plasticity that drive relapse under therapy.
- **First-Principles Mechanism:** Multi-cancer clonal reconstruction (TCGA/PCAWG), mutational signatures, ferroptosis/TCA vulnerabilities & combination therapy expose collateral tumor sensitivities.
- **Top Source Folders:** `variants` (93), `Medicine` (54), `Oncology` (45), `proteogenomics` (17), `cOmics` (16), `Myeloma` (14), `singleCell` (10), `Spatial` (10)

## Inter-Concept Scientific Connections

### Upstream Inputs & Calibrations
- `← co-addressed with` **[Chromatin, Enhancers & Splicing](./bio_gene_regulation.md)** — Empirically coupled across 91 co-addressed papers and 16 cross-concept citations. (*91 co-addressed papers · 16 cross-citations*)
- `← escapes into` **[Cell Identity, Lineage & Plasticity](./bio_cell_states.md)** — Loss of lineage constraints and cell-state plasticity drive malignant tumor progression. (*56 co-addressed papers · 35 cross-citations*)
- `← detects clones` **[Genome Assembly & Variant Calling](./bio_genome_variation.md)** — High-sensitivity somatic calling tracks subclonal cancer drivers and mosaicism. (*28 co-addressed papers · 23 cross-citations*)
- `← rewires` **[Metabolism & Microbiome Ecology](./bio_metabolism_microbiome.md)** — TCA-cycle shifts and lipid ferroptosis pathways mediate metabolic tumor resistance. (*11 co-addressed papers · 3 cross-citations*)

### Downstream Applications & Effects
- `→ guides targets` **[Biomarkers, Risk & Drug Discovery ML](./ml_clinical_prediction.md)** — Clonal evolution and collateral resistance expose biomarkers and synthetic-lethal drug targets. (*48 co-addressed papers · 30 cross-citations*)

## Verbatim Evidence & Citations

> "The cBio Cancer Genomics Portal (http://cbioportal.org) is an open-access resource for interactive exploration of multidimensional cancer"
> — [The cBio Cancer Genomics Portal: An Open Platform for Exploring Multidimensional Cancer Genomics Data](https://doi.org/10.1158/2159-8290.CD-12-0095) (Cerami, Ethan et al., 2012) · `OpenAlex Abstract` · local: `Medicine/oncology_immunology/The cBio Cancer Genomics Portal_ An Open Platform for Exploring Multidimensional Cancer Genomics Data _ Cancer Discovery _ American Association for Cancer Research.html`

> "Over the past decade, comprehensive sequencing efforts have revealed the genomic landscapes of common forms of human cancer. For most cancer types, this landscape consists of a small number of “mou..."
> — [Cancer Genome Landscapes](https://doi.org/10.1126/science.1235122) (Bert Vogelstein et al., 2013) · `OpenAlex Abstract` · local: `variants/cancer_somatic_variants/Cancer Genome Landscapes _ Science.html`

> "Over the past decade, comprehensive sequencing efforts have revealed the genomic landscapes of common forms of human cancer. For most cancer types, this landscape consists of a small number of “mou..."
> — [Cancer Genome Landscapes](https://doi.org/10.1126/science.1235122) (Bert Vogelstein et al., 2013) · `OpenAlex Abstract` · local: `Medicine/oncology_immunology/Cancer Genome Landscapes _ Science.html`

> "To explore the distinct genotypic and phenotypic states of melanoma tumors, we applied single-cell RNA sequencing (RNA-seq) to 4645 single cells isolated from 19 patients, profiling malignant, immu..."
> — [Dissecting the multicellular ecosystem of metastatic melanoma by single-cell RNA-seq](https://doi.org/10.1126/science.aad0501) (Itay Tirosh et al., 2016) · `OpenAlex Abstract` · local: `singleCell/Dissecting the multicellular ecosystem of metastatic melanoma by single-cell RNA-seq.html`

> "Diverse genetic, epigenetic, and developmental programs drive glioblastoma, an incurable and poorly understood tumor, but their precise characterizati…"
> — [An Integrative Model of Cellular States, Plasticity, and Genetics for Glioblastoma](https://doi.org/10.1016/j.cell.2019.06.024) (Cyril Neftel et al., 2019) · `OpenAlex Abstract` · local: `Oncology/cancer_biology_epigenetics_metabolism/An Integrative Model of Cellular States, Plasticity, and Genetics for Glioblastoma - ScienceDirect.html`

> "We performed molecular clustering using data on chromosome-arm-level aneuploidy, DNA hypermethylation, mRNA, and miRNA expression levels and reverse-phase protein arrays, of which all, except for aneuploidy, revealed clustering primarily organized by histology, tissue type, or anatomic origin."
> — [Cell-of-Origin Patterns Dominate the Molecular Classification of 10,000 Tumors from 33 Types of Cancer](https://doi.org/10.1016/j.cell.2018.03.022) (Katherine A. Hoadley et al., 2018) · `OpenAlex Abstract` · local: `variants/cancer_somatic_variants/Cell-of-Origin Patterns Dominate the Molecular Classification of 10,000 Tumors from 33 Types of Cancer_ Cell.html`

> "We performed molecular clustering using data on chromosome-arm-level aneuploidy, DNA hypermethylation, mRNA, and miRNA expression levels and reverse-phase protein arrays, of which all, except for aneuploidy, revealed clustering primarily organized by histology, tissue type, or anatomic origin."
> — [Cell-of-Origin Patterns Dominate the Molecular Classification of 10,000 Tumors from 33 Types of Cancer](https://doi.org/10.1016/j.cell.2018.03.022) (Katherine A. Hoadley et al., 2018) · `OpenAlex Abstract` · local: `cOmics/Cell-of-Origin Patterns Dominate the Molecular Classification of 10,000 Tumors from 33 Types of Cancer_ Cell.html`

> "These results suggest a mechanistic link between SDH mutations and HIF-1α induction, providing an explanation for the highly vascular tumors that develop in the absence of VHL mutations.Previous article in issueNext article in issueSignificanceSuccinate dehydrogenase (SDH) is a mitochondrial TCA cycle enzyme and a tumor suppressor."
> — [Succinate links TCA cycle dysfunction to oncogenesis by inhibiting HIF-α prolyl hydroxylase](https://doi.org/10.1016/j.ccr.2004.11.022) (Mary A. Selak et al., 2005) · `Body text` · local: `Oncology/cancer_biology_epigenetics_metabolism/Succinate links TCA cycle dysfunction to oncogenesis by inhibiting HIF-α prolyl hydroxylase - ScienceDirect.html`

> "High-content phenotypic screens such as Perturb-seq (CRISPR-based screens with single-cell RNA-sequencing readouts) enable massively parallel functional genomic mapping but, to date, have been used at limited scales. Here, we perform genome-scale Perturb-seq targeting all expressed genes with CRISPR interference (CRISPRi) across >2.5 million human cells."
> — [Mapping information-rich genotype-phenotype landscapes with genome-scale Perturb-seq](https://doi.org/10.1016/j.cell.2022.05.013) (Joseph M. Replogle et al., 2022) · `OpenAlex Abstract` · local: `variants/functional_genomics_rna_splicing/Mapping information-rich genotype-phenotype landscapes with genome-scale Perturb-seq_ Cell.html`

> "Overall, CHIEF outperformed the state-of-the-art deep learning methods by up to 36.1%, showing its ability to address domain shifts observed in samples from diverse populations and processed by different slide preparation methods. CHIEF provides a generalizable foundation for efficient digital pathology evaluation for patients with cancer."
> — [A pathology foundation model for cancer diagnosis and prognosis prediction](https://doi.org/10.1038/s41586-024-07894-z) (Wang, Xiyue et al., 2024) · `OpenAlex Abstract` · local: `Medicine/medical_imaging/A pathology foundation model for cancer diagnosis and prognosis prediction _ Nature.html`

## Top Grounded Literature & Code

| Year | Title | Citations | Verified Source / OA / Code | Local Path |
| :--- | :--- | ---: | :--- | :--- |
| 2012 | The cBio Cancer Genomics Portal: An Open Platform for Exploring Multidimensional Canc | 19084 | [DOI](https://doi.org/10.1158/2159-8290.CD-12-0095) · [OA](https://www.ncbi.nlm.nih.gov/pmc/articles/3956037) | `Medicine/oncology_immunology/The cBio Cancer Genomics Portal_ An Open Platform for Exploring Multidimensional Cancer Genomics Data _ Cancer Discovery _ American Association for Cancer Research.html` |
| 2013 | Cancer Genome Landscapes | 9105 | [DOI](https://doi.org/10.1126/science.1235122) · [OA](http://europepmc.org/articles/PMC3749880) | `variants/cancer_somatic_variants/Cancer Genome Landscapes _ Science.html` |
| 2013 | Cancer Genome Landscapes | 9105 | [DOI](https://doi.org/10.1126/science.1235122) · [OA](http://europepmc.org/articles/PMC3749880) | `Medicine/oncology_immunology/Cancer Genome Landscapes _ Science.html` |
| 2016 | Dissecting the multicellular ecosystem of metastatic melanoma by single-cell RNA-seq | 5146 | [DOI](https://doi.org/10.1126/science.aad0501) · [OA](https://science.sciencemag.org/content/sci/352/6282/189.full.pdf) | `singleCell/Dissecting the multicellular ecosystem of metastatic melanoma by single-cell RNA-seq.html` |
| 2019 | An Integrative Model of Cellular States, Plasticity, and Genetics for Glioblastoma | 3005 | [DOI](https://doi.org/10.1016/j.cell.2019.06.024) · [OA](https://www.cell.com/article/S0092867419306877/pdf) | `Oncology/cancer_biology_epigenetics_metabolism/An Integrative Model of Cellular States, Plasticity, and Genetics for Glioblastoma - ScienceDirect.html` |
| 2018 | Cell-of-Origin Patterns Dominate the Molecular Classification of 10,000 Tumors from 3 | 2938 | [DOI](https://doi.org/10.1016/j.cell.2018.03.022) · [OA](https://www.cell.com/article/S0092867418303027/pdf) · [code](https://bioconductor.org/packages/ConsensusClusterPlus.html) | `variants/cancer_somatic_variants/Cell-of-Origin Patterns Dominate the Molecular Classification of 10,000 Tumors from 33 Types of Cancer_ Cell.html` |
| 2018 | Cell-of-Origin Patterns Dominate the Molecular Classification of 10,000 Tumors from 3 | 2938 | [DOI](https://doi.org/10.1016/j.cell.2018.03.022) · [OA](https://www.cell.com/article/S0092867418303027/pdf) · [code](https://bioconductor.org/packages/ConsensusClusterPlus/) | `cOmics/Cell-of-Origin Patterns Dominate the Molecular Classification of 10,000 Tumors from 33 Types of Cancer_ Cell.html` |
| 2005 | Succinate links TCA cycle dysfunction to oncogenesis by inhibiting HIF-α prolyl hydro | 2405 | [DOI](https://doi.org/10.1016/j.ccr.2004.11.022) · [OA](https://www.cell.com/article/S153561080400368X/pdf) | `Oncology/cancer_biology_epigenetics_metabolism/Succinate links TCA cycle dysfunction to oncogenesis by inhibiting HIF-α prolyl hydroxylase - ScienceDirect.html` |
| 2022 | Mapping information-rich genotype-phenotype landscapes with genome-scale Perturb-seq | 1029 | [DOI](https://doi.org/10.1016/j.cell.2022.05.013) · [code](https://github.com/josephreplogle/guide_calling) | `variants/functional_genomics_rna_splicing/Mapping information-rich genotype-phenotype landscapes with genome-scale Perturb-seq_ Cell.html` |
| 2024 | A pathology foundation model for cancer diagnosis and prognosis prediction | 896 | [DOI](https://doi.org/10.1038/s41586-024-07894-z) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC12186853/pdf/nihms-2083991.pdf) · [code](https://github.com/CSU-BME/pathology_SSL) | `Medicine/medical_imaging/A pathology foundation model for cancer diagnosis and prognosis prediction _ Nature.html` |
| 2022 | Pan-cancer integrative histology-genomic analysis via multimodal deep learning | 883 | [DOI](https://doi.org/10.1016/j.ccell.2022.07.004) · [OA](https://www.cell.com/article/S1535610822003178/pdf) · [code](https://github.com/mahmoodlab/PORPOISE) | `variants/cancer_somatic_variants/Pan-cancer integrative histology-genomic analysis via multimodal deep learning - ScienceDirect.html` |
| 2022 | Pan-cancer integrative histology-genomic analysis via multimodal deep learning | 883 | [DOI](https://doi.org/10.1016/j.ccell.2022.07.004) · [OA](https://www.cell.com/article/S1535610822003178/pdf) · [code](https://github.com/mahmoodlab/PORPOISE) | `Medicine/oncology_immunology/Pan-cancer integrative histology-genomic analysis via multimodal deep learning - ScienceDirect.html` |
| 2022 | Regulation and function of the mammalian tricarboxylic acid cycle | 665 | [DOI](https://doi.org/10.1016/j.jbc.2022.102838) | `network/Regulation and function of the mammalian tricarboxylic acid cycle - Journal of Biological Chemistry.html` |
| 2021 | Somatic mutation landscapes at single-molecule resolution | 587 | [DOI](https://doi.org/10.1038/s41586-021-03477-4) · [OA](https://eprints.whiterose.ac.uk/id/eprint/188385/1/389114_1_art_file_3598574_qnyw7x_convrt.pdf) | `variants/cancer_somatic_variants/Somatic mutation landscapes at single-molecule resolution _ Nature.html` |
| 2022 | Signatures of copy number alterations in human cancer | 572 | [DOI](https://doi.org/10.1038/s41586-022-04738-6) · [OA](https://www.nature.com/articles/s41586-022-04738-6.pdf) · [code](https://github.com/VanLoo-lab/ascat) | `Medicine/oncology_immunology/Signatures of copy number alterations in human cancer _ Nature.html` |
