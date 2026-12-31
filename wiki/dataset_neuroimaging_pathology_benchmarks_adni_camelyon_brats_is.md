# Neuroimaging & Pathology Benchmarks (ADNI / CAMELYON / BraTS / ISIC / PanNuke)

- **Pillar & Stage:** Basics of Machine Learning · **3. Representation AI** (`dataset`) · **Grounded Works:** **12**
- **Core Question:** How do neural networks learn DNA, protein & tissue representations?
- **What It Addresses:** Benchmark & reference resource anchoring 'Medical Vision & OOD Generalization'.
- **First-Principles Mechanism:** Canonical benchmark/atlas referenced by 12 works, anchored to 'Medical Vision & OOD Generalization'.
- **Top Source Folders:** `Medicine` (4), `Alzheimers` (2), `Pathology` (2), `GD_Root` (1), `MZ1` (1), `Myeloma` (1), `Biomarker` (1)

## Verbatim Evidence & Citations

> "<h3>Abstract</h3> <p>Building trustworthy and transparent image-based medical AI systems requires the ability to interrogate data and models at all stages of the development pipeline: from training models to post-deployment monitoring."
> — [Fostering transparent medical image AI via an image-text foundation model grounded in medical literature](https://doi.org/10.1101/2023.06.07.23291119) (Chanwoo Kim et al., 2024) · `OpenAlex Abstract` · local: `Medicine/clinical_ai_llms/Fostering transparent medical image AI via an image-text foundation model grounded in medical literature _ medRxiv.html`

> "2, FEBRUARY 2023 Graph Transformer Geometric Learning of Brain Networks Using Multimodal MR Images for Brain Age Estimation Hongjie Cai ,YueGao , Member, IEEE, and Manhua Liu , Member, IEEE Abstract— Brain age is considered as an important biomarker for detecting aging-related diseases such as Alzheimer’s Disease (AD)."
> — [Graph Transformer Geometric Learning of Brain Networks Using Multimodal MR Images for Brain Age Estimation](https://doi.org/10.1109/TMI.2022.3222093) (Hongjie Cai et al., 2023) · `Abstract` · local: `Graph_Transformer_Geometric_Learning_of_Brain_Networks_Using_Multimodal_MR_Images_for_Brain_Age_Estimation.pdf`

> "Here we report a general framework for model auditing that combines insights from medical experts with a highly expressive form of explainable artificial intelligence."
> — [Auditing the inference processes of medical-image classifiers by leveraging generative AI and the expertise of physicians](https://doi.org/10.1038/s41551-023-01160-9) (DeGrave, Alex J. et al., 2023) · `OpenAlex Abstract` · local: `Medicine/oncology_immunology/Auditing the inference processes of medical-image classifiers by leveraging generative AI and the expertise of physicians _ Nature Biomedical Engineering.html`

> "Although clock models based on amyloid and tau positron emission tomography have shown promise in predicting the onset of AD symptoms, a model based on plasma biomarkers would be more accessible."
> — [Predicting onset of symptomatic Alzheimerʼs disease with plasma p-tau217 clocks](https://doi.org/10.1038/s41591-026-04206-y) (Petersen, Kellen K. et al., 2026) · `OpenAlex Abstract` · local: `Alzheimers/Predicting onset of symptomatic Alzheimerʼs disease with plasma p-tau217 clocks _ Nature Medicine.html`

> "Our approach, which integrates physics-informed constraints within a VAE-GAN framework, holds the potential to improve the precision of biomarker detection while providing interpretable insights into the biological mechanisms driving neurodegeneration."
> — [Generative mass spectrometry via physics-informed machine learning: A framework for biomarker discovery in neurodegenerative diseases](https://doi.org/10.1016/j.ijms.2025.117551) (Hadja Fatima Tbahriti, 2025) · `PDF Page 1` · local: `MZ1/1-s2.0-S1387380625001551-main.pdf`

> "🧠 High-Level Summary of the Study This paper introduces a hybrid machine learning framework that: Combines generative models (VAE + GAN) with physics-based constraints that reflect real mass spectrometry (MS) behavior (e.g., mass conservation, isotope patterns, fragmenta"
> — [ChatGPT](https://chatgpt.com/c/693d41a1-f9dc-832f-adbf-b66abb68d40a) · `Body text` · local: `Myeloma/Generative mass spectrometry procedure.html`

> "Contribute to animesh/Awesome-Medical-Dataset development by creating an account on GitHub."
> — [animesh/Awesome-Medical-Dataset: Collection of awesome medical dataset resources.](https://github.com/animesh/Awesome-Medical-Dataset) · `Abstract` · local: `Medicine/medical_imaging/animesh_Awesome-Medical-Dataset_ Collection of awesome medical dataset resources..html`

> "| | [`cell_segmentation_microscopy/`](Pathology/cell_segmentation_microscopy) | 13 | Cell and nuclei segmentation, microscopy foundation models (CellSAM, micro-sam, COIN, PanNuke, scPortrait, SubCell, NimbusImage)."
> — [Pathology Knowledge Base — Verified Literature Summary & Reproducibility Guide](https://www.nature.com/articles/s41586-021-03512-4) · `Summary` · local: `Pathology/PATHOLOGY_LITERATURE_SUMMARY.md`

> "It has become critical to explore how machine learning and speciﬁcally deep learning methods can be exploited to analyse healthcare data. A major limitation of existing methods has been the focus on grid-like data; however, the structure of physiological recordings are often irregular and unordered which makes it difﬁcult to conceptualise them as a matrix."
> — [Graph-Based Deep Learning for Medical Diagnosis and Analysis: Past, Present and Future](https://arxiv.org/abs/2105.13137v1) (David Ahmedt-Aristizabal et al., 2021) · `Abstract` · local: `Medicine/medical_imaging/Graph-Based Deep Learning for Medical.pdf`

> "An open-source UNet-based pipeline for nuclei segmentation in histopathology images using the PanNuke dataset. It features an interactive web app for easy data visualization and handling, making AI tools accessible even for non-experts."
> — [animesh/pannuke-segmentation: An open-source UNet-based pipeline for nuclei segmentation in histopathology images using the PanNuke dataset. It features an interactive web app for easy data visualization and handling, making AI tools accessible even for non-experts. This project provides a foundation for training and exploring histopathology data.](https://github.com/animesh/pannuke-segmentation) · `Abstract` · local: `Pathology/cell_segmentation_microscopy/animesh_pannuke-segmentation_ An open-source UNet-based pipeline for nuclei segmentation in histopathology images using the PanNuke dataset. It features an interactive web app for easy data visualization and handling, m.html`

## Top Grounded Literature & Code

| Year | Title | Citations | Verified Source / OA / Code | Local Path |
| :--- | :--- | ---: | :--- | :--- |
| 2024 | Fostering transparent medical image AI via an image-text foundation model grounded in | 204 | [DOI](https://doi.org/10.1101/2023.06.07.23291119) · [OA](https://doi.org/10.1038/s41591-024-02887-x) · [code](https://github.com/mattgroh/fitzpatrick17k) | `Medicine/clinical_ai_llms/Fostering transparent medical image AI via an image-text foundation model grounded in medical literature _ medRxiv.html` |
| 2023 | Graph Transformer Geometric Learning of Brain Networks Using Multimodal MR Images for | 116 | [DOI](https://doi.org/10.1109/TMI.2022.3222093) | `Graph_Transformer_Geometric_Learning_of_Brain_Networks_Using_Multimodal_MR_Images_for_Brain_Age_Estimation.pdf` |
| 2023 | Auditing the inference processes of medical-image classifiers by leveraging generativ | 83 | [DOI](https://doi.org/10.1038/s41551-023-01160-9) · [OA](https://www.medrxiv.org/content/medrxiv/early/2023/05/16/2023.05.12.23289878.full.pdf) · [code](https://github.com/mattgroh/fitzpatrick17k) | `Medicine/oncology_immunology/Auditing the inference processes of medical-image classifiers by leveraging generative AI and the expertise of physicians _ Nature Biomedical Engineering.html` |
| 2026 | Predicting onset of symptomatic Alzheimerʼs disease with plasma p-tau217 clocks | 66 | [DOI](https://doi.org/10.1038/s41591-026-04206-y) · [code](https://github.com/WashUFluidBiomarkers/plasma_ptau217_time) | `Alzheimers/Predicting onset of symptomatic Alzheimerʼs disease with plasma p-tau217 clocks _ Nature Medicine.html` |
| 2025 | Generative mass spectrometry via physics-informed machine learning: A framework for b | 1 | [DOI](https://doi.org/10.1016/j.ijms.2025.117551) | `MZ1/1-s2.0-S1387380625001551-main.pdf` |
| - | ChatGPT | 0 | [source](https://chatgpt.com/c/693d41a1-f9dc-832f-adbf-b66abb68d40a) | `Myeloma/Generative mass spectrometry procedure.html` |
| - | animesh/Awesome-Medical-Dataset: Collection of awesome medical dataset resources. | 0 | [source](https://github.com/animesh/Awesome-Medical-Dataset) · [code](https://github.com/animesh/Awesome-Medical-Dataset) | `Medicine/medical_imaging/animesh_Awesome-Medical-Dataset_ Collection of awesome medical dataset resources..html` |
| - | Pathology Knowledge Base — Verified Literature Summary & Reproducibility Guide | 0 | [source](https://www.nature.com/articles/s41586-021-03512-4) · [code](https://github.com/mahmoodlab/TOAD) | `Pathology/PATHOLOGY_LITERATURE_SUMMARY.md` |
| 2021 | Graph-Based Deep Learning for Medical Diagnosis and Analysis: Past, Present and Futur | 0 | [DOI](https://arxiv.org/abs/2105.13137v1) | `Medicine/medical_imaging/Graph-Based Deep Learning for Medical.pdf` |
| - | animesh/pannuke-segmentation: An open-source UNet-based pipeline for nuclei segmentat | 0 | [source](https://github.com/animesh/pannuke-segmentation) · [code](https://github.com/animesh/pannuke-segmentation) | `Pathology/cell_segmentation_microscopy/animesh_pannuke-segmentation_ An open-source UNet-based pipeline for nuclei segmentation in histopathology images using the PanNuke dataset. It features an interactive web app for easy data visualization and handling, m.html` |
| 2024 | Trustworthy Enhanced Multi-view Multi-modal | 0 | [DOI](https://arxiv.org/abs/2406.14977v1) · [code](https://github.com/Yaolab-fantastic/TMM) | `Alzheimers/2406.14977v1.pdf` |
| - | TADPOLE - Grand Challenge | 0 | [source](https://tadpole.grand-challenge.org/Data/) · [code](https://github.com/noxtoby/TADPOLE) | `Biomarker/Data - TADPOLE - Grand Challenge.html` |
