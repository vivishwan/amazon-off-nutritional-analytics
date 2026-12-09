# Methodology and interpretation

## Research scope

V1 asks which selected nutritional claims can be detected and linked to nutritional data, how frequently linked serving values reach or exceed reference thresholds, and whether these screened discrepancies are associated with aggregate customer ratings. The unit of the main analysis is an Amazon parent ASIN × claim-type combination; a GTIN can occur in multiple listings or claim types. The broader feasibility notebook screens eleven phrases/types, but the final study focuses on three absolute free claims. Candidate counts reflect the implemented vocabulary, not all nutritional claims in the market.

## Cohort construction

| Stage | Listing–claim combinations | Distinct ASINs |
| --- | ---: | ---: |
| Raw catalog | — | 603,274 |
| V1 keyword candidates | 31,548 | 29,830 |
| Unique barcode-linked candidates | 6,084 | 5,693 |
| Conservative explicit claim rule | 3,293 | 3,159 |
| US-tagged, assessable serving data | 1,318 | 1,261 |
| Passes numerical quality screen | 1,128 | 1,076 |
| Uniform exploratory cohort | 1,114 | 1,062 |

Amazon UPC strings are checked for a single valid numeric GTIN and normalized to 14 digits, then linked to OFF barcode records. Matching is not a guarantee of correct identity, variant or formulation. Explicit-title and standalone-statement rules narrow the text candidates; percentage-based fat-free claims, qualified refined-sugar claims, certain component claims and a repeated generic marketing template are flagged by the final uniform screen.

The OFF US-market tag is a proxy for scope. The nutrient assessment uses finite nonnegative normalized serving values: total sugars and total fat < 0.5 g, sodium < 0.005 g (5 mg). Values at or above the threshold are flagged, not treated as proven violations. Original references: [21 CFR 101.60(c)(1)](https://www.ecfr.gov/current/title-21/section-101.60), [101.62(b)(1)](https://www.ecfr.gov/current/title-21/section-101.62), [101.61(b)(1)](https://www.ecfr.gov/current/title-21/section-101.61). The implemented screen does not evaluate all reference amounts customarily consumed, special product categories, ingredients, label statements or other requirements. OFF serving and standardized nutrient entries may be derived from one another; numeric agreement is not independent validation. A standardized 100g field can also represent a per-100mL basis.

## Evidence audit

The targeted sample includes every preliminary exceedance (129) and 20 randomly sampled below-threshold controls per claim type (60), representing 173 distinct GTINs. AI-assisted textual review assigns identity compatibility, claim attribution and nutrient usability labels, with uncertainty retained. These annotations are not gold-standard human judgments or lab measurements. Of the 189 records, 95 passed all three checks (54/129 flagged cases, 41/60 controls). The main quality filters are applied uniformly; review labels are retained as annotations. Known failures remain in the main cohort (38 rows, including 3 identity mismatches). Excluding all known review failures removes 38 rows and 30 exceedances, leaving 1,076 rows and 54 exceedances. Because audit coverage depends on the initial outcome, the sensitivity estimates are not unbiased corrected prevalence estimates.

## Inference and predictive evaluation

Mann–Whitney U tests and rank-biserial effect sizes describe selection differences. The main nutritional rates use GTIN-clustered bootstrap intervals. Rating comparisons include unadjusted differences and covariate-adjusted OLS with GTIN-clustered standard errors (claim type, log1p rating count, grouped product category, OFF reporting basis). Sodium-free has only six exceedances; subgroup inference is not emphasized. Sensitivity analyses vary minimum rating count, exclude known audit failures, and collapse repeated GTIN × claim rows. These are exploratory observational associations, not causal estimates. No evidence of an association is not evidence of equivalence; selection, residual measurement errors and limited positive cases affect interpretation.

Ridge and random forest regression are evaluated against a dummy mean baseline using 10-fold GroupKFold by GTIN; logistic classification uses 5-fold StratifiedGroupKFold. Encoding and scaling are fitted within model pipelines, but the rare-category grouping was constructed before cross-validation, so the entire feature-engineering workflow is not strictly fold-local. The rating baseline called “Metadata Only” in the original exports includes the OFF `nutrition_data_per` feature; it is more accurately called a baseline-covariate model. The separate classification task uses Amazon metadata only. Rating count is contemporary metadata, not necessarily available before future ratings accrue. The evaluations are retrospective within this cohort, not external or prospective validation. No hyperparameter search is claimed.

## Reading the original exports

In the original figure and code, labels such as “compliant” refer only to below-screening-threshold cases, and “exceedance” includes equality. Some notebook headers use “leakage-free”; interpret this in light of the preprocessing qualification above. Block 4A repairs derived review flags and regenerates cohort artifacts, and is retained at the end of Notebook 03. Blocks 4B–4E report the final results. The historical setup audit checks some optional packages and two old coursework Parquet files; those are not V1 modelling inputs. The raw datasets were not modified by the analysis according to the execution logs.
