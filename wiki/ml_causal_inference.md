# Causal Inference & Counterfactuals

- **Pillar & Stage:** Basics of Machine Learning · **4. Causal Inference** (`idea`) · **Grounded Works:** **535**
- **Core Question:** How do we separate true cause-and-effect from confounding?
- **What It Addresses:** Supervised ML predictors exploit observational confounding, selection/collider bias & the Table-2 fallacy, failing when interventions change the data distribution.
- **First-Principles Mechanism:** Genetic instrumental variables (pQTL Mendelian randomization), doubly robust/g-formula estimators & target-trial emulation recover interventional causal effects.
- **Top Source Folders:** `causal` (270), `Statistics` (76), `Medicine` (26), `epidemiology` (14), `GWAS` (13), `variants` (12), `Social` (10), `bayes` (7)

## Inter-Concept Scientific Connections

### Upstream Inputs & Calibrations
- `← bounds` **[Missing Data, FDR & Calibration](./ml_stats_uncertainty.md)** — Power calculations and hierarchical priors quantify finite-sample uncertainty in causal models. (*84 co-addressed papers · 4 cross-citations*)
- `← prioritizes for` **[Sequence & 3D Foundation Models](./ml_sequence_structure_ai.md)** — Variant pathogenicity and 3D structure scores supply strong functional priors for causal fine-mapping. (*2 co-addressed papers · 1 cross-citations*)

### Downstream Applications & Effects
- `→ disentangles MR` **[Complex Traits, Rare Disease & Aging](./bio_complex_aging.md)** — Genetic instruments separate causal risk drivers from age/lifestyle confounding in biobank cohorts. (*55 co-addressed papers · 37 cross-citations*)
- `→ validates` **[Biomarkers, Risk & Drug Discovery ML](./ml_clinical_prediction.md)** — Mendelian randomization and target-trial emulation de-risk biomarkers and Phase II/III drug targets. (*23 co-addressed papers · 2 cross-citations*)

## Verbatim Evidence & Citations

> "Here we provide a detailed summary of this initiative, including technical and biological validations, insights into proteomic disease signatures, and prediction modelling for various demographic and health indicators."
> — [Plasma proteomic associations with genetics and health in the UK Biobank](https://doi.org/10.1038/s41586-023-06592-6) (Sun, Benjamin B. et al., 2023) · `OpenAlex Abstract` · local: `Plasma/Plasma proteomic associations with genetics and health in the UK Biobank _ Nature.html`

> "We integrated pQTL and genetic associations with diseases and other traits and found that 12% of 45,334 lead associations in the GWAS Catalog are with variants in high linkage disequilibrium with pQTL. We identified 938 genes encoding potential drug targets with variants that influence levels of possible biomarkers."
> — [Large-scale integration of the plasma proteome with genetics and disease](https://doi.org/10.1038/s41588-021-00978-w) (Ferkingstad, Egil et al., 2021) · `OpenAlex Abstract` · local: `proteogenomics/Large-scale integration of the plasma proteome with genetics and disease _ Nature Genetics.html`

> "When studying an outcome Y that is weakly positive but can equal zero (e.g., earnings), researchers frequently estimate an average treatment effe"
> — [Logs with Zeros? Some Problems and Solutions](https://doi.org/10.1093/qje/qjad054) (Chen, Jiafeng et al., 2023) · `OpenAlex Abstract` · local: `NA/Logs with Zeros_ Some Problems and Solutions_ _ The Quarterly Journal of Economics _ Oxford Academic.html`

> "earnings), researchers frequently estimate an average treatment effect (AT"
> — [Logs with Zeros? Some Problems and Solutions](https://doi.org/10.1093/qje/qjad054) (Chen, Jiafeng et al., 2023) · `OpenAlex Abstract` · local: `diffExpr/log(0).html`

> "It is common to present multiple adjusted effect estimates from a single model in a single table. For example, a table might show odds ratios for one"
> — [The Table 2 Fallacy: Presenting and Interpreting Confounder and Modifier Coefficients](https://doi.org/10.1093/aje/kws412) (Westreich, Daniel et al., 2013) · `Abstract` · local: `causal/Table 2 Fallacy_ Presenting and Interpreting Confounder and Modifier Coefficients _ American Journal of Epidemiology _ Oxford Academic.html`

> "It is common to present multiple adjusted effect estimates from a single model in a single table. For example, a table might show odds ratios for one"
> — [The Table 2 Fallacy: Presenting and Interpreting Confounder and Modifier Coefficients](https://doi.org/10.1093/aje/kws412) (Westreich, Daniel et al., 2013) · `OpenAlex Abstract` · local: `DIA/Table 2 Fallacy_ Presenting and Interpreting Confounder and Modifier Coefficients _ American Journal of Epidemiology _ Oxford Academic.html`

> "Endogenous selection bias can result from direct conditioning on the outcome variable, a post-outcome variable, a post-treatment vari- abl"
> — [Endogenous Selection Bias: The Problem of Conditioning on a Collider Variable](https://doi.org/10.1146/annurev-soc-071913-043455) (Felix Elwert and Christopher Winship, 2014) · `OpenAlex Abstract` · local: `causal/colliders.pdf`

> "We here present a general, nonparametric framework for handling these biases and, ultimately, a theoretical solution to the problem of data fusion in causal inference tasks. causal inference | counterfactuals | external validity | selection bias | trans"
> — [Causal inference and the data-fusion problem](https://doi.org/10.1073/pnas.1510507113) (Elias Bareinboim et al., 2016) · `Abstract` · local: `causal/dataFuse.pdf`

> "Mendelian randomization studies are often performed in an instrumental variables framework, using germline genetic variants as instruments for modifiable d"
> — [Two-sample Mendelian randomization: avoiding the downsides of a powerful, widely applicable but potentially fallible technique](https://doi.org/10.1093/ije/dyx028) (Hartwig, Fernando Pires et al., 2016) · `OpenAlex Abstract` · local: `Medicine/clinical_trials_biostats/Two-sample Mendelian randomization_ avoiding the downsides of a powerful, widely applicable but potentially fallible technique _ International Journal of Epidemiology _ Oxford Academic.html`

> "Learn how to interpret statistical and machine learning models using the marginaleffects package for R and Python. Compute marginal effects, marginal means, contrasts, odds ratios, hypothesis tests, equivalence tests, slopes, and more."
> — [Preface](https://doi.org/10.18637/jss.v111.i09) (Vincent Arel‐Bundock et al., 2024) · `Abstract` · local: `causal/Marginal effects.html`

## Top Grounded Literature & Code

| Year | Title | Citations | Verified Source / OA / Code | Local Path |
| :--- | :--- | ---: | :--- | :--- |
| 2023 | Plasma proteomic associations with genetics and health in the UK Biobank | 2210 | [DOI](https://doi.org/10.1038/s41586-023-06592-6) · [OA](https://www.nature.com/articles/s41586-023-06592-6.pdf) | `Plasma/Plasma proteomic associations with genetics and health in the UK Biobank _ Nature.html` |
| 2021 | Large-scale integration of the plasma proteome with genetics and disease | 1848 | [DOI](https://doi.org/10.1038/s41588-021-00978-w) · [code](https://github.com/lh3/bwa) | `proteogenomics/Large-scale integration of the plasma proteome with genetics and disease _ Nature Genetics.html` |
| 2023 | Logs with Zeros? Some Problems and Solutions | 1493 | [DOI](https://doi.org/10.1093/qje/qjad054) · [OA](https://arxiv.org/pdf/2212.06080) | `NA/Logs with Zeros_ Some Problems and Solutions_ _ The Quarterly Journal of Economics _ Oxford Academic.html` |
| 2023 | Logs with Zeros? Some Problems and Solutions | 1493 | [DOI](https://doi.org/10.1093/qje/qjad054) · [OA](https://arxiv.org/pdf/2212.06080) | `diffExpr/log(0).html` |
| 2013 | The Table 2 Fallacy: Presenting and Interpreting Confounder and Modifier Coefficients | 1411 | [DOI](https://doi.org/10.1093/aje/kws412) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC3626058/) | `causal/Table 2 Fallacy_ Presenting and Interpreting Confounder and Modifier Coefficients _ American Journal of Epidemiology _ Oxford Academic.html` |
| 2013 | The Table 2 Fallacy: Presenting and Interpreting Confounder and Modifier Coefficients | 1411 | [DOI](https://doi.org/10.1093/aje/kws412) · [OA](https://pmc.ncbi.nlm.nih.gov/articles/PMC3626058/) | `DIA/Table 2 Fallacy_ Presenting and Interpreting Confounder and Modifier Coefficients _ American Journal of Epidemiology _ Oxford Academic.html` |
| 2014 | Endogenous Selection Bias: The Problem of Conditioning on a Collider Variable | 1379 | [DOI](https://doi.org/10.1146/annurev-soc-071913-043455) · [OA](https://www.annualreviews.org/doi/pdf/10.1146/annurev-soc-071913-043455) | `causal/colliders.pdf` |
| 2016 | Causal inference and the data-fusion problem | 982 | [DOI](https://doi.org/10.1073/pnas.1510507113) · [OA](https://www.pnas.org/content/pnas/113/27/7345.full.pdf) | `causal/dataFuse.pdf` |
| 2016 | Two-sample Mendelian randomization: avoiding the downsides of a powerful, widely appl | 957 | [DOI](https://doi.org/10.1093/ije/dyx028) · [OA](https://academic.oup.com/ije/article-pdf/45/6/1717/32531358/dyx028.pdf) · [code](https://github.com/FernandoHartwig/GenEpi_R_Scripts) | `Medicine/clinical_trials_biostats/Two-sample Mendelian randomization_ avoiding the downsides of a powerful, widely applicable but potentially fallible technique _ International Journal of Epidemiology _ Oxford Academic.html` |
| 2024 | Preface | 817 | [DOI](https://doi.org/10.18637/jss.v111.i09) · [OA](https://www.jstatsoft.org/index.php/jss/article/download/v111i09/4641) · [code](https://github.com/vincentarelbundock/marginaleffects) | `causal/Marginal effects.html` |
| 2023 | Towards optimal doubly robust estimation of heterogeneous causal effects | 806 | [DOI](https://doi.org/10.1214/23-EJS2157) · [OA](https://projecteuclid.org/journals/electronic-journal-of-statistics/volume-17/issue-2/Towards-optimal-doubly-robust-estimation-of-heterogeneous-causal-effects/10.1214/23-EJS2157.pdf) | `causal/Towards optimal doubly robust estimation of heterogeneous causal effects.html` |
| 2004 | Graphical Models | 729 | [DOI](https://doi.org/10.1214/088342304000000026) · [OA](https://projecteuclid.org/journals/statistical-science/volume-19/issue-1/Graphical-Models/10.1214/088342304000000026.pdf) | `causal/Graphical Models.html` |
| 2023 | A 12-gene pharmacogenetic panel to prevent adverse drug reactions: an open-label, mul | 722 | [DOI](https://doi.org/10.1016/S0140-6736(22)01841-4) · [OA](https://www.thelancet.com/article/S0140673622018414/pdf) | `Medicine/clinical_trials_biostats/A 12-gene pharmacogenetic panel to prevent adverse drug reactions_ an open-label, multicentre, controlled, cluster-randomised crossover implementation study - ScienceDirect.html` |
| 2020 | Genomic and drug target evaluation of 90 cardiovascular proteins in 30,931 individual | 717 | [DOI](https://doi.org/10.1038/s42255-020-00287-2) · [OA](https://www.nature.com/articles/s42255-020-00287-2.pdf) | `GWAS/mendelian_randomization_qtls/ScallopOlinkMandelianRand.pdf` |
| 2023 | Large-scale plasma proteomics comparisons through genetics and disease associations | 682 | [DOI](https://doi.org/10.1038/s41586-023-06563-x) · [OA](https://www.nature.com/articles/s41586-023-06563-x.pdf) · [code](https://github.com/DecodeGenetics/BamQC) | `Plasma/Large-scale plasma proteomics comparisons through genetics and disease associations _ Nature.html` |
