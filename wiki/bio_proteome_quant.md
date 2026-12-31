# Proteome & Translation Dynamics

- **Pillar & Stage:** Basics of Biology · **3. Proteins & Chemistry** (`idea`) · **Grounded Works:** **813**
- **Core Question:** How do proteins, PTMs & metabolites execute biochemistry?
- **What It Addresses:** mRNA abundance correlates imperfectly with active protein abundance due to translation efficiency, turnover & splice/variant peptides missed by standard search.
- **First-Principles Mechanism:** Data-independent mass spectrometry (DIA-NN/MaxLFQ/diaPASEF), ribosome profiling & customized proteogenomic libraries (PEFF/vcf2prot) quantify functional proteomes.
- **Top Source Folders:** `DIA` (224), `MZ1` (111), `proteomics` (73), `metabolomics` (39), `variants` (32), `PTM` (32), `singleCell` (31), `proteogenomics` (27)

## Inter-Concept Scientific Connections

### Upstream Inputs & Calibrations
- `← co-addressed with` **[Reproducible Pipelines & FAIR Data](./ml_data_engineering.md)** — Empirically coupled across 157 co-addressed papers and 118 cross-concept citations. (*157 co-addressed papers · 118 cross-citations*)
- `← models MNAR` **[Missing Data, FDR & Calibration](./ml_stats_uncertainty.md)** — Left-censored missingness and peptide FDR control safeguard proteomics quantification. (*108 co-addressed papers · 84 cross-citations*)
- `← translates to` **[Chromatin, Enhancers & Splicing](./bio_gene_regulation.md)** — Alternative splicing and mRNA expression drive protein synthesis under translational control. (*36 co-addressed papers · 61 cross-citations*)
- `← normalizes runs` **[Noise, Batch & Compositional Bias](./ml_noise_bias.md)** — Cross-run intensity normalization stabilizes DIA-MS protein quantification. (*40 co-addressed papers · 40 cross-citations*)
- `← predicts fold` **[Sequence & 3D Foundation Models](./ml_sequence_structure_ai.md)** — AlphaFold 3D structures and protein LMs bridge measured peptide abundance to structural mechanism. (*24 co-addressed papers · 20 cross-citations*)

### Downstream Applications & Effects
- `→ anchors` **[PTM Signaling & Immunopeptidomics](./bio_ptm_signaling.md)** — Baseline protein abundance calibrates stoichiometry for site-specific PTMs and HLA peptides. (*87 co-addressed papers · 141 cross-citations*)
- `→ builds` **[Cell Identity, Lineage & Plasticity](./bio_cell_states.md)** — Stoichiometric protein complexes constitute the physical machinery defining cell state. (*73 co-addressed papers · 148 cross-citations*)
- `→ co-addressed with` **[Biomarkers, Risk & Drug Discovery ML](./ml_clinical_prediction.md)** — Empirically coupled across 44 co-addressed papers and 98 cross-concept citations. (*44 co-addressed papers · 98 cross-citations*)
- `→ co-addressed with` **[Metabolism & Microbiome Ecology](./bio_metabolism_microbiome.md)** — Empirically coupled across 53 co-addressed papers and 50 cross-concept citations. (*53 co-addressed papers · 50 cross-citations*)
- `→ co-addressed with` **[Immunity, Pathogens & Host Defense](./bio_immunity_pathogens.md)** — Empirically coupled across 35 co-addressed papers and 63 cross-concept citations. (*35 co-addressed papers · 63 cross-citations*)

## Verbatim Evidence & Citations

> "Here we simultaneously measured absolute mRNA and protein abundance and turnover by parallel metabolic pulse labelling for more than 5,000 genes in mammalian cells. Whereas mRNA and protein levels correlated better than previously thought, corresponding half-lives showed no correlation."
> — [Global quantification of mammalian gene expression control](https://doi.org/10.1038/nature10098) (Schwanhäusser, Björn et al., 2011) · `OpenAlex Abstract` · local: `variants/functional_genomics_rna_splicing/Global quantification of mammalian gene expression control _ Nature.html`

> "However, accurate and robust proteome-wide quantification with label-free approaches remains a challenge."
> — [Accurate Proteome-wide Label-free Quantification by Delayed Normalization and Maximal Peptide Ratio Extraction, Termed MaxLFQ](https://doi.org/10.1074/mcp.M113.031591) (Jürgen Cox et al., 2014) · `OpenAlex Abstract` · local: `maxLFQ/Accurate Proteome-wide Label-free Quantification by Delayed Normalization and Maximal Peptide Ratio Extraction, Termed MaxLFQ - PMC.html`

> "Furthermore, we provide quantification algo- rithms for all common forms of tandem mass tags (TMT)19 and isobaric tags for relative and absolute quantitation (iTRAQ)20 labeling, including higher-plex TMT with more than one reporter per nominal mass21 and multinotch MS3 quantification22."
> — [The MaxQuant computational platform for mass spectrometry&ndash;based shotgun proteomics](https://doi.org/10.1038/nprot.2016.136) (Stefka Tyanova, 2016) · `PDF Page 1` · local: `MZ1/maxQuant.pdf`

> "Current data demonstrate a substantial role for regulatory processes occurring after mRNA is made — that is, post-transcriptional, translational and protein degradation regulation — in controlling steady-state protein abundances. Intriguing observations are also emerging in relation to cells following perturbation, single-cell studies and the apparent evolutionary conservation of protein and mRNA abundances."
> — [Insights into the regulation of protein abundance from proteomic and transcriptomic analyses](https://doi.org/10.1038/nrg3185) (Vogel, Christine et al., 2012) · `OpenAlex Abstract` · local: `proteomics/Insights into the regulation of protein abundance from proteomic and transcriptomic analyses _ Nature Reviews Genetics.html`

> "Here we cloned, tagged and expressed 26 of the 29 SARS-CoV-2 proteins in human cells and identified the human proteins that physically associated with each of the SARS-CoV-2 proteins using affinity-purification mass spectrometry, identifying 332 high-confidence protein–protein interactions between SARS-CoV-2 and human proteins."
> — [A SARS-CoV-2 protein interaction map reveals targets for drug repurposing](https://doi.org/10.1038/s41586-020-2286-9) (Gordon, David E. et al., 2020) · `OpenAlex Abstract` · local: `Medicine/oncology_immunology/A SARS-CoV-2 protein interaction map reveals targets for drug repurposing _ Nature.html`

> "<p>The shotgun proteomic strategy based on digesting proteins into peptides and sequencing them using tandem mass spectrometry and automated database searching has become the method of choice for identifying proteins in most large scale studies."
> — [Interpretation of Shotgun Proteomic Data](https://doi.org/10.1074/mcp.R500012-MCP200) (Alexey I. Nesvizhskii et al., 2005) · `OpenAlex Abstract` · local: `proteomics/Interpretation of Shotgun Proteomic Data - Molecular & Cellular Proteomics.html`

> "Data-independent acquisition modes isolate and concurrently fragment populations of different precursors by cycling through segments of a predefined precursor m/z range. Although these selection windows collectively cover the entire m/z range, overall, only a few per cent of all incoming ions are isolated for mass analysis."
> — [diaPASEF: parallel accumulation–serial fragmentation combined with data-independent acquisition](https://doi.org/10.1038/s41592-020-00998-0) (Meier, Florian et al., 2020) · `OpenAlex Abstract` · local: `DIA/diaPASEF_ parallel accumulation–serial fragmentation combined with data-independent acquisition _ Nature Methods.html`

> "Novel methods such as mass-spectrometry enable a view of the proteomes of cells in unprecedented detail. Recently, these efforts have culminated in quantitative measurements of the number of copies per cell for most expressed proteins in organisms ranging from bacteria to mammalian cells."
> — [What is the total number of protein molecules per cell volume? A call to rethink some published values](https://doi.org/10.1002/bies.201300066) (Ron Milo, 2013) · `OpenAlex Abstract` · local: `proteomics/What is the total number of protein molecules per cell volume_ A call to rethink some published values - PubMed.html`

> "Identification of human leukocyte antigen (HLA)-bound peptides by liquid chromatography-tandem mass spectrometry (LC-MS/MS) is poised to provide a dee…"
> — [Mass Spectrometry Profiling of HLA-Associated Peptidomes in Mono-allelic Cells Enables More Accurate Epitope Prediction](https://doi.org/10.1016/j.immuni.2017.02.007) (Jennifer G. Abelin et al., 2017) · `OpenAlex Abstract` · local: `Immuno/Mass Spectrometry Profiling of HLA-Associated Peptidomes in Mono-allelic Cells Enables More Accurate Epitope Prediction - ScienceDirect.html`

> "Despite the availabilty of imaging-based and mass-spectrometry-based methods for spatial proteomics, a key challenge remains connecting images with single-cell-resolution protein abundance measurements."
> — [Deep Visual Proteomics defines single-cell identity and heterogeneity](https://doi.org/10.1038/s41587-022-01302-5) (Mund, Andreas et al., 2022) · `OpenAlex Abstract` · local: `proteomics/Deep Visual Proteomics defines single-cell identity and heterogeneity _ Nature Biotechnology.html`

## Top Grounded Literature & Code

| Year | Title | Citations | Verified Source / OA / Code | Local Path |
| :--- | :--- | ---: | :--- | :--- |
| 2011 | Global quantification of mammalian gene expression control | 7454 | [DOI](https://doi.org/10.1038/nature10098) · [OA](https://edoc.mdc-berlin.de/id/eprint/11664/1/11664oa.pdf) | `variants/functional_genomics_rna_splicing/Global quantification of mammalian gene expression control _ Nature.html` |
| 2014 | Accurate Proteome-wide Label-free Quantification by Delayed Normalization and Maximal | 5575 | [DOI](https://doi.org/10.1074/mcp.M113.031591) · [OA](https://www.mcponline.org/content/mcprot/13/9/2513.full.pdf) | `maxLFQ/Accurate Proteome-wide Label-free Quantification by Delayed Normalization and Maximal Peptide Ratio Extraction, Termed MaxLFQ - PMC.html` |
| 2016 | The MaxQuant computational platform for mass spectrometry&ndash;based shotgun proteom | 5027 | [DOI](https://doi.org/10.1038/nprot.2016.136) | `MZ1/maxQuant.pdf` |
| 2012 | Insights into the regulation of protein abundance from proteomic and transcriptomic a | 4886 | [DOI](https://doi.org/10.1038/nrg3185) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC3654667/) | `proteomics/Insights into the regulation of protein abundance from proteomic and transcriptomic analyses _ Nature Reviews Genetics.html` |
| 2020 | A SARS-CoV-2 protein interaction map reveals targets for drug repurposing | 4771 | [DOI](https://doi.org/10.1038/s41586-020-2286-9) · [OA](https://www.nature.com/articles/s41586-020-2286-9.pdf) · [code](https://github.com/kroganlab/mist) | `Medicine/oncology_immunology/A SARS-CoV-2 protein interaction map reveals targets for drug repurposing _ Nature.html` |
| 2005 | Interpretation of Shotgun Proteomic Data | 1216 | [DOI](https://doi.org/10.1074/mcp.R500012-MCP200) · [OA](https://doi.org/10.1074/mcp.r500012-mcp200) | `proteomics/Interpretation of Shotgun Proteomic Data - Molecular & Cellular Proteomics.html` |
| 2020 | diaPASEF: parallel accumulation–serial fragmentation combined with data-independent a | 993 | [DOI](https://doi.org/10.1038/s41592-020-00998-0) · [OA](https://www.biorxiv.org/content/biorxiv/early/2020/03/11/656207.full.pdf) · [code](https://github.com/OpenMS/OpenMS) | `DIA/diaPASEF_ parallel accumulation–serial fragmentation combined with data-independent acquisition _ Nature Methods.html` |
| 2013 | What is the total number of protein molecules per cell volume? A call to rethink some | 695 | [DOI](https://doi.org/10.1002/bies.201300066) · [OA](https://onlinelibrary.wiley.com/doi/pdfdirect/10.1002/bies.201300066) | `proteomics/What is the total number of protein molecules per cell volume_ A call to rethink some published values - PubMed.html` |
| 2017 | Mass Spectrometry Profiling of HLA-Associated Peptidomes in Mono-allelic Cells Enable | 650 | [DOI](https://doi.org/10.1016/j.immuni.2017.02.007) · [OA](https://www.cell.com/article/S1074761317300420/pdf) · [code](https://cran.r-project.org/package=Peptides.) | `Immuno/Mass Spectrometry Profiling of HLA-Associated Peptidomes in Mono-allelic Cells Enables More Accurate Epitope Prediction - ScienceDirect.html` |
| 2022 | Deep Visual Proteomics defines single-cell identity and heterogeneity | 645 | [DOI](https://doi.org/10.1038/s41587-022-01302-5) · [OA](https://www.nature.com/articles/s41587-022-01302-5.pdf) | `proteomics/Deep Visual Proteomics defines single-cell identity and heterogeneity _ Nature Biotechnology.html` |
| 2021 | High-Resolution Native Mass Spectrometry | 589 | [DOI](https://doi.org/10.1021/acs.chemrev.1c00212) | `MZ1/High-Resolution Native Mass Spectrometry _ Chemical Reviews.html` |
| 2021 | IonQuant Enables Accurate and Sensitive Label-Free Quantification With FDR-Controlled | 584 | [DOI](https://doi.org/10.1016/j.mcpro.2021.100077) · [OA](https://www.mcponline.org/article/S1535947621000505/pdf) · [code](https://github.com/PNNL-Comp-Mass-Spec/FAIMS-MzXML-Generator) | `MZ1/IonQuant Enables Accurate and Sensitive Label-Free Quantification With FDR-Controlled Match-Between-Runs - Molecular & Cellular Proteomics.html` |
| 2021 | IonQuant enables accurate and sensitive label-free quantification with FDR-controlled | 584 | [DOI](https://doi.org/10.1016/j.mcpro.2021.100077) · [OA](https://www.mcponline.org/article/S1535947621000505/pdf) | `FDR/IonQuant.pdf` |
| 2014 | Nucleic Acid Ligands With Protein-like Side Chains: Modified Aptamers and Their Use a | 583 | [DOI](https://doi.org/10.1038/mtna.2014.49) · [OA](https://www.cell.com/article/S2162253116303365/pdf) | `proteomics/Nucleic Acid Ligands With Protein-like Side Chains_ Modified Aptamers and Their Use as Diagnostic and Therapeutic Agents - ScienceDirect.html` |
| 2023 | Learnable latent embeddings for joint behavioural and neural analysis | 578 | [DOI](https://doi.org/10.1038/s41586-023-06031-6) · [OA](https://www.nature.com/articles/s41586-023-06031-6.pdf) · [code](https://github.com/AdaptiveMotorControlLab/CEBRA) | `neuro/Learnable latent embeddings for joint behavioural and neural analysis _ Nature.html` |
