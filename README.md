# Nutritional claims in online grocery markets

**An applied food data science project using Amazon Reviews 2023 and Open Food Facts**

A product can advertise itself as sugar-free, fat-free or sodium-free, but its online listing does not necessarily tell the whole nutritional story. I wanted to investigate whether these claims align with reported nutritional composition, and whether any discrepancies are reflected in customer ratings.

This project grew out of an MSc group coursework exercise in food and consumer science. I revisited the problem as an independent portfolio study, replacing the original fuzzy product-name matching with barcode-based integration and developing a more conservative nutritional screening and statistical learning pipeline. The work was carried out using CPU resources on Wageningen University & Research's Anunna HPC infrastructure, with AI-assisted coding and evidence review.

## What the analysis found

Of 603,274 Amazon grocery listings, 29,830 contained one or more candidate claims within the selected vocabulary. Exact barcode linkage and successive quality checks produced a final exploratory cohort of **1,114 listing–claim combinations**, representing 1,062 Amazon listings and 937 distinct product barcodes (GTINs).

| Advertised claim | Assessable combinations | At or above serving threshold | Rate (95% GTIN-clustered CI) |
| --- | ---: | ---: | --- |
| Sugar-free | 404 | 48 | 11.88% (8.44–15.56%) |
| Fat-free | 575 | 30 | 5.22% (3.42–7.17%) |
| Sodium-free | 135 | 6 | 4.44% (0.76–8.76%) |
| **Total** | **1,114** | **84** | **7.54%** |

Sugar-free listings showed the highest observed threshold-exceedance rate. Removing known AI-audit failures reduced the estimates for sugar-free and fat-free claims to 8.14% and 3.04%, respectively; sodium-free remained at 4.44%. These are screening results within a selected cohort, not estimates of unlawful labelling across the Amazon marketplace.

![Screened threshold exceedance by claim type and sensitivity analysis](results/figures/fig2_exceedance_prevalence_sensitivity.png)

### Do customers rate these products differently?

The adjusted association between threshold exceedance and customer rating was −0.035 stars (95% CI −0.171 to +0.100; p = 0.6082). Across the tested model specifications, the analysis did not detect a statistically significant association. This is not proof that the underlying relationship is exactly zero.

The predictive experiments told a similar story. Ridge regression using baseline covariates improved on the mean-rating benchmark, but adding the binary threshold-exceedance indicator or its continuous severity did not improve out-of-sample prediction.

| Model (10-fold GTIN-grouped CV) | RMSE (stars) | Out-of-fold R² |
| --- | ---: | ---: |
| Mean baseline | 0.6519 | −0.0028 |
| Ridge, baseline covariates | **0.6237** | **0.0821** |
| Ridge + exceedance indicator | 0.6241 | 0.0808 |
| Ridge + threshold severity | 0.6250 | 0.0781 |
| Random forest + exceedance indicator | 0.6262 | 0.0746 |

A separate class-weighted logistic regression experiment attempted to predict screened discrepancies using Amazon listing metadata. It achieved an out-of-fold ROC-AUC of 0.5933 and average precision of 0.1341 (positive-class prevalence: 0.0754). This is weak discrimination, and does not support replacing nutritional data linkage with the tested storefront features.

![Out-of-sample model evaluation](results/figures/fig4_oos_predictive_evaluation.png)

## How the research was carried out

The main challenge was not selecting a sophisticated model. It was deciding which records could reasonably be compared.

1. **Data engineering:** scan the Amazon Grocery & Gourmet Food metadata and Open Food Facts snapshot; audit field completeness and claim availability using Python, DuckDB and Parquet.
2. **Entity resolution:** normalize UPC/GTIN strings, validate check digits, join on GTIN-14 and retain unique barcode candidates. A barcode match is evidence of identity, not proof of an identical formulation.
3. **Rule-based NLP and nutrition screening:** recognize selected claim phrases in titles and standalone statements, exclude common misleading contexts (e.g. trans-fat-free versus total-fat-free), and compare reported serving nutrients with quantitative reference thresholds. Apply uniform quality filters.
4. **Evidence review:** assess all 129 preliminary threshold exceedances and 60 randomly selected below-threshold controls with AI assistance, checking identity, claim scope and reported nutrient plausibility. Retain the review separately for sensitivity analysis rather than selectively cleaning only the flagged outcome group.
5. **Statistics and machine learning:** compare retained and excluded records, estimate GTIN-clustered confidence intervals, fit adjusted linear models with cluster-robust standard errors, and evaluate regression and classification with GTIN-grouped cross-validation.

![Research population and selection funnel](results/figures/fig1_pipeline_attrition_funnel.png)

## Explore the notebooks

These are the original executed notebook snapshots, with account paths redacted and a handful of product-level preview outputs omitted from this public edition. The aggregate statistical outputs, figures and execution checkpoints are retained. The analysis has not been rerun for publication.

| Notebook | Contents |
| --- | --- |
| [00 — Environment and prechecks](notebooks/00_Environment_and_Data_Prechecks.ipynb) | Historical environment audit and coursework data inventory |
| [01 — Source exploration](notebooks/01_Source_Data_Exploration.ipynb) | Source schemas, catalog counts, missingness and provenance |
| [02 — Claim feasibility](notebooks/02_Nutritional_Claim_Feasibility.ipynb) | Candidate extraction, barcode linkage and nutrient availability |
| [03 — Nutritional claim assessment](notebooks/03_Nutritional_Claim_Assessment.ipynb) | Refined claims, serving screening, AI-review import and final cohort; includes Block 4A as originally executed |
| [04 — Statistical analysis and ML](notebooks/04_Statistical_Analysis_and_ML.ipynb) | Blocks 4B–4E: statistical inference, predictive evaluation and final exports |

The [results directory](results/) contains the ten exported statistical/ML tables, four original figures (PNG and PDF), and aggregate pipeline/audit summaries. See [methodology and limitations](docs/methodology.md) for definitions and caveats, and [reproduction notes](docs/reproduce.md) for the execution order and data requirements.

## What the results do not establish

The final sample represents only 3.56% of the initial candidate listings. The linkage favours listings with higher review volume, and similar mean ratings in retained and excluded groups do not eliminate selection bias. The 2023 Amazon metadata and December 2026 OFF snapshot may represent different product formulations. The AI-assisted review is not independent human validation, and 38 known review failures remained in the primary uniformly filtered cohort; the audit-exclusion analyses are sensitivity checks, not a fully validated prevalence estimate. Serving-based thresholds alone do not establish compliance with US food labelling law.

These limitations matter more than squeezing an extra percentage point of predictive performance out of the models. The purpose of V1 is to establish a transparent exploratory workflow, not to label individual products or manufacturers as non-compliant.

## Data and reproducibility

- [Amazon Reviews 2023 — McAuley Lab](https://huggingface.co/datasets/McAuley-Lab/Amazon-Reviews-2023): grocery product metadata and aggregate customer ratings; no review-text modelling.
- [Open Food Facts](https://huggingface.co/datasets/openfoodfacts/product-database): product identity, serving sizes and reported nutrition; database available under ODbL 1.0.

The [source manifest](configs/source_manifest.json) records the exact source revisions and sizes used. Raw datasets, joined product-level datasets and row-level review worksheets are deliberately not redistributed here. See [data sources and rights](docs/data_sources.md) for attribution and restrictions.

**Technical stack:** Python, pandas, NumPy, DuckDB, PyArrow, SciPy, scikit-learn, Matplotlib, Jupyter and HPC-based CPU processing.
