# MIMIC & PhysioNet Clinical Databases

- **Pillar & Stage:** Basics of Machine Learning · **5. Clinical & Agentic AI** (`dataset`) · **Grounded Works:** **37**
- **Core Question:** How do predictive models, drug ML & LLMs guide decisions?
- **What It Addresses:** Benchmark & reference resource anchoring 'Biomarkers, Risk & Drug Discovery ML'.
- **First-Principles Mechanism:** Canonical benchmark/atlas referenced by 37 works, anchored to 'Biomarkers, Risk & Drug Discovery ML'.
- **Top Source Folders:** `Medicine` (34), `ML` (1), `Colab Notebooks` (1), `trove` (1)

## Verbatim Evidence & Citations

> "We evaluate BioGPT on six biomedical natural language processing tasks and demonstrate that our model outperforms previous models on most tasks. Especially, we get 44.98%, 38.42% and 40.76% F1 score on BC5CDR, KD-DTI and DDI end-to-end relation extraction tasks, respectively, and 78.2% accuracy on PubMedQA, creating a new record."
> — [BioGPT: generative pre-trained transformer for biomedical text generation and mining](https://doi.org/10.1093/bib/bbac409) (Renqian Luo et al., 2022) · `OpenAlex Abstract` · local: `Medicine/clinical_ai_llms/biogpt.pdf`

> "Our model provides individualized and clinically interpretable treatment decisions for sepsis that could improve patient outcomes. A reinforcement learning agent, the AI Clinician, can assist physicians by providing individualized and clinically interpretable treatment decisions to improve patient outcomes."
> — [The Artificial Intelligence Clinician learns optimal treatment strategies for sepsis in intensive care](https://doi.org/10.1038/s41591-018-0213-5) (Komorowski, Matthieu et al., 2018) · `OpenAlex Abstract` · local: `Medicine/ehr_digital_health/The Artificial Intelligence Clinician learns optimal treatment strategies for sepsis in intensive care _ Nature Medicine.html`

> "AMIE demonstrated greater diagnostic accuracy and superior performance on 30 out of 32 axes according to the specialist physicians and 25 out of 26 axes according to the patient-actors. Our research has several limitations and should be interpreted with caution."
> — [Towards conversational diagnostic artificial intelligence](https://doi.org/10.1038/s41586-025-08866-7) (Tu, Tao et al., 2025) · `OpenAlex Abstract` · local: `Medicine/clinical_ai_llms/Towards conversational diagnostic artificial intelligence _ Nature.html`

> "We show that this framework can consistently and robustly produce models that outperform similar single-source approaches across various healthcare demonstrations (by 6-33%), including 10 distinct chest pathology diagnoses, along with length-of-stay and 48-hour mortality predictions."
> — [Integrated multimodal artificial intelligence framework for healthcare applications](https://doi.org/10.48550/arXiv.2202.12998) (Soenksen, Luis R. et al., 2022) · `OpenAlex Abstract` · local: `Medicine/ehr_digital_health/[2202.12998] Integrated multimodal artificial intelligence framework for healthcare applications.html`

> "<p>The application of AI to medical image interpretation tasks has largely been limited to the identification of a handful of individual pathologies. In contrast, the generation of complete narrative radiology reports more closely matches how radiologists communicate diagnostic information in clinical workflows."
> — [Evaluating Progress in Automatic Chest X-Ray Radiology Report Generation](https://doi.org/10.1101/2022.08.30.22279318) (Feiyang Yu et al., 2023) · `OpenAlex Abstract` · local: `Medicine/medical_imaging/Evaluating Progress in Automatic Chest X-Ray Radiology Report Generation _ medRxiv.html`

> "Although recent advances in scaling large language models (LLMs) have resulted in improvements on many NLP tasks, it remains unclear whether these models trained primarily with general web text are the right tool in highly specialized, safety critical domains such as clinical text. Recent results have suggested that LLMs encode a surprising amount of medical knowledge."
> — [Do We Still Need Clinical Language Models?](https://arxiv.org/abs/2302.08091) (Lehman, Eric et al., 2023) · `OpenAlex Abstract` · local: `Medicine/clinical_ai_llms/[2302.08091] Do We Still Need Clinical Language Models_.html`

> "Our work not only advances rare disease diagnosis but also demonstrates how the latest powerful large-language-model-driven agentic systems can reshape current clinical workflows."
> — [An agentic system for rare disease diagnosis with traceable reasoning](https://doi.org/10.1038/s41586-025-10097-9) (Zhao, Weike et al., 2026) · `OpenAlex Abstract` · local: `Medicine/ehr_digital_health/An agentic system for rare disease diagnosis with traceable reasoning _ Nature.html`

> "A large language model artificial intelligence agent operating in a sandboxed electronic health record system can autonomously&nbsp;take patient histories, order tests, interpret findings, diagnose conditions and propose treatments, outperforming experienced clinicians while adhering to safety standards and clinical guidelines."
> — [Towards autonomous medical artificial intelligence agents](https://doi.org/10.1038/s41586-026-10675-5) (Ferber, Dyke et al., 2026) · `OpenAlex Abstract` · local: `Medicine/ehr_digital_health/Towards autonomous medical artificial intelligence agents _ Nature.html`

> "We have advanced the previously demonstrated diagnostic capabilities of the Articulate Medical Intelligence Explorer (AMIE)1–3 using a new large-language-model-based agentic system optimized for multivisit clinical management and dialogue."
> — [Towards conversational artificial intelligence for disease management](https://doi.org/10.1038/s41586-026-10764-5) (Liévin, Valentin et al., 2026) · `OpenAlex Abstract` · local: `Medicine/clinical_ai_llms/Towards conversational artificial intelligence for disease management _ Nature.html`

> "Here we show a cooperative framework, Generalist–Specialist Collaboration (GSCo), that synergistically combines a powerful generalist model with lightweight specialists. In this framework, specialists provide expert guidance, such as diagnostic predictions and visually similar clinical cases, as contextual information to the generalist, which then makes a final diagnosis."
> — [Towards generalizable AI in medicine via Generalist–Specialist Collaboration](https://doi.org/10.1038/s41551-026-01653-3) (He, Sunan et al., 2026) · `OpenAlex Abstract` · local: `Medicine/clinical_ai_llms/Towards generalizable AI in medicine via Generalist–Specialist Collaboration _ Nature Biomedical Engineering.html`

## Top Grounded Literature & Code

| Year | Title | Citations | Verified Source / OA / Code | Local Path |
| :--- | :--- | ---: | :--- | :--- |
| 2022 | BioGPT: generative pre-trained transformer for biomedical text generation and mining | 2047 | [DOI](https://doi.org/10.1093/bib/bbac409) · [OA](https://arxiv.org/pdf/2210.10341) | `Medicine/clinical_ai_llms/biogpt.pdf` |
| 2018 | The Artificial Intelligence Clinician learns optimal treatment strategies for sepsis  | 1827 | [DOI](https://doi.org/10.1038/s41591-018-0213-5) | `Medicine/ehr_digital_health/The Artificial Intelligence Clinician learns optimal treatment strategies for sepsis in intensive care _ Nature Medicine.html` |
| 2025 | Towards conversational diagnostic artificial intelligence | 1113 | [DOI](https://doi.org/10.1038/s41586-025-08866-7) · [OA](https://www.nature.com/articles/s41586-025-08866-7.pdf) · [code](https://github.com/Shivanshu-Gupta/web-scrapers) | `Medicine/clinical_ai_llms/Towards conversational diagnostic artificial intelligence _ Nature.html` |
| 2022 | Integrated multimodal artificial intelligence framework for healthcare applications | 557 | [DOI](https://doi.org/10.48550/arXiv.2202.12998) · [OA](https://www.nature.com/articles/s41746-022-00689-4.pdf) · [code](https://github.com/lrsoenksen/haim) | `Medicine/ehr_digital_health/[2202.12998] Integrated multimodal artificial intelligence framework for healthcare applications.html` |
| 2023 | Evaluating Progress in Automatic Chest X-Ray Radiology Report Generation | 415 | [DOI](https://doi.org/10.1101/2022.08.30.22279318) · [OA](https://www.cell.com/article/S2666389923001575/pdf) · [code](https://github.com/stanfordmlgroup/CheXbert) | `Medicine/medical_imaging/Evaluating Progress in Automatic Chest X-Ray Radiology Report Generation _ medRxiv.html` |
| 2023 | Do We Still Need Clinical Language Models? | 219 | [DOI](https://arxiv.org/abs/2302.08091) · [OA](https://proceedings.mlr.press/v209/eric23a/eric23a.pdf) | `Medicine/clinical_ai_llms/[2302.08091] Do We Still Need Clinical Language Models_.html` |
| 2026 | An agentic system for rare disease diagnosis with traceable reasoning | 210 | [DOI](https://doi.org/10.1038/s41586-025-10097-9) · [OA](https://www.nature.com/articles/s41586-025-10097-9.pdf) · [code](https://github.com/xiaohaomao/timgroup_disease_diagnosis) | `Medicine/ehr_digital_health/An agentic system for rare disease diagnosis with traceable reasoning _ Nature.html` |
| 2026 | Towards autonomous medical artificial intelligence agents | 96 | [DOI](https://doi.org/10.1038/s41586-026-10675-5) · [code](https://github.com/Dyke-F/MIRA) | `Medicine/ehr_digital_health/Towards autonomous medical artificial intelligence agents _ Nature.html` |
| 2026 | Towards conversational artificial intelligence for disease management | 81 | [DOI](https://doi.org/10.1038/s41586-026-10764-5) · [code](https://github.com/google-health/rxqa) | `Medicine/clinical_ai_llms/Towards conversational artificial intelligence for disease management _ Nature.html` |
| 2026 | Towards generalizable AI in medicine via Generalist–Specialist Collaboration | 65 | [DOI](https://doi.org/10.1038/s41551-026-01653-3) · [OA](https://arxiv.org/pdf/2404.15127) · [code](https://github.com/sunanhe/MedDr) | `Medicine/clinical_ai_llms/Towards generalizable AI in medicine via Generalist–Specialist Collaboration _ Nature Biomedical Engineering.html` |
| 2024 | Automated Identification of Heart Failure with Reduced Ejection Fraction using Deep L | 45 | [DOI](https://doi.org/10.1101/2023.09.10.23295315) · [OA](https://doi.org/10.1016/j.jchf.2024.08.012) | `Medicine/ehr_digital_health/Automated Identification of Heart Failure with Reduced Ejection Fraction using Deep Learning-based Natural Language Processing _ medRxiv.html` |
| 2025 | Multimodal Medical Code Tokenizer | 33 | [DOI](https://arxiv.org/abs/2502.04397) · [OA](https://raw.githubusercontent.com/mlresearch/v267/main/assets/su25b/su25b.pdf) | `Medicine/ehr_digital_health/[2502.04397] Multimodal Medical Code Tokenizer.html` |
| 2021 | QIAI at MEDIQA 2021: Multimodal Radiology Report Summarization | 23 | [DOI](https://doi.org/10.18653/v1/2021.bionlp-1.33) · [OA](https://aclanthology.org/2021.bionlp-1.33.pdf) · [code](https://github.com/mlmed/torchxrayvision) | `Medicine/clinical_ai_llms/xRayDL.pdf` |
| 2025 | What makes clinical machine learning fair? A practical ethics framework | 22 | [DOI](https://doi.org/10.1371/journal.pdig.0000728) · [code](https://github.com/ratschlab/famews) | `Medicine/ehr_digital_health/What makes clinical machine learning fair_ A practical ethics framework _ PLOS Digital Health.html` |
| 2026 | Memorization in large language models in medicine prevalence characteristics and impl | 18 | [DOI](https://doi.org/10.1038/s41467-026-73779-6) · [OA](https://www.nature.com/articles/s41467-026-73779-6_reference.pdf) · [code](https://github.com/Yale-BIDS-Chen-Lab/llm_memorization) | `Medicine/clinical_ai_llms/Memorization in large language models in medicine prevalence characteristics and implications _ Nature Communications.html` |
