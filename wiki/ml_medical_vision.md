# Medical Vision & OOD Generalization

- **Pillar & Stage:** Basics of Machine Learning · **3. Representation AI** (`idea`) · **Grounded Works:** **239**
- **Core Question:** How do neural networks learn DNA, protein & tissue representations?
- **What It Addresses:** Clinical vision models frequently memorize hospital scanner/stain shortcuts (spurious correlations) and collapse under out-of-distribution (OOD) deployment shifts.
- **First-Principles Mechanism:** Self-supervised histopathology/radiology encoders (WSI/CXR), cross-center domain invariance, OOD uncertainty auditing & multimodal imaging alignment generalize across hospitals.
- **Top Source Folders:** `Medicine` (131), `Pathology` (20), `DL` (17), `neuro` (12), `ImageQuant` (6), `ML` (5), `Statistics` (5), `Colab Notebooks` (3)

## Inter-Concept Scientific Connections

### Downstream Applications & Effects
- `→ feeds copilots` **[Clinical LLMs, Explainability & Agents](./ml_reasoning_agents.md)** — Multimodal radiology/pathology encoders feed diagnostic reasoning copilots. (*49 co-addressed papers · 71 cross-citations*)
- `→ augments` **[Biomarkers, Risk & Drug Discovery ML](./ml_clinical_prediction.md)** — OOD-robust radiology and pathology embeddings strengthen multimodal clinical risk scores. (*29 co-addressed papers · 20 cross-citations*)
- `→ segments histology` **[Spatial Tissue Architecture](./bio_spatial_tissue.md)** — Cell/tissue vision foundation models turn stained pathology slides into quantitative spatial phenotypes. (*6 co-addressed papers · 6 cross-citations*)

## Verbatim Evidence & Citations

> "Here we present MedSAM, a foundation model designed for bridging this gap by enabling universal medical image segmentation. The model is developed on a large-scale medical image dataset with 1,570,263 image-mask pairs, covering 10 imaging modalities and over 30 cancer types."
> — [Segment anything in medical images](https://doi.org/10.1038/s41467-024-44824-z) (Ma, Jun et al., 2024) · `OpenAlex Abstract` · local: `Medicine/medical_imaging/Segment anything in medical images _ Nature Communications.html`

> "We discuss key findings from a 2-year weekly effort to track and share key developments in medical AI. We cover prospective studies and advances in medical image analysis, which have reduced the gap between research and deployment."
> — [AI in health and medicine](https://doi.org/10.1038/s41591-021-01614-0) (Rajpurkar, Pranav et al., 2022) · `OpenAlex Abstract` · local: `Medicine/ehr_digital_health/AI in health and medicine _ Nature Medicine.html`

> "AI and Machine Learning in Clinical Medicine, 2023 This first article in a series describes the history of artificial intelligence in medicine; the use of AI in image analysis, identification of di..."
> — [Artificial Intelligence and Machine Learning in Clinical Medicine, 2023](https://doi.org/10.1056/NEJMra2302038) (Charlotte J. Haug et al., 2023) · `OpenAlex Abstract` · local: `Medicine/oncology_immunology/Artificial Intelligence and Machine Learning in Clinical Medicine, 2023 _ NEJM.html`

> "Generalist biomedical artificial intelligence (AI) systems that flexibly encode, integrate, and interpret this data at scale can potentially enable impactful applications ranging from scientific discovery to care delivery. To enable the development of these models, we first curate MultiMedBench, a new multimodal biomedical benchmark."
> — [Towards Generalist Biomedical AI](https://arxiv.org/abs/2307.14334) (Tu, Tao et al., 2024) · `OpenAlex Abstract` · local: `Medicine/clinical_ai_llms/[2307.14334] Towards Generalist Biomedical AI.html`

> "Overall, CHIEF outperformed the state-of-the-art deep learning methods by up to 36.1%, showing its ability to address domain shifts observed in samples from diverse populations and processed by different slide preparation methods. CHIEF provides a generalizable foundation for efficient digital pathology evaluation for patients with cancer."
> — [A pathology foundation model for cancer diagnosis and prognosis prediction](https://doi.org/10.1038/s41586-024-07894-z) (Wang, Xiyue et al., 2024) · `OpenAlex Abstract` · local: `Medicine/medical_imaging/A pathology foundation model for cancer diagnosis and prognosis prediction _ Nature.html`

> "Yet, the availability of large-scale unannotated data provides opportunities for the development of better machine-learning models."
> — [Self-supervised learning in medicine and healthcare](https://doi.org/10.1038/s41551-022-00914-1) (Krishnan, Rayan et al., 2022) · `OpenAlex Abstract` · local: `Medicine/ehr_digital_health/Self-supervised learning in medicine and healthcare _ Nature Biomedical Engineering.html`

> "We used whole-slide images of tumours with known primary origins to train a model that simultaneously identifies the tumour as primary or metastatic and predicts its site of origin."
> — [AI-based pathology predicts origins for cancers of unknown primary](https://doi.org/10.1038/s41586-021-03512-4) (Lu, Ming Y. et al., 2021) · `OpenAlex Abstract` · local: `Pathology/pathology_foundation_models/AI-based pathology predicts origins for cancers of unknown primary _ Nature.html`

> "Kaissis, Ziller and colleagues demonstrate here their open source framework for privacy-preserving medical image analysis in a remote inference scenario."
> — [End-to-end privacy preserving deep learning on multi-institutional medical imaging](https://doi.org/10.1038/s42256-021-00337-8) (Georgios Kaissis et al., 2021) · `OpenAlex Abstract` · local: `Medicine/medical_imaging/End-to-end privacy preserving deep learning on multi-institutional medical imaging _ Nature Machine Intelligence.html`

> "Thermodynamic principles come into play when predicting how the brain samples the environment (action) or shifts the distribution of information that it encodes (perception)4. Collectively, theories of brain function are either buttressed or dis- mantled by imaging."
> — [The physics of brain network structure, function and control](https://doi.org/10.1038/s42254-019-0040-8) (Christopher W. Lynn, 2019) · `Abstract` · local: `neuro/The physics of brain network structure, function and control.pdf`

> "Our aim was to conduct a prospective clinical trial to examine how AI affects cancer detection and false positive findings in a real-world setting.</p><h3>Methods</h3><p>ScreenTrustCAD was a prospective, population-based, paired-reader, non-inferiority study done at the Capio Sankt Göran Hospital in Stockholm, Sweden."
> — [Artificial intelligence for breast cancer detection in screening mammography in Sweden: a prospective, population-based, paired-reader, non-inferiority study](https://doi.org/10.1016/S2589-7500(23)00153-X) (Karin Dembrower et al., 2023) · `OpenAlex Abstract` · local: `Medicine/oncology_immunology/Artificial intelligence for breast cancer detection in screening mammography in Sweden_ a prospective, population-based, paired-reader, non-inferiority study - The Lancet Digital Health.html`

## Top Grounded Literature & Code

| Year | Title | Citations | Verified Source / OA / Code | Local Path |
| :--- | :--- | ---: | :--- | :--- |
| 2024 | Segment anything in medical images | 4951 | [DOI](https://doi.org/10.1038/s41467-024-44824-z) · [OA](https://www.nature.com/articles/s41467-024-44824-z.pdf) · [code](https://github.com/bowang-lab/MedSAM) | `Medicine/medical_imaging/Segment anything in medical images _ Nature Communications.html` |
| 2022 | AI in health and medicine | 4387 | [DOI](https://doi.org/10.1038/s41591-021-01614-0) | `Medicine/ehr_digital_health/AI in health and medicine _ Nature Medicine.html` |
| 2023 | Artificial Intelligence and Machine Learning in Clinical Medicine, 2023 | 1441 | [DOI](https://doi.org/10.1056/NEJMra2302038) | `Medicine/oncology_immunology/Artificial Intelligence and Machine Learning in Clinical Medicine, 2023 _ NEJM.html` |
| 2024 | Towards Generalist Biomedical AI | 1118 | [DOI](https://arxiv.org/abs/2307.14334) · [OA](https://arxiv.org/pdf/2307.14334) | `Medicine/clinical_ai_llms/[2307.14334] Towards Generalist Biomedical AI.html` |
| 2024 | A pathology foundation model for cancer diagnosis and prognosis prediction | 896 | [DOI](https://doi.org/10.1038/s41586-024-07894-z) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC12186853/pdf/nihms-2083991.pdf) · [code](https://github.com/CSU-BME/pathology_SSL) | `Medicine/medical_imaging/A pathology foundation model for cancer diagnosis and prognosis prediction _ Nature.html` |
| 2022 | Self-supervised learning in medicine and healthcare | 789 | [DOI](https://doi.org/10.1038/s41551-022-00914-1) | `Medicine/ehr_digital_health/Self-supervised learning in medicine and healthcare _ Nature Biomedical Engineering.html` |
| 2021 | AI-based pathology predicts origins for cancers of unknown primary | 786 | [DOI](https://doi.org/10.1038/s41586-021-03512-4) · [OA](https://arxiv.org/pdf/2006.13932) · [code](https://github.com/mahmoodlab/TOAD) | `Pathology/pathology_foundation_models/AI-based pathology predicts origins for cancers of unknown primary _ Nature.html` |
| 2021 | End-to-end privacy preserving deep learning on multi-institutional medical imaging | 650 | [DOI](https://doi.org/10.1038/s42256-021-00337-8) · [code](https://github.com/OpenMined/PySyft) | `Medicine/medical_imaging/End-to-end privacy preserving deep learning on multi-institutional medical imaging _ Nature Machine Intelligence.html` |
| 2019 | The physics of brain network structure, function and control | 512 | [DOI](https://doi.org/10.1038/s42254-019-0040-8) · [OA](https://arxiv.org/pdf/1809.06441) | `neuro/The physics of brain network structure, function and control.pdf` |
| 2023 | Artificial intelligence for breast cancer detection in screening mammography in Swede | 503 | [DOI](https://doi.org/10.1016/S2589-7500(23)00153-X) · [OA](https://www.thelancet.com/article/S258975002300153X/pdf) | `Medicine/oncology_immunology/Artificial intelligence for breast cancer detection in screening mammography in Sweden_ a prospective, population-based, paired-reader, non-inferiority study - The Lancet Digital Health.html` |
| 2020 | Thalamus Modulates Consciousness via Layer-Specific Control of Cortex | 426 | [DOI](https://doi.org/10.1016/j.neuron.2020.01.005) · [OA](https://www.cell.com/article/S0896627320300052/pdf) · [code](https://github.com/espenhgn/CSDplotter) | `neuro/Thalamus Modulates Consciousness via Layer-Specific Control of Cortex_ Neuron.html` |
| 2023 | Evaluating Progress in Automatic Chest X-Ray Radiology Report Generation | 415 | [DOI](https://doi.org/10.1101/2022.08.30.22279318) · [OA](https://www.cell.com/article/S2666389923001575/pdf) · [code](https://github.com/stanfordmlgroup/CheXbert) | `Medicine/medical_imaging/Evaluating Progress in Automatic Chest X-Ray Radiology Report Generation _ medRxiv.html` |
| 2019 | Deep Learning for Whole Slide Image Analysis: An Overview | 409 | [DOI](https://doi.org/10.3389/fmed.2019.00264) · [OA](https://www.frontiersin.org/articles/10.3389/fmed.2019.00264/pdf) | `ImageQuant/fmed-06-00264.pdf` |
| 2024 | A foundation model for joint segmentation, detection and recognition of biomedical ob | 324 | [DOI](https://doi.org/10.1038/s41592-024-02499-w) · [OA](https://arxiv.org/pdf/2405.12971) · [code](https://github.com/UX-Decoder/Segment-Everything-Everywhere-All-At-Once) | `Medicine/medical_imaging/A foundation model for joint segmentation, detection and recognition of biomedical objects across nine modalities _ Nature Methods.html` |
| 2024 | A deep-learning framework to predict cancer treatment response from histopathology im | 211 | [DOI](https://doi.org/10.1038/s43018-024-00793-2) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC12413935/pdf/nihms-2013200.pdf) · [code](https://github.com/PangeaResearch/enlight-deeppt-data) | `Medicine/oncology_immunology/A deep-learning framework to predict cancer treatment response from histopathology images through imputed transcriptomics _ Nature Cancer.html` |
