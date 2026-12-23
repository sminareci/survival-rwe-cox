# Survival Analysis of Lung Cancer Patients — NCCTG Dataset

## Business question
What is the association between sex and overall survival in lung cancer patients, after adjusting for age and baseline performance status?

## Data
- **Source:** NCCTG lung cancer dataset, bundled with the `lifelines` Python package (`lifelines.datasets.load_lung()`)
- **Size:** 228 patients × 10 columns
- **Outcome:** `time` = days from diagnosis to death or last follow-up; `status` = 1 if death, 0 if censored
- **Events:** 165 deaths, 63 censored (event rate 72.4%)
- **Median follow-up:** 255.5 days
- **Covariates used:** `age` (years), `sex` (1 = male, 2 = female, recoded to a binary `female` indicator), `ph.ecog` (ECOG performance status, physician-rated), `ph.karno` (Karnofsky performance score, physician-rated)

## Method
- Kaplan–Meier survival curves by sex, with log-rank test (`python/02_km.py`)
- Cox proportional hazards model with age, sex, ECOG, and Karnofsky as covariates (`python/03_cox.py`)
- Proportional hazards assumption checked via Schoenfeld residuals (`proportional_hazard_test`)

## Key findings

1. **Females have significantly longer survival.** Kaplan–Meier median survival is 426 days for females vs. 270 days for males (log-rank p = 0.0013). In the Cox model adjusting for age and performance status, females have a hazard ratio of **0.564 (95% CI 0.405–0.786, p = 0.001)** — roughly a 44% lower hazard of death compared with males.

2. **Performance status is the strongest predictor in the model.** Each 1-point increase in physician-rated ECOG (`ph.ecog`) is associated with a hazard ratio of **1.883 (95% CI 1.334–2.659, p < 0.0005)**. Age and Karnofsky score are not statistically significant after adjustment (p = 0.171 and p = 0.187, respectively).

3. **Model discrimination is modest.** Concordance = 0.632. That's typical for clinical survival models on a single registry — it indicates the covariates have real signal, but most variation in survival remains unexplained.

4. **Proportional hazards assumption is mostly satisfied.** Schoenfeld-residual tests pass for age (p = 0.98), sex (p = 0.28), and ECOG (p = 0.54). `ph.karno` is borderline (p = 0.049) — this is worth noting but not a blocker for the analysis; a rigorous follow-up would split follow-up time for that covariate or use a time-varying coefficient.

## Figures

![Kaplan-Meier by sex](outputs/figures/km_by_sex.png)
![Cox forest plot](outputs/figures/cox_forest.png)

## How to run
```
pip install -r requirements.txt
python3 python/01_eda.py
python3 python/02_km.py
python3 python/03_cox.py
```

## Files
- `python/01_eda.py` — loads the dataset and prints column/summary info
- `python/02_km.py` — Kaplan–Meier curves by sex, log-rank test, KM figure
- `python/03_cox.py` — Cox PH model, PH assumption test, forest plot, `outputs/cox_summary.csv`
- `outputs/figures/km_by_sex.png` — Kaplan–Meier curves
- `outputs/figures/cox_forest.png` — log hazard ratio forest plot
- `outputs/cox_summary.csv` — Cox model coefficient table

## Limitations
- **Observational data** — the associations are not causal. Residual confounding is possible; the covariates here are a small subset of what would matter in a full clinical analysis.
- **Small sample (N = 228, 163 events)** — estimates have wide confidence intervals, especially for covariates with less variation.
- **Single dataset** — NCCTG is a well-known teaching dataset; results are illustrative, not generalizable.
- **Borderline PH violation for `ph.karno`** — a rigorous analysis would use a time-varying coefficient or split the time axis for that covariate.
- **Recoding note:** the original NCCTG coding is `sex = 1 (male) / 2 (female)` and `status = 1 (censored) / 2 (dead)`. The `lifelines` version recodes `status` to `1 = event, 0 = censored` and leaves `sex` as 1/2. The script recodes sex to a binary `female` indicator so the HR is interpretable as "female vs male."