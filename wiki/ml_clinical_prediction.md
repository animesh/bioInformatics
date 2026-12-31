# Biomarkers, Risk & Drug Discovery ML

- **Pillar & Stage:** Basics of Machine Learning · **5. Clinical & Agentic AI** (`idea`) · **Grounded Works:** **669**
- **Core Question:** How do predictive models, drug ML & LLMs guide decisions?
- **What It Addresses:** Clinical translation stalls when prognostic risk scores fail prospective hospital calibration and Phase II/III drug targets lack human efficacy or ADMET safety.
- **First-Principles Mechanism:** Time-to-event clinical ML (TRIPOD+AI), plasma/liquid biomarkers, EHR models (MIMIC) & graph/multi-omic drug-target & ADMET models (Open Targets/ChEMBL/DepMap) guide decisions.
- **Top Source Folders:** `Medicine` (246), `variants` (29), `Survival` (28), `Biomarker` (26), `Oncology` (24), `metabolomics` (19), `network` (19), `DIA` (18)

## Inter-Concept Scientific Connections

### Upstream Inputs & Calibrations
- `← co-addressed with` **[Proteome & Translation Dynamics](./bio_proteome_quant.md)** — Empirically coupled across 44 co-addressed papers and 98 cross-concept citations. (*44 co-addressed papers · 98 cross-citations*)
- `← co-addressed with` **[Cell Identity, Lineage & Plasticity](./bio_cell_states.md)** — Empirically coupled across 51 co-addressed papers and 68 cross-concept citations. (*51 co-addressed papers · 68 cross-citations*)
- `← co-addressed with` **[Reproducible Pipelines & FAIR Data](./ml_data_engineering.md)** — Empirically coupled across 67 co-addressed papers and 46 cross-concept citations. (*67 co-addressed papers · 46 cross-citations*)
- `← stratifies risk` **[Complex Traits, Rare Disease & Aging](./bio_complex_aging.md)** — Polygenic scores and organ-aging clocks stratify population screening and clinical prognosis. (*54 co-addressed papers · 37 cross-citations*)
- `← guides targets` **[Cancer Evolution & Drug Resistance](./bio_cancer_evolution.md)** — Clonal evolution and collateral resistance expose biomarkers and synthetic-lethal drug targets. (*48 co-addressed papers · 30 cross-citations*)
- `← informs prognosis` **[Brain, Neural Circuits & Behavior](./bio_neurobiology.md)** — Plasma tau/amyloid and brain imaging track pre-symptomatic neurodegenerative prognosis. (*58 co-addressed papers · 18 cross-citations*)
- `← prevents overfit` **[Missing Data, FDR & Calibration](./ml_stats_uncertainty.md)** — Strict calibration and competing-risk bounds ensure TRIPOD+AI risk models generalize. (*55 co-addressed papers · 19 cross-citations*)
- `← accelerates binders` **[Sequence & 3D Foundation Models](./ml_sequence_structure_ai.md)** — 3D structure prediction and generative protein design accelerate therapeutic binder engineering. (*24 co-addressed papers · 38 cross-citations*)
- `← guides immunotherapy` **[Immunity, Pathogens & Host Defense](./bio_immunity_pathogens.md)** — T-cell exhaustion and neoantigen profiles guide checkpoint, vaccine & antimicrobial discovery. (*42 co-addressed papers · 16 cross-citations*)
- `← prioritizes drugs` **[Gene & Protein Regulatory Networks](./bio_regulatory_networks.md)** — Interactome disease modules pinpoint drug repurposing candidates and combinations. (*22 co-addressed papers · 28 cross-citations*)
- `← augments` **[Medical Vision & OOD Generalization](./ml_medical_vision.md)** — OOD-robust radiology and pathology embeddings strengthen multimodal clinical risk scores. (*29 co-addressed papers · 20 cross-citations*)
- `← validates` **[Causal Inference & Counterfactuals](./ml_causal_inference.md)** — Mendelian randomization and target-trial emulation de-risk biomarkers and Phase II/III drug targets. (*23 co-addressed papers · 2 cross-citations*)

### Downstream Applications & Effects
- `→ grounds` **[Clinical LLMs, Explainability & Agents](./ml_reasoning_agents.md)** — Calibrated biomarkers, survival risk & ADMET scores ground trustworthy clinical LLMs and agents. (*83 co-addressed papers · 87 cross-citations*)

## Verbatim Evidence & Citations

> "TRIPOD+AI provides harmonised guidance for reporting prediction model studies, irrespective of whether regression modelling or machine learning methods have been used. The new checklist supersedes the TRIPOD 2015 checklist, which should no longer be used."
> — [TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods](https://doi.org/10.1136/bmj-2023-078378) (Gary S. Collins et al., 2024) · `Body text` · local: `Medicine/clinical_trials_biostats/clinical prediction models that use regression.pdf`

> "Given the high attrition rates, substantial costs and slow pace of new drug discovery and development, repurposing of 'old' drugs to treat both common and rare diseases is increasingly becoming an attractive proposition because it involves the use of de-risked compounds, with potentially lower overall development costs and shorter development timelines."
> — [Drug repurposing: progress, challenges and recommendations](https://doi.org/10.1038/nrd.2018.168) (Pushpakom, Sudeep et al., 2018) · `OpenAlex Abstract` · local: `Medicine/drug_discovery/Drug repurposing_ progress, challenges and recommendations _ Nature Reviews Drug Discovery.html`

> "Here we cloned, tagged and expressed 26 of the 29 SARS-CoV-2 proteins in human cells and identified the human proteins that physically associated with each of the SARS-CoV-2 proteins using affinity-purification mass spectrometry, identifying 332 high-confidence protein–protein interactions between SARS-CoV-2 and human proteins."
> — [A SARS-CoV-2 protein interaction map reveals targets for drug repurposing](https://doi.org/10.1038/s41586-020-2286-9) (Gordon, David E. et al., 2020) · `OpenAlex Abstract` · local: `Medicine/oncology_immunology/A SARS-CoV-2 protein interaction map reveals targets for drug repurposing _ Nature.html`

> "In this article, the authors provide guidance on how to calculate the sample size required to develop a clinical prediction model.</p>"
> — [Calculating the sample size required for developing a clinical prediction model](https://doi.org/10.1136/bmj.m441) (Richard D Riley et al., 2020) · `OpenAlex Abstract` · local: `sample/Calculating the sample size required for developing a clinical prediction model _ The BMJ.html`

> "Abstract The National Institute on Aging and the Alzheimer's Association convened three separate work groups in 2011 and single work groups in 2012 and 2018 to create recommendations for the diagno..."
> — [Revised criteria for diagnosis and staging of Alzheimer's disease: Alzheimer's Association Workgroup](https://doi.org/10.1002/alz.13859) (Clifford R. Jack et al., 2024) · `OpenAlex Abstract` · local: `Alzheimers/Revised criteria for diagnosis and staging of Alzheimer's disease_ Alzheimer's Association Workgroup - Jack - Alzheimer's & Dementia - Wiley Online Library.html`

> "Recovered record for orphaned asset directory `A Deep Learning Approach to Antibiotic Discovery - ScienceDirect_files` (https://www.sciencedirect.com/science/article/pii/S0092867420301021)."
> — [A Deep Learning Approach to Antibiotic Discovery](https://doi.org/10.1016/j.cell.2020.01.021) (Jonathan M. Stokes et al., 2020) · `OpenAlex Abstract` · local: `Medicine/_orphaned_assets/A Deep Learning Approach to Antibiotic Discovery - ScienceDirect_files`

> "Due to the rapid emergence of antibiotic-resistant bacteria, there is a growing need to discover new antibiotics."
> — [A Deep Learning Approach to Antibiotic Discovery](https://doi.org/10.1016/j.cell.2020.01.021) (Jonathan M. Stokes et al., 2020) · `OpenAlex Abstract` · local: `Chemistry/A Deep Learning Approach to Antibiotic Discovery - ScienceDirect.html`

> "What are the overlooked aspects in drug discovery/optimization leading to high failure rate of clinical drug development?4. How to improve drug optimization to select better drug candidates, balance clinical dose/efficacy/toxicity, and improve success rate of clinical drug development?5."
> — [Why 90% of clinical drug development fails and how to improve it?](https://doi.org/10.1016/j.apsb.2022.02.002) (Duxin Sun et al., 2022) · `Body text` · local: `Medicine/drug_discovery/Why 90% of clinical drug development fails and how to improve it_ - ScienceDirect.html`

> "Here we provide a detailed summary of this initiative, including technical and biological validations, insights into proteomic disease signatures, and prediction modelling for various demographic and health indicators."
> — [Plasma proteomic associations with genetics and health in the UK Biobank](https://doi.org/10.1038/s41586-023-06592-6) (Sun, Benjamin B. et al., 2023) · `OpenAlex Abstract` · local: `Plasma/Plasma proteomic associations with genetics and health in the UK Biobank _ Nature.html`

> "We evaluate BioGPT on six biomedical natural language processing tasks and demonstrate that our model outperforms previous models on most tasks. Especially, we get 44.98%, 38.42% and 40.76% F1 score on BC5CDR, KD-DTI and DDI end-to-end relation extraction tasks, respectively, and 78.2% accuracy on PubMedQA, creating a new record."
> — [BioGPT: generative pre-trained transformer for biomedical text generation and mining](https://doi.org/10.1093/bib/bbac409) (Renqian Luo et al., 2022) · `OpenAlex Abstract` · local: `Medicine/clinical_ai_llms/biogpt.pdf`

## Top Grounded Literature & Code

| Year | Title | Citations | Verified Source / OA / Code | Local Path |
| :--- | :--- | ---: | :--- | :--- |
| 2024 | TRIPOD+AI statement: updated guidance for reporting clinical prediction models that u | 8095 | [DOI](https://doi.org/10.1136/bmj-2023-078378) · [OA](https://www.bmj.com/content/bmj/385/bmj-2023-078378.full.pdf) | `Medicine/clinical_trials_biostats/clinical prediction models that use regression.pdf` |
| 2018 | Drug repurposing: progress, challenges and recommendations | 5464 | [DOI](https://doi.org/10.1038/nrd.2018.168) | `Medicine/drug_discovery/Drug repurposing_ progress, challenges and recommendations _ Nature Reviews Drug Discovery.html` |
| 2020 | A SARS-CoV-2 protein interaction map reveals targets for drug repurposing | 4771 | [DOI](https://doi.org/10.1038/s41586-020-2286-9) · [OA](https://www.nature.com/articles/s41586-020-2286-9.pdf) · [code](https://github.com/kroganlab/mist) | `Medicine/oncology_immunology/A SARS-CoV-2 protein interaction map reveals targets for drug repurposing _ Nature.html` |
| 2020 | Calculating the sample size required for developing a clinical prediction model | 3791 | [DOI](https://doi.org/10.1136/bmj.m441) · [OA](https://research.manchester.ac.uk/en/publications/31377f98-93c7-415d-a2b0-38b128b5d881) | `sample/Calculating the sample size required for developing a clinical prediction model _ The BMJ.html` |
| 2024 | Revised criteria for diagnosis and staging of Alzheimer's disease: Alzheimer's Associ | 3557 | [DOI](https://doi.org/10.1002/alz.13859) | `Alzheimers/Revised criteria for diagnosis and staging of Alzheimer's disease_ Alzheimer's Association Workgroup - Jack - Alzheimer's & Dementia - Wiley Online Library.html` |
| 2020 | A Deep Learning Approach to Antibiotic Discovery | 3230 | [DOI](https://doi.org/10.1016/j.cell.2020.01.021) · [OA](https://www.cell.com/article/S0092867420301021/pdf) · [code](https://github.com/chemprop/chemprop) | `Medicine/_orphaned_assets/A Deep Learning Approach to Antibiotic Discovery - ScienceDirect_files` |
| 2020 | A Deep Learning Approach to Antibiotic Discovery | 3230 | [DOI](https://doi.org/10.1016/j.cell.2020.01.021) · [OA](https://www.cell.com/article/S0092867420301021/pdf) · [code](https://github.com/swansonk14/chemprop) | `Chemistry/A Deep Learning Approach to Antibiotic Discovery - ScienceDirect.html` |
| 2022 | Why 90% of clinical drug development fails and how to improve it? | 2241 | [DOI](https://doi.org/10.1016/j.apsb.2022.02.002) · [OA](https://www.sciencedirect.com/science/article/pii/S2211383522000521/pdf) | `Medicine/drug_discovery/Why 90% of clinical drug development fails and how to improve it_ - ScienceDirect.html` |
| 2023 | Plasma proteomic associations with genetics and health in the UK Biobank | 2210 | [DOI](https://doi.org/10.1038/s41586-023-06592-6) · [OA](https://www.nature.com/articles/s41586-023-06592-6.pdf) | `Plasma/Plasma proteomic associations with genetics and health in the UK Biobank _ Nature.html` |
| 2022 | BioGPT: generative pre-trained transformer for biomedical text generation and mining | 2047 | [DOI](https://doi.org/10.1093/bib/bbac409) · [OA](https://arxiv.org/pdf/2210.10341) | `Medicine/clinical_ai_llms/biogpt.pdf` |
| 2021 | Large-scale integration of the plasma proteome with genetics and disease | 1848 | [DOI](https://doi.org/10.1038/s41588-021-00978-w) · [code](https://github.com/lh3/bwa) | `proteogenomics/Large-scale integration of the plasma proteome with genetics and disease _ Nature Genetics.html` |
| 2018 | The Artificial Intelligence Clinician learns optimal treatment strategies for sepsis  | 1827 | [DOI](https://doi.org/10.1038/s41591-018-0213-5) | `Medicine/ehr_digital_health/The Artificial Intelligence Clinician learns optimal treatment strategies for sepsis in intensive care _ Nature Medicine.html` |
| 2023 | Computational approaches streamlining drug discovery | 1615 | [DOI](https://doi.org/10.1038/s41586-023-05905-z) | `Medicine/drug_discovery/Computational approaches streamlining drug discovery _ Nature.html` |
| 2026 | Accelerating scientific discovery with Co-Scientist | 1387 | [DOI](https://doi.org/10.1038/s41586-026-10644-y) · [OA](https://www.nature.com/articles/s41586-026-10644-y_reference.pdf) | `MCP/Accelerating scientific discovery with Co-Scientist _ Nature.html` |
| 2016 | Effect of Evolocumab on Progression of Coronary Disease in Statin-Treated Patients: T | 1317 | [DOI](https://doi.org/10.1001/jama.2016.16951) · [OA](https://pure.amsterdamumc.nl/en/publications/5e87b1cb-777b-4da4-8568-06e8d524bbf8) | `Medicine/clinical_trials_biostats/Effect of Evolocumab on Progression of Coronary Disease in Statin-Treated Patients_ The GLAGOV Randomized Clinical Trial _ Cardiology _ JAMA _ JAMA Network.html` |
