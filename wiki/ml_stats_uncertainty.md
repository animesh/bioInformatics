# Missing Data, FDR & Calibration

- **Pillar & Stage:** Basics of Machine Learning · **2. Statistical Rigor** (`idea`) · **Grounded Works:** **1544**
- **Core Question:** How do we handle missingness, multiple testing & uncertainty?
- **What It Addresses:** Non-random missingness (MNAR), multiple hypothesis testing across 20,000 features, underpowered cohorts & uncalibrated probabilities cause generalization failure.
- **First-Principles Mechanism:** Hierarchical Bayesian priors, informative missingness models, Benjamini-Hochberg FDR/q-value control & sample-size power theory calibrate statistical inference.
- **Top Source Folders:** `Statistics` (274), `bayes` (120), `probability` (111), `Medicine` (61), `NA` (60), `variants` (59), `causal` (55), `Colab Notebooks` (47)

## Inter-Concept Scientific Connections

### Upstream Inputs & Calibrations
- `← co-addressed with` **[Reproducible Pipelines & FAIR Data](./ml_data_engineering.md)** — Empirically coupled across 102 co-addressed papers and 20 cross-concept citations. (*102 co-addressed papers · 20 cross-citations*)
- `← cleans for` **[Noise, Batch & Compositional Bias](./ml_noise_bias.md)** — Batch and compositional normalization removes technical nuisance before error calibration. (*74 co-addressed papers · 17 cross-citations*)

### Downstream Applications & Effects
- `→ models MNAR` **[Proteome & Translation Dynamics](./bio_proteome_quant.md)** — Left-censored missingness and peptide FDR control safeguard proteomics quantification. (*108 co-addressed papers · 84 cross-citations*)
- `→ co-addressed with` **[Cell Identity, Lineage & Plasticity](./bio_cell_states.md)** — Empirically coupled across 95 co-addressed papers and 41 cross-concept citations. (*95 co-addressed papers · 41 cross-citations*)
- `→ co-addressed with` **[Brain, Neural Circuits & Behavior](./bio_neurobiology.md)** — Empirically coupled across 83 co-addressed papers and 13 cross-concept citations. (*83 co-addressed papers · 13 cross-citations*)
- `→ bounds` **[Causal Inference & Counterfactuals](./ml_causal_inference.md)** — Power calculations and hierarchical priors quantify finite-sample uncertainty in causal models. (*84 co-addressed papers · 4 cross-citations*)
- `→ controls FDR` **[Chromatin, Enhancers & Splicing](./bio_gene_regulation.md)** — Multiple-testing q-values and mixed models prevent false eQTL/sQTL and differential splicing hits. (*61 co-addressed papers · 16 cross-citations*)
- `→ co-addressed with` **[Complex Traits, Rare Disease & Aging](./bio_complex_aging.md)** — Empirically coupled across 67 co-addressed papers and 10 cross-concept citations. (*67 co-addressed papers · 10 cross-citations*)
- `→ prevents overfit` **[Biomarkers, Risk & Drug Discovery ML](./ml_clinical_prediction.md)** — Strict calibration and competing-risk bounds ensure TRIPOD+AI risk models generalize. (*55 co-addressed papers · 19 cross-citations*)
- `→ benchmarks trust` **[Clinical LLMs, Explainability & Agents](./ml_reasoning_agents.md)** — Confidence calibration and statistical benchmarks govern safe medical LLM evaluation. (*40 co-addressed papers · 7 cross-citations*)
- `→ calibrates` **[Sequence & 3D Foundation Models](./ml_sequence_structure_ai.md)** — Calibrated uncertainty and FDR filtering safeguard deep biological sequence/structure training. (*19 co-addressed papers · 1 cross-citations*)

## Verbatim Evidence & Citations

> "# nf-core/rnaseq: Citations ## [nf-core](https://pubmed.ncbi.nlm.nih.gov/32055031/) > Ewels PA, Peltzer A, Fillinger S, Patel H, Alneberg J, Wilm A, Garcia MU, Di Tommaso P, Nahnsen S. The nf-core framework for community-curated bioinformatics pipelines."
> — [nf-core/rnaseq: Citations](https://doi.org/10.1038/s41587-020-0439-x) (Philip Ewels et al., 2020) · `Summary` · local: `mhcquant/CITATIONS.md`

> "In this article, the authors provide guidance on how to calculate the sample size required to develop a clinical prediction model.</p>"
> — [Calculating the sample size required for developing a clinical prediction model](https://doi.org/10.1136/bmj.m441) (Richard D Riley et al., 2020) · `OpenAlex Abstract` · local: `sample/Calculating the sample size required for developing a clinical prediction model _ The BMJ.html`

> "The key aim of a sample size justification for such studies is to explain how the collected data is expected to provide valuable information given the inferential goals of the researcher."
> — [Sample Size Justification](https://doi.org/10.1525/collabra.33267) (Lakens, Daniël, 2022) · `Abstract` · local: `Statistics/Sample Size Justification _ Collabra_ Psychology _ University of California Press.html`

> "Redefine statistical significance We propose to change the default P-value threshold for statistical significance from 0.05 to 0.005 for claims of new discoveries."
> — [Redefine statistical significance](https://doi.org/10.1038/s41562-017-0189-z) (Daniel J. Benjamin, 2017) · `PDF Page 1` · local: `causal/[Nature Human Behaviour 2017-sep 01 vol. 2 iss. 1] Benjamin, Daniel J._ Berger, James O._ Johannesson, Magnus_ Nose - Redefine statistical significance (2017) [10.1038_s41562-017-0189-z] - libgen.li.pdf`

> "We introduce a statistical model for microarray gene expression data that comprises data calibration, the quantification of differential expression, a"
> — [Variance stabilization applied to microarray data calibration and to the quantification of differential expression](https://doi.org/10.1093/bioinformatics/18.suppl_1.S96) (Huber, Wolfgang et al., 2002) · `OpenAlex Abstract` · local: `Batch/Variance stabilization applied to microarray data calibration and to the quantification of differential expression _ Bioinformatics _ Oxford Academic.html`

> "Whilst LMMs offer a flexible approach to modelling a broad range of data types, ecological data are often complex and require complex model structures, and the fitting and interpretation of such models is not always straightforward. The ability to achieve robust biological inference requires that practitioners know how and when to apply these tools."
> — [A brief introduction to mixed effects modelling and multi-model inference in ecology](https://doi.org/10.7717/peerj.4794) (Xavier A. Harrison et al., 2018) · `OpenAlex Abstract` · local: `diffExpr/A brief introduction to mixed effects modelling and multi-model inference in ecology [PeerJ].html`

> "Whilst LMMs offer a flexible approach to modelling a broad range of data types, ecological data are often complex and require complex model structures, and the fitting and interpretation of such models is not always straightforward. The ability to achieve robust biological inference requires that practitioners know how and when to apply these tools."
> — [A brief introduction to mixed effects modelling and multi-model inference in ecology](https://doi.org/10.7717/peerj.4794) (Xavier A. Harrison et al., 2018) · `Abstract` · local: `Statistics/A brief introduction to mixed effects modelling and multi-model inference in ecology [PeerJ].html`

> "Limits of agreement provide a straightforward and intuitive approach to agreement between different methods for measuring the same quantity. When pairs of observations using the two methods are independent, i.e., on different subjects, the calculations are very simple and straightforward."
> — [Agreement between methods of measurement with multiple observations per individual](https://doi.org/10.1080/10543400701329422) (Martin J. Bland et al., 2007) · `Abstract` · local: `Statistics/notesBMJ/www-users.york.ac.uk/~mb55/meas/ba2007.htm`

> "Provides utilities to describe posterior distributions and Bayesian models."
> — [Understand and Describe Bayesian Models and Posterior Distributions](https://doi.org/10.21105/joss.01541) (Dominique Makowski et al., 2019) · `Abstract` · local: `bayes/Understand and Describe Bayesian Models and Posterior Distributions • bayestestR.html`

> "It provides an easier syntax to generate information-rich plots for statistical analysis of continuous (violin plots, scatterplots, histograms, dot plots, dot-and-whisker plots) or categorical (pie and bar charts) data."
> — [ggplot2 Based Plots with Statistical Details](https://doi.org/10.21105/joss.03167) (Indrajeet Patil, 2021) · `Abstract` · local: `visualize/ggplot2 Based Plots with Statistical Details • ggstatsplot.html`

## Top Grounded Literature & Code

| Year | Title | Citations | Verified Source / OA / Code | Local Path |
| :--- | :--- | ---: | :--- | :--- |
| 2020 | nf-core/rnaseq: Citations | 4609 | [DOI](https://doi.org/10.1038/s41587-020-0439-x) · [OA](https://www.biorxiv.org/content/biorxiv/early/2019/05/26/610741.full.pdf) | `mhcquant/CITATIONS.md` |
| 2020 | Calculating the sample size required for developing a clinical prediction model | 3791 | [DOI](https://doi.org/10.1136/bmj.m441) · [OA](https://research.manchester.ac.uk/en/publications/31377f98-93c7-415d-a2b0-38b128b5d881) | `sample/Calculating the sample size required for developing a clinical prediction model _ The BMJ.html` |
| 2022 | Sample Size Justification | 3599 | [DOI](https://doi.org/10.1525/collabra.33267) · [code](https://github.com/Lakens/sample_size_justification) | `Statistics/Sample Size Justification _ Collabra_ Psychology _ University of California Press.html` |
| 2017 | Redefine statistical significance | 3162 | [DOI](https://doi.org/10.1038/s41562-017-0189-z) · [OA](https://ora.ox.ac.uk/objects/uuid:b1e12fb0-640c-42b1-87da-d7589810600f/files/m6cfac675d954e8bc4f3e9f7ff07a614c) | `causal/[Nature Human Behaviour 2017-sep 01 vol. 2 iss. 1] Benjamin, Daniel J._ Berger, James O._ Johannesson, Magnus_ Nose - Redefine statistical significance (2017) [10.1038_s41562-017-0189-z] - libgen.li.pdf` |
| 2002 | Variance stabilization applied to microarray data calibration and to the quantificati | 2748 | [DOI](https://doi.org/10.1093/bioinformatics/18.suppl_1.S96) · [OA](https://academic.oup.com/bioinformatics/article-pdf/18/suppl_1/S96/629729/18S096.pdf) | `Batch/Variance stabilization applied to microarray data calibration and to the quantification of differential expression _ Bioinformatics _ Oxford Academic.html` |
| 2018 | A brief introduction to mixed effects modelling and multi-model inference in ecology | 2536 | [DOI](https://doi.org/10.7717/peerj.4794) · [code](https://cran.r-project.org/package=sjPlot) | `diffExpr/A brief introduction to mixed effects modelling and multi-model inference in ecology [PeerJ].html` |
| 2018 | A brief introduction to mixed effects modelling and multi-model inference in ecology | 2536 | [DOI](https://doi.org/10.7717/peerj.4794) · [code](https://cran.r-project.org/package=sjPlot) | `Statistics/A brief introduction to mixed effects modelling and multi-model inference in ecology [PeerJ].html` |
| 2007 | Agreement between methods of measurement with multiple observations per individual | 2098 | [DOI](https://doi.org/10.1080/10543400701329422) · [OA](https://eprints.whiterose.ac.uk/id/eprint/3411/1/Bland_2006_Agreement.pdf) | `Statistics/notesBMJ/www-users.york.ac.uk/~mb55/meas/ba2007.htm` |
| 2019 | Understand and Describe Bayesian Models and Posterior Distributions | 1733 | [DOI](https://doi.org/10.21105/joss.01541) · [OA](https://joss.theoj.org/papers/10.21105/joss.01541.pdf) · [code](https://github.com/easystats/bayestestR) | `bayes/Understand and Describe Bayesian Models and Posterior Distributions • bayestestR.html` |
| 2021 | ggplot2 Based Plots with Statistical Details | 1705 | [DOI](https://doi.org/10.21105/joss.03167) · [OA](https://joss.theoj.org/papers/10.21105/joss.03167.pdf) · [code](https://github.com/IndrajeetPatil/ggstatsplot) | `visualize/ggplot2 Based Plots with Statistical Details • ggstatsplot.html` |
| 2021 | ggplot2 Based Plots with Statistical Details | 1705 | [DOI](https://doi.org/10.21105/joss.03167) · [OA](https://joss.theoj.org/papers/10.21105/joss.03167.pdf) · [code](https://github.com/IndrajeetPatil/ggstatsplot) | `Statistics/ggplot2 Based Plots with Statistical Details • ggstatsplot.html` |
| 2014 | A polygenic burden of rare disruptive mutations in schizophrenia | 1562 | [DOI](https://doi.org/10.1038/nature12975) · [OA](https://eprints.whiterose.ac.uk/118432/1/nihms588038.pdf) | `Medicine/neuroscience/A polygenic burden of rare disruptive mutations in schizophrenia _ Nature.html` |
| 2021 | Publisher Correction: Bayesian statistics and modelling | 1558 | [DOI](https://doi.org/10.1038/s43586-020-00001-2) · [OA](https://dspace.library.uu.nl/handle/1874/415909) | `bayes/Bayesian statistics and modelling-Correction.pdf` |
| 2018 | The Bayesian New Statistics: Hypothesis testing, estimation, meta-analysis, and power | 1490 | [DOI](https://doi.org/10.3758/s13423-016-1221-4) · [OA](https://link.springer.com/content/pdf/10.3758/s13423-016-1221-4.pdf) · [code](https://cran.r-project.org/package=BayesFactor) | `bayes/The Bayesian New Statistics_ Hypothesis testing, estimation, meta-analysis, and power analysis from a Bayesian perspective _ SpringerLink.html` |
| 2014 | Unifying the analysis of high-throughput sequencing datasets: characterizing RNA-seq, | 1424 | [DOI](https://doi.org/10.1186/2049-2618-2-15) · [OA](https://microbiomejournal.biomedcentral.com/counter/pdf/10.1186/2049-2618-2-15) · [code](https://github.com/ggloor/ALDEx2) | `microbiome/Unifying the analysis of high-throughput sequencing datasets_ characterizing RNA-seq, 16S rRNA gene sequencing and selective growth experiments by compositional data analysis _ Microbiome _ Full Text.html` |
