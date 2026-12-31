# Immunity, Pathogens & Host Defense

- **Pillar & Stage:** Basics of Biology · **5. Disease & Medicine** (`idea`) · **Grounded Works:** **596**
- **Core Question:** Why do living systems fail in cancer, infection & aging?
- **What It Addresses:** Rapidly mutating pathogens, antimicrobial resistance & tumor immune evasion continuously outpace static host defenses and vaccines.
- **First-Principles Mechanism:** T-cell/CAR-T/checkpoint exhaustion profiling, antigen/antibody repertoires & genomic epidemiology (SARS-CoV-2/AMR) decode the host-pathogen evolutionary arms race.
- **Top Source Folders:** `Medicine` (99), `corona` (94), `Immuno` (65), `proteogenomics` (53), `variants` (43), `microbiome` (13), `singleCell` (13), `notebooks` (12)

## Inter-Concept Scientific Connections

### Upstream Inputs & Calibrations
- `← co-addressed with` **[Chromatin, Enhancers & Splicing](./bio_gene_regulation.md)** — Empirically coupled across 88 co-addressed papers and 10 cross-concept citations. (*88 co-addressed papers · 10 cross-citations*)
- `← co-addressed with` **[Proteome & Translation Dynamics](./bio_proteome_quant.md)** — Empirically coupled across 35 co-addressed papers and 63 cross-concept citations. (*35 co-addressed papers · 63 cross-citations*)
- `← co-addressed with` **[Cell Identity, Lineage & Plasticity](./bio_cell_states.md)** — Empirically coupled across 64 co-addressed papers and 31 cross-concept citations. (*64 co-addressed papers · 31 cross-citations*)
- `← presents to` **[PTM Signaling & Immunopeptidomics](./bio_ptm_signaling.md)** — Kinase cascades and HLA-presented peptides govern T-cell recognition and host defense. (*22 co-addressed papers · 20 cross-citations*)
- `← modulates` **[Metabolism & Microbiome Ecology](./bio_metabolism_microbiome.md)** — Microbial short-chain fatty acids and metabolites modulate systemic immunity. (*19 co-addressed papers · 11 cross-citations*)
- `← shapes` **[Spatial Tissue Architecture](./bio_spatial_tissue.md)** — Tissue niches and immune exclusion barriers dictate checkpoint efficacy and pathogen clearance. (*16 co-addressed papers · 6 cross-citations*)

### Downstream Applications & Effects
- `→ guides immunotherapy` **[Biomarkers, Risk & Drug Discovery ML](./ml_clinical_prediction.md)** — T-cell exhaustion and neoantigen profiles guide checkpoint, vaccine & antimicrobial discovery. (*42 co-addressed papers · 16 cross-citations*)

## Verbatim Evidence & Citations

> "In response to this ongoing public health emergency, we developed an online interactive dashboard, hosted by the Center for Systems Science and Engineering (CSSE) at Johns Hopkins University, Baltimore, MD, USA, to visualise and track reported cases of coronavirus disease 2019 (COVID-19) in real time."
> — [2019 Novel Coronavirus COVID-19 (2019-nCoV) Data Repository by Johns Hopkins CSSE](https://doi.org/10.1016/S1473-3099(20)30120-1) (Ensheng Dong et al., 2019) · `Abstract` · local: `corona/data/COVID-19/README.md`

> "Here we cloned, tagged and expressed 26 of the 29 SARS-CoV-2 proteins in human cells and identified the human proteins that physically associated with each of the SARS-CoV-2 proteins using affinity-purification mass spectrometry, identifying 332 high-confidence protein–protein interactions between SARS-CoV-2 and human proteins."
> — [A SARS-CoV-2 protein interaction map reveals targets for drug repurposing](https://doi.org/10.1038/s41586-020-2286-9) (Gordon, David E. et al., 2020) · `OpenAlex Abstract` · local: `Medicine/oncology_immunology/A SARS-CoV-2 protein interaction map reveals targets for drug repurposing _ Nature.html`

> "Basic science discoveries elucidating the molecular and cellular biology of the T cell have led to new strategies in this fight, including checkpoint blockade, adoptive cellular therapy and cancer vaccinology. This area of immunological research has been highly active for the past 50 years and is now enjoying unprecedented bench-to-bedside clinical success."
> — [A guide to cancer immunotherapy: from T cell basic science to clinical practice](https://doi.org/10.1038/s41577-020-0306-5) (Waldman, Alex D. et al., 2020) · `OpenAlex Abstract` · local: `Immuno/A guide to cancer immunotherapy_ from T cell basic science to clinical practice _ Nature Reviews Immunology.html`

> "Porphyromonas gingivalis, the keystone pathogen in chronic periodontitis, was identified in the brain of Alzheimer’s disease patients. Toxic proteases from the bacterium called gingipains were also..."
> — [Porphyromonas gingivalis in Alzheimer’s disease brains: Evidence for disease causation and treatment with small-molecule inhibitors](https://doi.org/10.1126/sciadv.aau3333) (Stephen S. Dominy et al., 2019) · `OpenAlex Abstract` · local: `Alzheimers/Porphyromonas gingivalis in Alzheimer’s disease brains_ Evidence for disease causation and treatment with small-molecule inhibitors _ Science Advances.html`

> "Here we present CheckV, an automated pipeline for identifying closed viral genomes, estimating the completeness of genome fragments and removing flanking host regions from integrated proviruses."
> — [CheckV assesses the quality and completeness of metagenome-assembled viral genomes](https://doi.org/10.1038/s41587-020-00774-7) (Stephen Nayfach et al., 2020) · `OpenAlex Abstract` · local: `microbiome/CheckV assesses the quality and completeness of metagenome-assembled viral genomes _ Nature Biotechnology.html`

> "Genome sequencing of viruses sampled in Manaus between November 2020 and January 2021 revealed the emergence and circulation of a novel SARS-CoV-2 variant of concern. Lineage P.1 acquired 17 mutations, including a trio in the spike protein (K417T, E484K, and N501Y) associated with increased binding to the human ACE2 (angiotensin-converting enzyme 2) receptor."
> — [Genomics and epidemiology of the P.1 SARS-CoV-2 lineage in Manaus, Brazil](https://doi.org/10.1126/science.abh2644) (Nuno R. Faria et al., 2021) · `OpenAlex Abstract` · local: `corona/Genomics and epidemiology of the P.1 SARS-CoV-2 lineage in Manaus, Brazil _ Science.html`

> "The GENCODE project annotates human and mouse genes and transcripts supported by experimental data with high accuracy, providing a foundational resource that supports genome biology and clinical genomics."
> — [Publications](https://doi.org/10.1093/nar/gkaa1087) (Adam Frankish et al., 2020) · `Abstract` · local: `proteogenomics/www.gencodegenes.org/pages/publications.html`

> "Here, we developed an ‘omics-based’ framework to evaluate ARG risk considering human-associated-enrichment, gene mobility, and host pathogenicity."
> — [An omics-based framework for assessing the health risk of antimicrobial resistance genes](https://doi.org/10.1038/s41467-021-25096-3) (Zhang, An-Ni et al., 2021) · `OpenAlex Abstract` · local: `Medicine/genomics_omics/An omics-based framework for assessing the health risk of antimicrobial resistance genes _ Nature Communications.html`

> "Finally, we show that mapping new data to the HLCA core enables fast and accurate cell type annotation, as well as the identification of unknown cell identities, and disease-affected cell types. Importantly, you can easily map your own data to the HLCA, as is described below under "map your own data to the HLCA"."
> — [An integrated cell atlas of the lung in health and disease](https://doi.org/10.1038/s41591-023-02327-2) (Sikkema, Lisa et al., 2023) · `GitHub README` · local: `variants/functional_genomics_rna_splicing/An integrated cell atlas of the lung in health and disease _ Nature Medicine.html`

> "CD4+ T cells, which provide such help, use antigen-specific receptors that recognize major histocompatibility complex (MHC) molecules in complex with peptide cargo. Similarly, eradication of virus-infected cells often depends on cytotoxic CD8+ T cells, which rely on the recognition of peptide–MHC complexes for their action."
> — [A guide to antigen processing and presentation](https://doi.org/10.1038/s41577-022-00707-2) (Pishesha, Novalia et al., 2022) · `OpenAlex Abstract` · local: `Immuno/A guide to antigen processing and presentation _ Nature Reviews Immunology.html`

## Top Grounded Literature & Code

| Year | Title | Citations | Verified Source / OA / Code | Local Path |
| :--- | :--- | ---: | :--- | :--- |
| 2019 | 2019 Novel Coronavirus COVID-19 (2019-nCoV) Data Repository by Johns Hopkins CSSE | 10649 | [DOI](https://doi.org/10.1016/S1473-3099(20)30120-1) · [OA](https://www.thelancet.com/article/S1473309920301201/pdf) | `corona/data/COVID-19/README.md` |
| 2020 | A SARS-CoV-2 protein interaction map reveals targets for drug repurposing | 4771 | [DOI](https://doi.org/10.1038/s41586-020-2286-9) · [OA](https://www.nature.com/articles/s41586-020-2286-9.pdf) · [code](https://github.com/kroganlab/mist) | `Medicine/oncology_immunology/A SARS-CoV-2 protein interaction map reveals targets for drug repurposing _ Nature.html` |
| 2020 | A guide to cancer immunotherapy: from T cell basic science to clinical practice | 4661 | [DOI](https://doi.org/10.1038/s41577-020-0306-5) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC7238960/pdf/) | `Immuno/A guide to cancer immunotherapy_ from T cell basic science to clinical practice _ Nature Reviews Immunology.html` |
| 2019 | Porphyromonas gingivalis in Alzheimer’s disease brains: Evidence for disease causatio | 2256 | [DOI](https://doi.org/10.1126/sciadv.aau3333) · [OA](https://advances.sciencemag.org/content/advances/5/1/eaau3333.full.pdf) | `Alzheimers/Porphyromonas gingivalis in Alzheimer’s disease brains_ Evidence for disease causation and treatment with small-molecule inhibitors _ Science Advances.html` |
| 2020 | CheckV assesses the quality and completeness of metagenome-assembled viral genomes | 1971 | [DOI](https://doi.org/10.1038/s41587-020-00774-7) · [OA](https://www.nature.com/articles/s41587-020-00774-7.pdf) · [code](https://github.com/ekzhu/SetSimilaritySearch) | `microbiome/CheckV assesses the quality and completeness of metagenome-assembled viral genomes _ Nature Biotechnology.html` |
| 2021 | Genomics and epidemiology of the P.1 SARS-CoV-2 lineage in Manaus, Brazil | 1610 | [DOI](https://doi.org/10.1126/science.abh2644) | `corona/Genomics and epidemiology of the P.1 SARS-CoV-2 lineage in Manaus, Brazil _ Science.html` |
| 2020 | Publications | 1381 | [DOI](https://doi.org/10.1093/nar/gkaa1087) · [OA](https://academic.oup.com/nar/article-pdf/49/D1/D916/35363795/gkaa1087.pdf) | `proteogenomics/www.gencodegenes.org/pages/publications.html` |
| 2021 | An omics-based framework for assessing the health risk of antimicrobial resistance ge | 1055 | [DOI](https://doi.org/10.1038/s41467-021-25096-3) · [OA](https://www.nature.com/articles/s41467-021-25096-3.pdf) · [code](https://github.com/caozhichongchong/arg_ranker) | `Medicine/genomics_omics/An omics-based framework for assessing the health risk of antimicrobial resistance genes _ Nature Communications.html` |
| 2023 | An integrated cell atlas of the lung in health and disease | 1024 | [DOI](https://doi.org/10.1038/s41591-023-02327-2) · [OA](https://www.nature.com/articles/s41591-023-02327-2.pdf) · [code](https://github.com/LungCellAtlas/HLCA) | `variants/functional_genomics_rna_splicing/An integrated cell atlas of the lung in health and disease _ Nature Medicine.html` |
| 2022 | A guide to antigen processing and presentation | 956 | [DOI](https://doi.org/10.1038/s41577-022-00707-2) | `Immuno/A guide to antigen processing and presentation _ Nature Reviews Immunology.html` |
| 2023 | Distinguishing features of Long COVID identified through immune profiling | 916 | [DOI](https://doi.org/10.1038/s41586-023-06651-y) | `corona/Distinguishing features of Long COVID identified through immune profiling _ Nature.html` |
| 2021 | Cells of the human intestinal tract mapped across space and time | 748 | [DOI](https://doi.org/10.1038/s41586-021-03852-1) · [OA](https://www.nature.com/articles/s41586-021-03852-1.pdf) · [code](https://github.com/MarioniLab/miloR) | `singleCell/Cells of the human intestinal tract mapped across space and time _ Nature.html` |
| 2023 | The next generation of evidence-based medicine | 689 | [DOI](https://doi.org/10.1038/s41591-022-02160-z) | `Medicine/ehr_digital_health/The next generation of evidence-based medicine _ Nature Medicine.html` |
| 2017 | Mass Spectrometry Profiling of HLA-Associated Peptidomes in Mono-allelic Cells Enable | 650 | [DOI](https://doi.org/10.1016/j.immuni.2017.02.007) · [OA](https://www.cell.com/article/S1074761317300420/pdf) · [code](https://cran.r-project.org/package=Peptides.) | `Immuno/Mass Spectrometry Profiling of HLA-Associated Peptidomes in Mono-allelic Cells Enables More Accurate Epitope Prediction - ScienceDirect.html` |
| 2023 | Efficient evolution of human antibodies from general protein language models | 568 | [DOI](https://doi.org/10.1038/s41587-023-01763-2) · [OA](https://www.nature.com/articles/s41587-023-01763-2.pdf) · [code](https://github.com/facebookresearch/esm) | `Immuno/Efficient evolution of human antibodies from general protein language models _ Nature Biotechnology.html` |
