# Clinical LLMs, Explainability & Agents

- **Pillar & Stage:** Basics of Machine Learning · **5. Clinical & Agentic AI** (`idea`) · **Grounded Works:** **2000**
- **Core Question:** How do predictive models, drug ML & LLMs guide decisions?
- **What It Addresses:** Black-box predictions, fragmented literature & ungrounded hallucinations limit trust in autonomous scientific hypothesis generation and clinical decision support.
- **First-Principles Mechanism:** Medical reasoning LLMs (Med-PaLM/AMIE), interpretable attribution, strict clinical benchmarks (MedQA/HealthBench) & tool-grounded MCP AI co-scientists keep models verifiable.
- **Top Source Folders:** `LLM` (599), `Medicine` (248), `DL` (172), `MCP` (158), `ML` (96), `Colab Notebooks` (64), `DIA` (60), `variants` (58)

## Inter-Concept Scientific Connections

### Upstream Inputs & Calibrations
- `← equips tools` **[Reproducible Pipelines & FAIR Data](./ml_data_engineering.md)** — MCP tool servers, FAIR portals and ontologies equip agentic co-scientists. (*189 co-addressed papers · 28 cross-citations*)
- `← grounds` **[Biomarkers, Risk & Drug Discovery ML](./ml_clinical_prediction.md)** — Calibrated biomarkers, survival risk & ADMET scores ground trustworthy clinical LLMs and agents. (*83 co-addressed papers · 87 cross-citations*)
- `← co-addressed with` **[Cell Identity, Lineage & Plasticity](./bio_cell_states.md)** — Empirically coupled across 84 co-addressed papers and 51 cross-concept citations. (*84 co-addressed papers · 51 cross-citations*)
- `← co-addressed with` **[Brain, Neural Circuits & Behavior](./bio_neurobiology.md)** — Empirically coupled across 89 co-addressed papers and 32 cross-concept citations. (*89 co-addressed papers · 32 cross-citations*)
- `← feeds copilots` **[Medical Vision & OOD Generalization](./ml_medical_vision.md)** — Multimodal radiology/pathology encoders feed diagnostic reasoning copilots. (*49 co-addressed papers · 71 cross-citations*)
- `← co-addressed with` **[Sequence & 3D Foundation Models](./ml_sequence_structure_ai.md)** — Empirically coupled across 54 co-addressed papers and 60 cross-concept citations. (*54 co-addressed papers · 60 cross-citations*)
- `← co-addressed with` **[Chromatin, Enhancers & Splicing](./bio_gene_regulation.md)** — Empirically coupled across 55 co-addressed papers and 33 cross-concept citations. (*55 co-addressed papers · 33 cross-citations*)
- `← benchmarks trust` **[Missing Data, FDR & Calibration](./ml_stats_uncertainty.md)** — Confidence calibration and statistical benchmarks govern safe medical LLM evaluation. (*40 co-addressed papers · 7 cross-citations*)

### Downstream Applications & Effects
- `→ synthesizes` **[Gene & Protein Regulatory Networks](./bio_regulatory_networks.md)** — Biomedical LLMs and AI co-scientists query knowledge graphs and interactomes to propose hypotheses. (*19 co-addressed papers · 29 cross-citations*)

## Verbatim Evidence & Citations

> "Transfer learning, where a model is first pre-trained on a data-rich task before being fine-tuned on a downstream task, has emerged as a powerful technique in natural language processing (NLP). The effectiveness of transfer learning has given rise to a diversity of approaches, methodology, and practice."
> — [Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer](https://arxiv.org/abs/1910.10683v3) (Raffel, Colin et al., 2019) · `Abstract` · local: `LLM/[1910.10683v3] Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer.html`

> "Small improvements in accuracy led to large improvements in playing strength (Fig. 2a); larger networks achieve better accuracy but are slower to evaluate during search."
> — [Mastering the game of Go with deep neural networks and tree search](https://doi.org/10.1038/nature16961) (David Silver, 2016) · `PDF Page 2` · local: `DL/Mastering the Game of Go with Deep Neural Networks and Tree Search.pdf`

> "The rapidly developing field of physics-informed learning integrates data and mathematical models seamlessly, enabling accurate inference of realistic and high-dimensional multiphysics problems. This Review discusses the methodology and provides diverse examples and an outlook for further developme"
> — [Physics-informed machine learning](https://doi.org/10.1038/s42254-021-00314-5) (Karniadakis, George Em et al., 2021) · `Abstract` · local: `Physics/Physics-informed machine learning _ Nature Reviews Physics.html`

> "We show that they are not satisfied by most known attribution methods, which we consider to be a fundamental weakness of those methods. We use the axioms to guide the design of a new attribution method called Integrated Gradients."
> — [Axiomatic Attribution for Deep Networks](https://doi.org/10.48550/arXiv.1703.01365) (Sundararajan, Mukund et al., 2017) · `Abstract` · local: `ExplainAI/[1703.01365] Axiomatic Attribution for Deep Networks.html`

> "We propose a framework for human evaluation of model answers along multiple axes including factuality, precision, possible harm, and bias. In addition, we evaluate PaLM (a 540-billion parameter LLM) and its instruction-tuned variant, Flan-PaLM, on MultiMedQA."
> — [Large Language Models Encode Clinical Knowledge](https://arxiv.org/abs/2212.13138v1) (Singhal, Karan et al., 2023) · `OpenAlex Abstract` · local: `Medicine/clinical_ai_llms/[2212.13138v1] Large Language Models Encode Clinical Knowledge.html`

> "We propose a framework for human evaluation of model answers along multiple axes including factuality, precision, possible harm, and bias. In addition, we evaluate PaLM (a 540-billion parameter LLM) and its instruction-tuned variant, Flan-PaLM, on MultiMedQA."
> — [Large Language Models Encode Clinical Knowledge](https://doi.org/10.48550/arXiv.2212.13138) (Singhal, Karan et al., 2023) · `OpenAlex Abstract` · local: `Medicine/clinical_ai_llms/[2212.13138] Large Language Models Encode Clinical Knowledge.html`

> "We also provide practical lessons and insights derived from designing, iterating and maintain- ing a massive recommendation system with enormous user- facing impact. Keywords recommender system; deep learning; scalability 1."
> — [Deep Neural Networks for YouTube Recommendations](https://doi.org/10.1145/2959100.2959190) (Paul Covington et al., 2016) · `Abstract` · local: `DL/Deep Neural Networks for YouTube Recommendations.pdf`

> "Here we present MedSAM, a foundation model designed for bridging this gap by enabling universal medical image segmentation. The model is developed on a large-scale medical image dataset with 1,570,263 image-mask pairs, covering 10 imaging modalities and over 30 cancer types."
> — [Segment anything in medical images](https://doi.org/10.1038/s41467-024-44824-z) (Ma, Jun et al., 2024) · `OpenAlex Abstract` · local: `Medicine/medical_imaging/Segment anything in medical images _ Nature Communications.html`

> "The use of retrieval-augmented generation (RAG) to retrieve relevant information from an external knowledge source enables large language models (LLMs) to answer questions over private and/or previously unseen document collections."
> — [From Local to Global: A Graph RAG Approach to Query-Focused Summarization](https://arxiv.org/abs/2404.16130v1) (Darren Edge et al., 2024) · `Abstract` · local: `LLM/From Local to Global_ A Graph RAG Approach to Query-Focused Summarization.html`

> "Recovered record for orphaned asset directory `A Deep Learning Approach to Antibiotic Discovery - ScienceDirect_files` (https://www.sciencedirect.com/science/article/pii/S0092867420301021)."
> — [A Deep Learning Approach to Antibiotic Discovery](https://doi.org/10.1016/j.cell.2020.01.021) (Jonathan M. Stokes et al., 2020) · `OpenAlex Abstract` · local: `Medicine/_orphaned_assets/A Deep Learning Approach to Antibiotic Discovery - ScienceDirect_files`

## Top Grounded Literature & Code

| Year | Title | Citations | Verified Source / OA / Code | Local Path |
| :--- | :--- | ---: | :--- | :--- |
| 2019 | Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer | 33150 | [DOI](https://arxiv.org/abs/1910.10683v3) · [OA](https://jmlr.org/papers/volume21/20-074/20-074.pdf) | `LLM/[1910.10683v3] Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer.html` |
| 2016 | Mastering the game of Go with deep neural networks and tree search | 23379 | [DOI](https://doi.org/10.1038/nature16961) | `DL/Mastering the Game of Go with Deep Neural Networks and Tree Search.pdf` |
| 2021 | Physics-informed machine learning | 13858 | [DOI](https://doi.org/10.1038/s42254-021-00314-5) · [OA](https://www.osti.gov/servlets/purl/2282016) · [code](https://github.com/NeuroDiffGym/neurodiffeq) | `Physics/Physics-informed machine learning _ Nature Reviews Physics.html` |
| 2017 | Axiomatic Attribution for Deep Networks | 11037 | [DOI](https://doi.org/10.48550/arXiv.1703.01365) · [OA](https://proceedings.mlr.press/v70/sundararajan17a/sundararajan17a.pdf) · [code](https://github.com/ankurtaly/Attributions) | `ExplainAI/[1703.01365] Axiomatic Attribution for Deep Networks.html` |
| 2023 | Large Language Models Encode Clinical Knowledge | 7699 | [DOI](https://arxiv.org/abs/2212.13138v1) · [OA](https://www.nature.com/articles/s41586-023-06291-2.pdf) | `Medicine/clinical_ai_llms/[2212.13138v1] Large Language Models Encode Clinical Knowledge.html` |
| 2023 | Large Language Models Encode Clinical Knowledge | 7699 | [DOI](https://doi.org/10.48550/arXiv.2212.13138) · [OA](https://www.nature.com/articles/s41586-023-06291-2.pdf) | `Medicine/clinical_ai_llms/[2212.13138] Large Language Models Encode Clinical Knowledge.html` |
| 2016 | Deep Neural Networks for YouTube Recommendations | 5224 | [DOI](https://doi.org/10.1145/2959100.2959190) · [OA](https://dl.acm.org/ft_gateway.cfm?id=2959190&type=pdf) | `DL/Deep Neural Networks for YouTube Recommendations.pdf` |
| 2024 | Segment anything in medical images | 4951 | [DOI](https://doi.org/10.1038/s41467-024-44824-z) · [OA](https://www.nature.com/articles/s41467-024-44824-z.pdf) · [code](https://github.com/bowang-lab/MedSAM) | `Medicine/medical_imaging/Segment anything in medical images _ Nature Communications.html` |
| 2024 | From Local to Global: A Graph RAG Approach to Query-Focused Summarization | 3976 | [DOI](https://arxiv.org/abs/2404.16130v1) · [OA](https://arxiv.org/pdf/2404.16130) · [code](https://github.com/neo4j/NaLLM) | `LLM/From Local to Global_ A Graph RAG Approach to Query-Focused Summarization.html` |
| 2020 | A Deep Learning Approach to Antibiotic Discovery | 3230 | [DOI](https://doi.org/10.1016/j.cell.2020.01.021) · [OA](https://www.cell.com/article/S0092867420301021/pdf) · [code](https://github.com/chemprop/chemprop) | `Medicine/_orphaned_assets/A Deep Learning Approach to Antibiotic Discovery - ScienceDirect_files` |
| 2020 | A Deep Learning Approach to Antibiotic Discovery | 3230 | [DOI](https://doi.org/10.1016/j.cell.2020.01.021) · [OA](https://www.cell.com/article/S0092867420301021/pdf) · [code](https://github.com/swansonk14/chemprop) | `Chemistry/A Deep Learning Approach to Antibiotic Discovery - ScienceDirect.html` |
| 2023 | Scientific discovery in the age of artificial intelligence | 3044 | [DOI](https://doi.org/10.1038/s41586-023-06221-2) | `Medicine/drug_discovery/Scientific discovery in the age of artificial intelligence _ Nature.html` |
| 2023 | Scientific discovery in the age of artificial intelligence | 3044 | [DOI](https://doi.org/10.1038/s41586-023-06221-2) | `DL/Scientific discovery in the age of artificial intelligence _ Nature.html` |
| 2023 | Pythia: A Suite for Analyzing Large Language Models Across Training and Scaling | 2561 | [DOI](https://arxiv.org/abs/2304.01373) · [OA](https://proceedings.mlr.press/v202/biderman23a/biderman23a.pdf) · [code](https://github.com/EleutherAI/pythia) | `LLM/[2304.01373] Pythia_ A Suite for Analyzing Large Language Models Across Training and Scaling.html` |
| 2023 | Mathematical discoveries from program search with large language models | 2537 | [DOI](https://doi.org/10.1038/s41586-023-06924-6) · [OA](https://www.nature.com/articles/s41586-023-06924-6_reference.pdf) · [code](https://github.com/google-deepmind/funsearch) | `LLM/Mathematical discoveries from program search with large language models _ Nature.html` |
