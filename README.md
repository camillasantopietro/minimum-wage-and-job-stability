# Minimum Wage Increases and Short-Term Job Stability: Testing for Gendered Effects in the US Labor Market

**Author:** Camilla Santopietro  
**Year:** 2026  
**Project:** Independent Working Paper  
**Research Areas:** Labor Economics, Gender Inequality, Applied Econometrics  

[Read the working paper (PDF)](minimum_wage_and_job_stability.pdf)

## Overview

This repository contains an independent working paper and its supporting Python notebooks, examining the relationship between minimum wage policies and short-term employment continuity in the United States, with particular attention to whether employment responses differ between women and men.

The paper builds upon research initiated during my undergraduate thesis at Bocconi University in 2025 and independently extended in 2026.

The theoretical framework draws on a monopsonistic model of the labor market, under which moderate increases in minimum wages may improve employment outcomes by limiting employers' wage-setting power.

The empirical investigation exploits variation in minimum wage bindingness and statutory minimum wage policies between 2011 and 2015, combining fixed-effects linear probability models, Difference-in-Differences (DiD) and Triple-Differences (DDD) specifications.

The analysis considers alternative measures of policy exposure, treatment cohort definitions, estimation windows and employment horizons. Particular attention is devoted to the identification of policy effects and to the distinction between an absence of statistically significant gender heterogeneity and evidence against economically meaningful gender differences.

## Research Questions

1. How do minimum wage increases relate to short-term employment continuity?
2. Are there systematic gender differences in employment continuity?
3. Do employment responses to minimum wage increases differ between women and men?
4. To what extent are the estimated relationships sensitive to alternative definitions of policy exposure, treatment cohorts and employment horizons?
5. Does the statistical precision of the estimates allow economically meaningful gender differences to be excluded?

## Data

The research focuses on prime-age wage and salary workers (25–54) in the United States between 2011 and 2015 and uses three principal data sources.

### 1. CPS Basic Monthly — IPUMS

Individual-level employment and demographic information used to construct longitudinal measures of employment continuity.

Monthly observations are matched at the individual level to identify employment outcomes over one- and three-month horizons. The resulting person-month datasets contain employment outcomes, demographic characteristics, harmonized industry classifications and CPS survey weights.

Source: [IPUMS CPS](https://cps.ipums.org/)

### 2. CPS Outgoing Rotation Group — CEPR

Individual-level wage and demographic information used to examine wage distributions, gender wage differences and the evolution of real hourly wages.

Weighted nominal median hourly wages are calculated at the state-month level and used in the construction of the Kaitz index.

Source: [CEPR CPS Uniform Data Extracts](https://ceprdata.org/cps-uniform-data-extracts/)

### 3. Historical State and Sub-state Minimum Wages

Minimum wage policy data compiled by Vaghul and Zipperer, used to identify statutory minimum wage changes, construct measures of minimum wage bindingness and define alternative treatment and comparison groups.

Source: [Historical Minimum Wage Database](https://github.com/benzipperer/historicalminwage)

### Minimum Wage Bindingness

Minimum wage bindingness is measured through the Kaitz index:

$$
K_{st} = \frac{MW_{st}}{\widetilde{W}_{st}}
$$

where:

- $MW_{st}$ denotes the statutory minimum wage in state $s$ and month $t$.
- $\widetilde{W}_{st}$ denotes the weighted nominal median hourly wage in the corresponding state and month.

The Kaitz index measures the minimum wage relative to the prevailing wage distribution rather than considering its nominal level in isolation.

The empirical analysis also considers binary policy exposure and the dollar magnitude of statutory minimum wage increases as alternative measures of exposure.

### Data Availability

The original microdata and intermediate datasets are not distributed through this repository.

Researchers should obtain the relevant datasets directly from their original providers and comply with the applicable access, citation and redistribution requirements.

## Empirical Methodology

### Fixed-Effects Linear Probability Models

Individual-level linear probability models examine the association between minimum wage bindingness and employment continuity, including interactions between the Kaitz index and gender.

The analysis incorporates state and time fixed effects, individual-level covariates, CPS survey weights and state-clustered standard errors.

Alternative specifications examine nonlinear relationships and sensitivity across employment horizons.

### Difference-in-Differences (DiD)

Difference-in-Differences specifications examine changes in employment continuity surrounding the statutory minimum wage increases of January 2015.

Alternative treatment cohorts distinguish between states experiencing isolated increases and broader groups of states implementing minimum wage changes.

### Triple-Differences (DDD)

Triple-Differences specifications examine whether changes in employment continuity associated with minimum wage policies differ between women and men.

The analysis considers alternative treatment definitions, estimation windows and measures of policy exposure.

### Extended Policy Evaluation and Robustness

Additional analyses examine:

- Alternative treatment and comparison cohorts.
- Binary and continuous measures of policy exposure.
- Alternative estimation windows.
- Pre-policy trends and placebo interventions.
- State-level influence and leave-one-out sensitivity.
- Decomposition of gender-specific estimates.
- One- and three-month employment continuity.
- Equivalence testing and minimum detectable effects.

The robustness exercises assess the sensitivity of the estimates and the limitations of their causal interpretation.

## Main Findings

The empirical analysis produces several principal findings:

- Higher minimum wage bindingness is associated with a wider employment continuity gap in favor of men in the fixed-effects specifications.
- Comparisons around the January 2015 statutory increases do not establish a robust causal gender differential.
- Among the seven states where January 2015 represented the only minimum wage increase over the five-year observation period, estimated aggregate employment continuity declined by approximately 0.33 percentage points at one month and 1.57 percentage points at three months relative to comparison states.
- Across the broader cohort of 21 states implementing January 2015 increases, the estimated one-month gender differential over the full estimation window is approximately 0.049 percentage points, with a conventional 95% confidence interval of [-0.340, 0.437].
- Selected one-month specifications establish conditional equivalence within a margin of ±0.50 percentage points.
- None of the 23 three-month policy specifications establishes equivalence at the widest corresponding margin considered.
- Differences in pre-policy trends and sensitivity to treatment definitions and estimation windows limit causal conclusions.

The results distinguish between statistical insignificance and evidence of economic equivalence. In particular, the absence of statistically significant gender heterogeneity does not necessarily imply the absence of economically meaningful differences.

## Repository Structure

| File or Directory | Contents |
|---|---|
| `minimum_wage_and_job_stability.pdf` | Working paper |
| `notebooks/` | Data preparation, estimation and robustness analysis |
| `src/` | Supporting Python utilities |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Version control exclusions |
| `LICENSE` | Repository license |
| `README.md` | Project overview and documentation |

## Notebook Execution Order

| Notebook | Description |
|---|---|
| `01_cps_basic_matching.ipynb` | CPS longitudinal matching and construction of employment continuity measures |
| `02_org_wages.ipynb` | ORG wage preparation, descriptive analysis and weighted median wages |
| `03_minimum_wage_kaitz.ipynb` | Statutory minimum wage policies and construction of the Kaitz index |
| `04_build_analysis_panels.ipynb` | Construction of individual-level and aggregated analysis datasets |
| `05_fixed_effects_ols.ipynb` | Fixed-effects linear probability models and alternative specifications |
| `06_did_ddd_robustness.ipynb` | Difference-in-Differences, Triple-Differences and employment horizon robustness |
| `07_extended_policy_evaluation.ipynb` | Extended policy evaluation, alternative treatment cohorts and exposure measures |
| `08_policy_robustness_checks.ipynb` | Identification diagnostics, sensitivity analysis, equivalence testing and statistical precision |

The notebooks follow the empirical workflow from raw data preparation to the final estimation and robustness exercises.

## Installation and Reproducibility

Clone the repository:

```bash
git clone https://github.com/camillasantopietro/minimum-wage-and-job-stability.git
cd minimum-wage-and-job-stability
```

Install the required Python dependencies:

```bash
python -m pip install -r requirements.txt
```

Obtain the source datasets from their respective providers and configure the local data paths specified in the notebooks.

Execute the notebooks sequentially, following the order indicated above.

The repository provides the code underlying the empirical investigation. Full reproduction requires access to the original source datasets and the corresponding data preparation procedures.

## Limitations

The empirical findings are subject to several limitations, including:

- Potential endogeneity of state-level minimum wage bindingness.
- Differences in pre-policy employment trends.
- Sensitivity to treatment cohort definitions and estimation windows.
- Limited statistical precision in selected gender-specific specifications.
- Limitations associated with longitudinal CPS matching and employment measurement.
- Restricted external validity beyond the population and historical period examined.

The results are interpreted in light of these limitations. Associations, conditional equivalence and causal policy effects are treated as distinct empirical conclusions.

## Working Paper Status

This manuscript is an independent working paper and has not undergone formal peer review.

The empirical analysis, identification strategy and literature review may be further developed in subsequent revisions.

**Initial version:** December 2026.

## Citation

If referencing this work, please cite:

Santopietro, C. (2026). *Minimum Wage Increases and Short-Term Job Stability: Testing for Gendered Effects in the US Labor Market.* Working paper.

https://github.com/camillasantopietro/minimum-wage-and-job-stability

### BibTeX

```bibtex
@unpublished{santopietro2026minimumwage,
  author = {Santopietro, Camilla},
  title  = {Minimum Wage Increases and Short-Term Job Stability:
            Testing for Gendered Effects in the US Labor Market},
  year   = {2026},
  note   = {Working paper},
  url    = {https://github.com/camillasantopietro/minimum-wage-and-job-stability}
}
```

## License

The code in this repository is distributed under the Apache License 2.0.

See [LICENSE](LICENSE) for further details.

The original datasets remain subject to the terms and conditions established by their respective providers.

## Author

**Camilla Santopietro**

MSc Finance — Stockholm School of Economics  
BSc International Politics and Government — Bocconi University

Research interests: Applied Econometrics, Labor Economics, Gender Inequality and Economic Policy.

[GitHub](https://github.com/camillasantopietro)
