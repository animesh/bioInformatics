# Chest X-Ray Benchmarks (CheXpert / NIH / PadChest)

- **Pillar & Stage:** Basics of Machine Learning · **3. Representation AI** (`dataset`) · **Grounded Works:** **9**
- **Core Question:** How do neural networks learn DNA, protein & tissue representations?
- **What It Addresses:** Benchmark & reference resource anchoring 'Medical Vision & OOD Generalization'.
- **First-Principles Mechanism:** Canonical benchmark/atlas referenced by 9 works, anchored to 'Medical Vision & OOD Generalization'.
- **Top Source Folders:** `Medicine` (9)

## Verbatim Evidence & Citations

> "Yet, the availability of large-scale unannotated data provides opportunities for the development of better machine-learning models."
> — [Self-supervised learning in medicine and healthcare](https://doi.org/10.1038/s41551-022-00914-1) (Krishnan, Rayan et al., 2022) · `OpenAlex Abstract` · local: `Medicine/ehr_digital_health/Self-supervised learning in medicine and healthcare _ Nature Biomedical Engineering.html`

> "To overcome these limitations, we have developed Ark+, a foundation model applied to chest radiography and pretrained by cyclically accruing and reusing the knowledge from heterogeneous expert labels in numerous datasets. Ark+ excels in diagnosing thoracic diseases."
> — [A fully open AI foundation model applied to chest radiography](https://doi.org/10.1038/s41586-025-09079-8) (Ma, DongAo et al., 2025) · `OpenAlex Abstract` · local: `Medicine/clinical_ai_llms/A fully open AI foundation model applied to chest radiography _ Nature.html`

> "Here we show a cooperative framework, Generalist–Specialist Collaboration (GSCo), that synergistically combines a powerful generalist model with lightweight specialists. In this framework, specialists provide expert guidance, such as diagnostic predictions and visually similar clinical cases, as contextual information to the generalist, which then makes a final diagnosis."
> — [Towards generalizable AI in medicine via Generalist–Specialist Collaboration](https://doi.org/10.1038/s41551-026-01653-3) (He, Sunan et al., 2026) · `OpenAlex Abstract` · local: `Medicine/clinical_ai_llms/Towards generalizable AI in medicine via Generalist–Specialist Collaboration _ Nature Biomedical Engineering.html`

> "This dataset, Collab-CXR, provides a unique resource to study human-AI collaboration in chest X-ray interpretation. We present experimentally generated data from 227 professional radiologists who assessed 324 historical cases under varying information conditions: with and without AI assistance, and with and without clinical history."
> — [A Dataset for Understanding Radiologist-Artificial Intelligence Collaboration](https://doi.org/10.1038/s41597-025-05054-0) (Moehring, Alex et al., 2025) · `OpenAlex Abstract` · local: `Medicine/medical_imaging/A Dataset for Understanding Radiologist-Artificial Intelligence Collaboration _ Scientific Data.html`

> "Install Learn Introduction New to TensorFlow?"
> — [chexpert | TensorFlow Datasets](https://www.tensorflow.org/datasets/catalog/chexpert) · `Body text` · local: `Medicine/medical_imaging/chexpert  _  TensorFlow Datasets.html`

> "TorchXRayVision: A library of chest X-ray datasets and models. - fuzzyLife/torchxrayvision: TorchXRayVision: A library of chest X-ray datasets and models."
> — [fuzzyLife/torchxrayvision: TorchXRayVision: A library of chest X-ray datasets and models.](https://github.com/fuzzyLife/torchxrayvision) · `Abstract` · local: `Medicine/medical_imaging/fuzzyLife_torchxrayvision_ TorchXRayVision_ A library of chest X-ray datasets and models..html`

> "It has become critical to explore how machine learning and speciﬁcally deep learning methods can be exploited to analyse healthcare data. A major limitation of existing methods has been the focus on grid-like data; however, the structure of physiological recordings are often irregular and unordered which makes it difﬁcult to conceptualise them as a matrix."
> — [Graph-Based Deep Learning for Medical Diagnosis and Analysis: Past, Present and Future](https://arxiv.org/abs/2105.13137v1) (David Ahmedt-Aristizabal et al., 2021) · `Abstract` · local: `Medicine/medical_imaging/Graph-Based Deep Learning for Medical.pdf`

> "We’re on a journey to advance and democratize artificial intelligence through open source and open science."
> — [google/medgemma-4b-it · Hugging Face](https://huggingface.co/google/medgemma-4b-it) · `Abstract` · local: `Medicine/medical_imaging/google_medgemma-4b-it · Hugging Face.html`

> "Model Zoo ViLMedic hosts a zoo of pretrained models."
> — [Custom](https://github.com/animesh/vilmedic) · `GitHub README` · local: `Medicine/clinical_ai_llms/animesh_vilmedic_ ViLMedic (Vision-and-Language medical research) is a modular framework for vision and language multimodal research in the medical field.html`

## Top Grounded Literature & Code

| Year | Title | Citations | Verified Source / OA / Code | Local Path |
| :--- | :--- | ---: | :--- | :--- |
| 2022 | Self-supervised learning in medicine and healthcare | 789 | [DOI](https://doi.org/10.1038/s41551-022-00914-1) | `Medicine/ehr_digital_health/Self-supervised learning in medicine and healthcare _ Nature Biomedical Engineering.html` |
| 2025 | A fully open AI foundation model applied to chest radiography | 118 | [DOI](https://doi.org/10.1038/s41586-025-09079-8) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC13657249/pdf/nihms-2213088.pdf) · [code](https://github.com/SwinTransformer/storage) | `Medicine/clinical_ai_llms/A fully open AI foundation model applied to chest radiography _ Nature.html` |
| 2026 | Towards generalizable AI in medicine via Generalist–Specialist Collaboration | 65 | [DOI](https://doi.org/10.1038/s41551-026-01653-3) · [OA](https://arxiv.org/pdf/2404.15127) · [code](https://github.com/sunanhe/MedDr) | `Medicine/clinical_ai_llms/Towards generalizable AI in medicine via Generalist–Specialist Collaboration _ Nature Biomedical Engineering.html` |
| 2025 | A Dataset for Understanding Radiologist-Artificial Intelligence Collaboration | 12 | [DOI](https://doi.org/10.1038/s41597-025-05054-0) · [OA](https://www.nature.com/articles/s41597-025-05054-0.pdf) · [code](https://github.com/mit-econ-ai/radiology_ai_data) | `Medicine/medical_imaging/A Dataset for Understanding Radiologist-Artificial Intelligence Collaboration _ Scientific Data.html` |
| - | chexpert \| TensorFlow Datasets | 0 | [source](https://www.tensorflow.org/datasets/catalog/chexpert) · [code](https://github.com/tensorflow/datasets) | `Medicine/medical_imaging/chexpert  _  TensorFlow Datasets.html` |
| - | fuzzyLife/torchxrayvision: TorchXRayVision: A library of chest X-ray datasets and mod | 0 | [source](https://github.com/fuzzyLife/torchxrayvision) · [code](https://github.com/fuzzyLife/torchxrayvision) | `Medicine/medical_imaging/fuzzyLife_torchxrayvision_ TorchXRayVision_ A library of chest X-ray datasets and models..html` |
| 2021 | Graph-Based Deep Learning for Medical Diagnosis and Analysis: Past, Present and Futur | 0 | [DOI](https://arxiv.org/abs/2105.13137v1) | `Medicine/medical_imaging/Graph-Based Deep Learning for Medical.pdf` |
| - | google/medgemma-4b-it · Hugging Face | 0 | [source](https://huggingface.co/google/medgemma-4b-it) · [code](https://huggingface.co/google/medgemma-4b-it) | `Medicine/medical_imaging/google_medgemma-4b-it · Hugging Face.html` |
| - | Custom | 0 | [source](https://github.com/animesh/vilmedic) · [code](https://github.com/animesh/vilmedic) | `Medicine/clinical_ai_llms/animesh_vilmedic_ ViLMedic (Vision-and-Language medical research) is a modular framework for vision and language multimodal research in the medical field.html` |
