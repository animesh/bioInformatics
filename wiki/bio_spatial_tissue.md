# Spatial Tissue Architecture

- **Pillar & Stage:** Basics of Biology · **4. Cells & Organs** (`idea`) · **Grounded Works:** **260**
- **Core Question:** How do molecules organize into cells, tissues & brains?
- **What It Addresses:** Tissue dissociation erases morphological context, morphogen gradients & physical cell-cell niches that govern organ physiology and tumor immunity.
- **First-Principles Mechanism:** Spatial transcriptomics (Visium/Xenium), cell2location deconvolution, multiplexed protein imaging & instance segmentation (CellSAM/SubCell) map molecular states in situ.
- **Top Source Folders:** `Spatial` (87), `singleCell` (25), `Pathology` (20), `Oncology` (17), `Medicine` (16), `cOmics` (13), `ImageQuant` (12), `neuro` (7)

## Inter-Concept Scientific Connections

### Upstream Inputs & Calibrations
- `← assembles into` **[Cell Identity, Lineage & Plasticity](./bio_cell_states.md)** — Individual cell states self-organize into structured multicellular tissue microenvironments. (*121 co-addressed papers · 105 cross-citations*)
- `← segments histology` **[Medical Vision & OOD Generalization](./ml_medical_vision.md)** — Cell/tissue vision foundation models turn stained pathology slides into quantitative spatial phenotypes. (*6 co-addressed papers · 6 cross-citations*)

### Downstream Applications & Effects
- `→ shapes` **[Immunity, Pathogens & Host Defense](./bio_immunity_pathogens.md)** — Tissue niches and immune exclusion barriers dictate checkpoint efficacy and pathogen clearance. (*16 co-addressed papers · 6 cross-citations*)

## Verbatim Evidence & Citations

> "To explore the distinct genotypic and phenotypic states of melanoma tumors, we applied single-cell RNA sequencing (RNA-seq) to 4645 single cells isolated from 19 patients, profiling malignant, immu..."
> — [Dissecting the multicellular ecosystem of metastatic melanoma by single-cell RNA-seq](https://doi.org/10.1126/science.aad0501) (Itay Tirosh et al., 2016) · `OpenAlex Abstract` · local: `singleCell/Dissecting the multicellular ecosystem of metastatic melanoma by single-cell RNA-seq.html`

> "We present ilastik, an easy-to-use interactive tool that brings machine-learning-based (bio)image analysis to end users without substantial computational expertise. It contains pre-defined workflows for image segmentation, object classification, counting and tracking."
> — [ilastik: interactive machine learning for (bio)image analysis](https://doi.org/10.1038/s41592-019-0582-9) (Stuart Berg et al., 2019) · `OpenAlex Abstract` · local: `Medicine/medical_imaging/ilastik_ interactive machine learning for (bio)image analysis - PubMed.html`

> "Diverse genetic, epigenetic, and developmental programs drive glioblastoma, an incurable and poorly understood tumor, but their precise characterizati…"
> — [An Integrative Model of Cellular States, Plasticity, and Genetics for Glioblastoma](https://doi.org/10.1016/j.cell.2019.06.024) (Cyril Neftel et al., 2019) · `OpenAlex Abstract` · local: `Oncology/cancer_biology_epigenetics_metabolism/An Integrative Model of Cellular States, Plasticity, and Genetics for Glioblastoma - ScienceDirect.html`

> "Cell2location accounts for technical sources of variation and borrows statistical strength across locations, thereby enabling the integration of single-cell and spatial transcriptomics with higher sensitivity and resolution than existing tools. We assessed cell2location in three different tissues and show improved mapping of fine-grained cell types."
> — [Cell2location maps fine-grained cell types in spatial transcriptomics](https://doi.org/10.1038/s41587-021-01139-4) (Kleshchevnikov, Vitalii et al., 2022) · `OpenAlex Abstract` · local: `Spatial/Cell2location maps fine-grained cell types in spatial transcriptomics _ Nature Biotechnology.html`

> "In this Review, we highlight advances in the fast-developing field of single-cell and spatial multi-omics technologies (also known as multimodal omics approaches), and the computational strategies needed to integrate information across these molecular layers. We demonstrate their impact on fundamental cell biology and translational research, discuss current challenges and provide an outlook to the future."
> — [Methods and applications for single-cell and spatial multi-omics](https://doi.org/10.1038/s41576-023-00580-2) (Vandereyken, Katy et al., 2023) · `OpenAlex Abstract` · local: `singleCell/Methods and applications for single-cell and spatial multi-omics _ Nature Reviews Genetics.html`

> "Spatial omics has been widely heralded as the new frontier in life sciences. This term encompasses a wide range of techniques that promise to transform many areas of biology and eventually revoluti..."
> — [The dawn of spatial omics](https://doi.org/10.1126/science.abq4964) (Dario Bressan et al., 2023) · `OpenAlex Abstract` · local: `Spatial/The dawn of spatial omics _ Science.html`

> "Despite the availabilty of imaging-based and mass-spectrometry-based methods for spatial proteomics, a key challenge remains connecting images with single-cell-resolution protein abundance measurements."
> — [Deep Visual Proteomics defines single-cell identity and heterogeneity](https://doi.org/10.1038/s41587-022-01302-5) (Mund, Andreas et al., 2022) · `OpenAlex Abstract` · local: `proteomics/Deep Visual Proteomics defines single-cell identity and heterogeneity _ Nature Biotechnology.html`

> "Our work provides a framework for studying how cancer cell states interact with the tumor microenvironment to form organized systems capable of immune evasion, drug resistance and metastasis. Pan-cancer single-cell and spatial transcriptomic profiling identifies recurrent gene modules that underlie a continuum of cancer cell states."
> — [Cancer cell states recur across tumor types and form specific interactions with the tumor microenvironment](https://doi.org/10.1038/s41588-022-01141-9) (Barkley, Dalia et al., 2022) · `OpenAlex Abstract` · local: `Oncology/cancer_genomics_evolution_atlases/Cancer cell states recur across tumor types and form specific interactions with the tumor microenvironment _ Nature Genetics.html`

> "Multicellularity is characterized by cooperation among cells for the development, maintenance and reproduction of the multicellular organism."
> — [Cancer across the tree of life: cooperation and cheating in multicellularity](https://doi.org/10.1098/rstb.2014.0219) (Aktipis, C. Athena et al., 2015) · `OpenAlex Abstract` · local: `Oncology/cancer_biology_epigenetics_metabolism/Cancer across the tree of life_ cooperation and cheating in multicellularity _ Philosophical Transactions of the Royal Society B _ The Royal Society.html`

> "Newly developed techniques that enable highly multiplexed, nanoscale, and subcellular analysis of such systems are required. Although much progress has been made on methods for multiplexed RNA imaging, these methods have been limited in their spatial precision, especially in the context of three-dimensional systems such as tissues."
> — [Expansion sequencing: Spatially precise in situ transcriptomics in intact biological systems](https://doi.org/10.1126/science.aax2656) (Shahar Alon et al., 2021) · `OpenAlex Abstract` · local: `microbiome/Expansion sequencing_ Spatially precise in situ transcriptomics in intact biological systems _ Science.html`

## Top Grounded Literature & Code

| Year | Title | Citations | Verified Source / OA / Code | Local Path |
| :--- | :--- | ---: | :--- | :--- |
| 2016 | Dissecting the multicellular ecosystem of metastatic melanoma by single-cell RNA-seq | 5146 | [DOI](https://doi.org/10.1126/science.aad0501) · [OA](https://science.sciencemag.org/content/sci/352/6282/189.full.pdf) | `singleCell/Dissecting the multicellular ecosystem of metastatic melanoma by single-cell RNA-seq.html` |
| 2019 | ilastik: interactive machine learning for (bio)image analysis | 3808 | [DOI](https://doi.org/10.1038/s41592-019-0582-9) · [OA](http://archiv.ub.uni-heidelberg.de/volltextserver/28283/7/Berg_ilastik_2020.pdf) | `Medicine/medical_imaging/ilastik_ interactive machine learning for (bio)image analysis - PubMed.html` |
| 2019 | An Integrative Model of Cellular States, Plasticity, and Genetics for Glioblastoma | 3005 | [DOI](https://doi.org/10.1016/j.cell.2019.06.024) · [OA](https://www.cell.com/article/S0092867419306877/pdf) | `Oncology/cancer_biology_epigenetics_metabolism/An Integrative Model of Cellular States, Plasticity, and Genetics for Glioblastoma - ScienceDirect.html` |
| 2022 | Cell2location maps fine-grained cell types in spatial transcriptomics | 1507 | [DOI](https://doi.org/10.1038/s41587-021-01139-4) · [OA](https://www.biorxiv.org/content/biorxiv/early/2020/11/17/2020.11.15.378125.full.pdf) · [code](https://github.com/dmcable/RCTD) | `Spatial/Cell2location maps fine-grained cell types in spatial transcriptomics _ Nature Biotechnology.html` |
| 2023 | Methods and applications for single-cell and spatial multi-omics | 1449 | [DOI](https://doi.org/10.1038/s41576-023-00580-2) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC9979144/pdf/41576_2023_Article_580.pdf) | `singleCell/Methods and applications for single-cell and spatial multi-omics _ Nature Reviews Genetics.html` |
| 2023 | The dawn of spatial omics | 704 | [DOI](https://doi.org/10.1126/science.abq4964) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC7614974/pdf/EMS184735.pdf) | `Spatial/The dawn of spatial omics _ Science.html` |
| 2022 | Deep Visual Proteomics defines single-cell identity and heterogeneity | 645 | [DOI](https://doi.org/10.1038/s41587-022-01302-5) · [OA](https://www.nature.com/articles/s41587-022-01302-5.pdf) | `proteomics/Deep Visual Proteomics defines single-cell identity and heterogeneity _ Nature Biotechnology.html` |
| 2022 | Cancer cell states recur across tumor types and form specific interactions with the t | 564 | [DOI](https://doi.org/10.1038/s41588-022-01141-9) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC9886402/) | `Oncology/cancer_genomics_evolution_atlases/Cancer cell states recur across tumor types and form specific interactions with the tumor microenvironment _ Nature Genetics.html` |
| 2015 | Cancer across the tree of life: cooperation and cheating in multicellularity | 520 | [DOI](https://doi.org/10.1098/rstb.2014.0219) | `Oncology/cancer_biology_epigenetics_metabolism/Cancer across the tree of life_ cooperation and cheating in multicellularity _ Philosophical Transactions of the Royal Society B _ The Royal Society.html` |
| 2021 | Expansion sequencing: Spatially precise in situ transcriptomics in intact biological  | 454 | [DOI](https://doi.org/10.1126/science.aax2656) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC7900882/) | `microbiome/Expansion sequencing_ Spatially precise in situ transcriptomics in intact biological systems _ Science.html` |
| 2023 | The neuroscience of cancer | 436 | [DOI](https://doi.org/10.1038/s41586-023-05968-y) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC11146751/pdf/nihms-1964420.pdf) | `neuro/The neuroscience of cancer _ Nature.html` |
| 2025 | Mass-spectrometry-based proteomics: from single cells to clinical applications | 432 | [DOI](https://doi.org/10.1038/s41586-025-08584-0) | `Medicine/genomics_omics/Mass-spectrometry-based proteomics_ from single cells to clinical applications _ Nature.html` |
| 2025 | Mass-spectrometry-based proteomics: from single cells to clinical applications | 432 | [DOI](https://doi.org/10.1038/s41586-025-08584-0) | `singleCell/Mass-spectrometry-based proteomics_ from single cells to clinical applications _ Nature.html` |
| 2025 | Mass-spectrometry-based proteomics: from single cells to clinical applications | 432 | [DOI](https://doi.org/10.1038/s41586-025-08584-0) | `Biomarker/Mass-spectrometry-based proteomics_ from single cells to clinical applications _ Nature.html` |
| 2022 | LABKIT: Labeling and Segmentation Toolkit for Big Image Data | 417 | [DOI](https://doi.org/10.3389/fcomp.2022.777728) · [OA](https://www.frontiersin.org/articles/10.3389/fcomp.2022.777728/pdf) · [code](https://github.com/juglab/labkit-command-line) | `ImageQuant/Frontiers _ LABKIT_ Labeling and Segmentation Toolkit for Big Image Data _ Computer Science.html` |
