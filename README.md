
# Minimum Wage Increases and Short-Term Job Stability: Testing for Gendered Effects in the US Labor Market

**Author:** Camilla Santopietro  
**Academic Background:** BSc International Politics and Government, Bocconi University  
**Project:** Independent Research — Extension of Undergraduate Thesis  
**Period:** 2025–2026  
**Research Areas:** Labor Economics, Gender Inequality, Applied Econometrics  

**[Read the full research paper (PDF)](minimum_wage_and_job_stability.pdf)**

## Overview

This project originated from my undergraduate thesis, completed at Bocconi University in 2025, and was subsequently developed independently to extend the empirical investigation and further examine the robustness and identification of its findings.

The research examines the relationship between minimum wage policies and short-term employment stability in the United States, with particular attention to whether employment responses differ between women and men.

The theoretical framework draws on a monopsonistic model of the labor market, under which moderate increases in minimum wages may improve employment outcomes by limiting employers' wage-setting power.

The empirical investigation exploits variation in minimum wage bindingness and statutory minimum wage policies between 2011 and 2015, combining individual-level fixed-effects linear probability models, Difference-in-Differences (DiD) and Triple-Differences (DDD) specifications.

The analysis further considers alternative measures of policy exposure, treatment cohort definitions, estimation windows and employment horizons. Particular attention is devoted to the identification of policy effects and to the distinction between an absence of statistically significant gender heterogeneity and evidence against economically meaningful gender differences.

## Research Questions

1. How do minimum wage increases relate to short-term employment stability?
2. Are there systematic gender differences in employment stability?
3. Do minimum wage increases affect women's employment stability differently from men's?
4. To what extent are the estimated relationships sensitive to alternative definitions of policy exposure, treatment cohorts and employment horizons?
5. Does the statistical precision of the estimates allow economically meaningful gender differences to be excluded?

## Data

The research focuses on prime-age workers (25–54) in the United States between 2011 and 2015 and uses three principal data sources.

### 1. CPS Basic Monthly — IPUMS

Individual-level employment and demographic information used to construct longitudinal measures of employment continuity.

Monthly observations are matched at the individual level to identify employment transitions over one- and three-month horizons. The resulting person-month dataset contains employment outcomes, demographic characteristics, harmonized industry classifications and CPS survey weights.

Source: https://cps.ipums.org/

### 2. CPS Outgoing Rotation Group — CEPR

Individual-level wage and demographic information used to examine wage distributions, gender wage differences and the evolution of real hourly wages.

Weighted nominal median hourly wages are calculated at the state-month level and used in the construction of the Kaitz index.

Source: https://ceprdata.org/cps-uniform-data-extracts/

### 3. Historical State and Sub-state Minimum Wages

Minimum wage policy data compiled by Vaghul and Zipperer, used to identify statutory minimum wage changes, construct measures of minimum wage bindingness and define alternative treatment and comparison groups.

Source: https://github.com/benzipperer/historicalminwage

### Minimum Wage Bindingness

Minimum wage bindingness is measured through the Kaitz index, defined as the ratio of the statutory minimum wage to the weighted nominal median hourly wage in the corresponding state and month:

$$
K_{st} = \frac{MW_{st}}{\widetilde{w}_{st}}
$$

Both wages are measured at the state-month level.

The Kaitz index measures the minimum wage relative to the prevailing wage distribution, rather than considering its nominal level in isolation.

The empirical analysis also considers binary policy exposure and the dollar magnitude of statutory minimum wage increases as alternative measures of exposure.

### Data Availability

The original microdata and intermediate datasets are not distributed through this repository.

Researchers wishing to execute the analysis should obtain the relevant datasets directly from their original providers, comply with the applicable terms of use and configure the local data paths specified in the notebooks.

Data preparation, transformations and the construction of intermediate estimation datasets are documented in the corresponding notebooks.

## Empirical Methodology

The empirical investigation comprises three complementary approaches.

### 1. Fixed-Effects Linear Probability Models

Individual-level weighted linear probability models estimate the conditional association between minimum wage bindingness and employment continuity.

The specifications account for individual characteristics, industry composition and state and month-year fixed effects. Interactions between the Kaitz index and gender allow the estimated association to differ between women and men.

The analysis includes:

- Linear and quadratic specifications of minimum wage bindingness.
- Gender-specific slopes and marginal associations across the Kaitz distribution.
- Alternative statutory minimum wage definitions.
- State-clustered standard errors and covariance matrices.
- Model diagnostics, including fitted values outside the unit interval.

The estimates are interpreted as conditional associations rather than causal effects of minimum wage policies.

### 2. Difference-in-Differences (DiD)

The DiD analysis examines changes in employment continuity surrounding the January 2015 minimum wage increases.

The initial policy comparison is based on designated treatment and comparison states. Subsequent specifications account for statutory minimum wage changes among comparison states and earlier policy exposure among treatment states.

The analysis is conducted using weighted state-month employment outcomes and considers both one- and three-month employment horizons.

### 3. Triple-Differences (DDD)

The DDD analysis investigates whether changes in employment continuity following minimum wage increases differ between women and men.

Using state-gender-month employment outcomes, the analysis estimates the differential employment response of women relative to men across treatment and comparison states.

Alternative specifications examine the sensitivity of the estimated gender differential to state selection, fixed-effects structures, weighting and the treatment of employment follow-up periods crossing the intervention date.

## Extended Policy Evaluation

The analysis examines the January 2015 policy comparison using treatment cohorts defined directly from observed statutory minimum wage histories.

Two principal treatment cohorts are considered:

- A broader cohort of 21 states experiencing minimum wage increases in January 2015.
- An isolated cohort of seven states for which the January 2015 increase was the only increase over the five-year observation period.

Estimates obtained over the initial 2014–2015 estimation window are compared with those obtained over the extended 2011–2015 window.

In addition to binary policy comparisons, continuous policy intensity specifications investigate whether employment responses vary with the dollar magnitude of statutory minimum wage increases.

The binary policy coefficients, statutory intensity slopes and continuous Kaitz associations represent distinct estimands and are not treated as mechanically interchangeable.

## Robustness and Identification

The robustness analysis examines the sensitivity of the estimated relationships to alternative specifications, sample restrictions, inference procedures and identifying assumptions.

| Dimension | Robustness Exercise |
|---|---|
| Functional form | Linear and quadratic Kaitz specifications |
| Policy measurement | Alternative statutory minimum wage definitions |
| Treatment assignment | Alternative treatment and comparison groups |
| Prior policy exposure | Restrictions accounting for earlier statutory minimum wage changes |
| Outcome definition | One- and three-month employment continuity |
| Temporal alignment | Exclusion of follow-up periods crossing the intervention date |
| Weighting | Alternative weighting procedures |
| Statistical inference | Conventional state-clustered and wild-cluster bootstrap inference |
| Parallel trends | Event-study specifications and pre-treatment trend diagnostics |
| Estimation window | Extended pre-treatment observation periods |
| State-level influence | Leave-one-treated-state-out sensitivity analysis |
| Placebo interventions | Alternative intervention dates |
| Gender decomposition | Separate male and female policy intensity estimates |
| Calendar effects | Matched-calendar-window comparisons |
| Economic significance | Equivalence testing |
| Statistical precision | Minimum detectable effects |

These exercises are used to assess the stability of the estimates and the plausibility of the identifying assumptions, rather than to select a preferred specification on the basis of statistical significance.

## Gender Heterogeneity and Statistical Precision

The gender-heterogeneity analysis is evaluated in terms of economic magnitude, statistical precision, specification sensitivity and identification, rather than solely in terms of rejection of a zero coefficient.

Gender contrasts are consolidated across individual-level fixed-effects models, binary DDD specifications and continuous policy intensity models.

### Equivalence Testing

Two One-Sided Tests (TOST) are used to assess whether estimated gender differentials fall within specified economic equivalence margins.

The equivalence margins are expressed in percentage-point terms, retaining the corresponding exposure units for continuous specifications.

An apparently informative null is conditional on the chosen margin and the model's identifying assumptions. Conventional equivalence under a particular margin can coexist with rejection of an exact zero difference and does not establish a causal absence of heterogeneity.

### Minimum Detectable Effects

Minimum detectable effects (MDEs) are calculated to assess the magnitude of gender differences that the available specifications are sufficiently precise to detect.

Where confidence intervals include zero but equivalence is not established, economically meaningful differences cannot be excluded.

This distinction is particularly relevant to the three-month employment horizon, where wider confidence intervals limit the conclusions that can be drawn from statistically insignificant estimates.

## Main Findings

### Descriptive Employment Continuity

Employment continuity is consistently higher among men throughout the observation period.

Between 2011 and 2015, weighted one-month employment continuity increases from approximately 97.3% to 97.5% among men, while declining from approximately 96.9% to 96.6% among women.

The corresponding gender gap widens from approximately 0.4 to 0.9 percentage points.

These descriptive differences motivate the subsequent regression analysis but do not establish a relationship with minimum wage policies.

### Minimum Wage Bindingness

The individual-level fixed-effects analysis identifies an association between higher minimum wage bindingness and a wider employment continuity gap in favor of men.

Across the 50-state sample, a 0.10 increase in the Kaitz index is associated with an increase of approximately 0.158 percentage points in male employment continuity and a decrease of approximately 0.013 percentage points in female employment continuity.

The estimated gender differential is approximately −0.171 percentage points.

These estimates represent conditional associations. Variation in the Kaitz index reflects changes in both statutory minimum wages and prevailing median wages, precluding a direct causal interpretation of the coefficients.

### Aggregate Employment Effects

The initial policy comparisons do not produce consistent evidence of an aggregate employment continuity response to the January 2015 minimum wage increases.

The analysis of policy-defined treatment cohorts identifies negative aggregate employment continuity estimates in the isolated treatment cohort, amounting to approximately 0.33 percentage points at one month and 1.57 percentage points at three months.

The broader treatment cohort does not yield similarly precise evidence of aggregate effects.

The negative aggregate estimates are therefore specific to the isolated cohort and remain conditional on the identifying assumptions.

### Gender-Specific Effects

The empirical analysis does not establish a robust causal difference between male and female employment responses to minimum wage increases.

Although selected specifications yield statistically significant gender differentials, these estimates are sensitive to the definition of minimum wage exposure, treatment-state selection, estimation windows and pre-treatment trend restrictions.

The extended 2011–2015 analysis of the broader treatment cohort provides conditional evidence against larger one-month gender differentials.

The estimated differential is approximately +0.049 percentage points, with a conventional 95% confidence interval of [−0.340, +0.437]. Equivalence within an illustrative margin of ±0.50 percentage points is established under conventional state-clustered inference.

The three-month analysis is considerably less informative. None of the 23 three-month binary DDD or intensity specifications establishes equivalence, even within the widest illustrative margin of ±1 percentage point in the corresponding exposure units.

The absence of statistically significant estimates in these specifications therefore cannot be interpreted as evidence that economically meaningful gender differences are absent.

### Concluding Assessment

The results do not yield a universally informative null regarding gender heterogeneity.

Rather, they provide conditional evidence of economically small gender differentials in several one-month specifications, substantial uncertainty at the three-month horizon and sensitivity to the operationalization of minimum wage exposure.

Changes in sign or magnitude across exposure, cohort and intervention definitions indicate specification sensitivity, although the different estimands should not be equated mechanically.

The analysis neither establishes a robust causal difference between male and female employment responses nor establishes that those responses are identical.

## Repository Structure

| File / Directory | Contents |
|---|---|
| [`notebooks/`](notebooks/) | Eight sequential Jupyter notebooks containing the complete empirical investigation |
| [`src/`](src/) | Supporting Python workflow functions |
| [`minimum_wage_and_job_stability.pdf`](minimum_wage_and_job_stability.pdf) | Full research paper |
| [`requirements.txt`](requirements.txt) | Python dependencies |
| `.gitignore` | Exclusion rules for local datasets and other files not intended for version control |
| [`LICENSE`](LICENSE) | Apache License, Version 2.0 |
| `README.md` | Research overview, methodology, findings and execution instructions |

## Notebook Execution Order

The empirical investigation is organized into eight sequential notebooks.

| Notebook | Purpose |
|---|---|
| [`01_cps_basic_matching.ipynb`](notebooks/01_cps_basic_matching.ipynb) | CPS longitudinal matching, employment continuity measures, sample construction and descriptive employment analysis |
| [`02_org_wages.ipynb`](notebooks/02_org_wages.ipynb) | Wage preparation, weighted wage distributions, gender wage differences and state-month median wages |
| [`03_minimum_wage_kaitz.ipynb`](notebooks/03_minimum_wage_kaitz.ipynb) | Minimum wage policy harmonization, Kaitz index construction and policy assignment audit |
| [`04_build_analysis_panels.ipynb`](notebooks/04_build_analysis_panels.ipynb) | Construction of individual-level, state-month and state-gender-month estimation datasets |
| [`05_fixed_effects_ols.ipynb`](notebooks/05_fixed_effects_ols.ipynb) | Weighted fixed-effects linear probability models, gender interactions, nonlinear specifications and model diagnostics |
| [`06_did_ddd_robustness.ipynb`](notebooks/06_did_ddd_robustness.ipynb) | DiD and DDD estimation, alternative policy comparisons, weighting sensitivity, bootstrap inference and pre-treatment diagnostics |
| [`07_extended_policy_evaluation.ipynb`](notebooks/07_extended_policy_evaluation.ipynb) | Policy-defined treatment cohorts, extended estimation windows, continuous policy intensity, pre-treatment diagnostics and statistical precision |
| [`08_policy_robustness_checks.ipynb`](notebooks/08_policy_robustness_checks.ipynb) | State-level influence analysis, placebo interventions, gender decomposition, consolidated estimates, equivalence testing and minimum detectable effects |

The notebooks should be executed in the indicated order, as subsequent stages rely on datasets and estimation outputs generated in earlier notebooks.

## Installation and Execution

### 1. Obtain the Repository

Clone the repository:

```bash
git clone https://github.com/camillasantopietro/minimum-wage-and-job-stability.git
cd minimum-wage-and-job-stability
```

Alternatively, download the repository using the GitHub **Code** menu.

### 2. Install Dependencies

From the repository root, install the required Python packages:

```bash
python -m pip install -r requirements.txt
```

### 3. Obtain the Source Data

Download the relevant datasets from IPUMS, CEPR and the historical minimum wage database using the links provided in the Data section.

Configure the local input and output paths specified in the notebooks before executing the analysis.

The source datasets and intermediate estimation files should be stored locally and are not included in the public repository.

### 4. Execute the Notebooks

Launch Jupyter from the repository root:

```bash
jupyter notebook
```

Open the `notebooks/` directory and execute Notebooks 01–08 in sequential order.

## Reproducibility

The repository contains the Python implementation of the empirical investigation, from the preparation of the original source datasets to the final estimation, robustness and identification exercises.

The notebooks document the data-processing procedures, methodological choices, estimation specifications, diagnostic checks, statistical outputs and interpretation of the results.

Intermediate datasets and estimation results are generated throughout the workflow, allowing the individual stages of the analysis to be inspected separately.

All reported specifications, confidence intervals, equivalence margins and identification qualifications are retained irrespective of their conventional statistical significance.

The notebooks can be consulted directly on GitHub. Local execution requires obtaining the source datasets and installing the required Python dependencies.

## Research Paper

The full 58-page research paper is available in [`minimum_wage_and_job_stability.pdf`](minimum_wage_and_job_stability.pdf).

The paper presents the theoretical framework, literature review, data construction, econometric methodology, empirical results, extended policy evaluation, identification diagnostics, limitations and supplementary statistical results.

The accompanying notebooks contain the empirical implementation and its supporting statistical outputs.

### Suggested Citation

Santopietro, C. (2026). *Minimum Wage Increases and Short-Term Job Stability: Testing for Gendered Effects in the US Labor Market*. Research paper. https://github.com/camillasantopietro/minimum-wage-and-job-stability

## Data Citations

### IPUMS CPS Basic Monthly

Flood, S., King, M., Rodgers, R., Ruggles, S., Warren, J. R., Backman, D., Breton, E., Cooper, G., Rivera Drew, J. A., Richards, S., Van Riper, D., & Williams, K. C. W. (2025). *IPUMS CPS: Version 13.0* [dataset]. IPUMS. https://doi.org/10.18128/D030.V13.0

### CEPR CPS Outgoing Rotation Group (ORG)

Center for Economic and Policy Research (CEPR). (n.d.). *CPS ORG Uniform Extracts* (Version 2.5) [dataset]. https://ceprdata.org/cps-uniform-data-extracts/

### Historical State and Sub-state Minimum Wages

Vaghul, K., & Zipperer, B. (2022). *Historical State and Sub-state Minimum Wages* [dataset]. https://github.com/benzipperer/historicalminwage

The datasets are provided by their respective institutions and authors. Original microdata are not redistributed through this repository.

## License

The original Python code in this repository is licensed under the **Apache License, Version 2.0**. See the [LICENSE](LICENSE) file for details.

The research paper remains subject to the author's copyright and is not licensed under Apache 2.0.

Third-party datasets, including IPUMS CPS, CEPR CPS ORG and minimum wage policy data, remain subject to their respective providers' licensing and usage conditions.

The Apache 2.0 license does not grant redistribution rights over third-party data or documentation.
