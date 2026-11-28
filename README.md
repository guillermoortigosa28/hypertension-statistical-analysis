# Blood Pressure Measurements — Statistical Analysis

A reproducible **Python statistical-analysis case study** built from a 2025–26 master's coursework dataset (100 records, 2 age groups). The analysis covers descriptive statistics, distribution diagnostics, regression, model validation, confidence intervals and hypothesis testing.

> **Educational case study — not clinical evidence.** The data record blood pressure before and 60 minutes after tablet ingestion, but do **not** include an untreated control group or documented randomization. Results cannot establish that the tablet caused the observed change or that it is effective or safe.

## Project highlights

| Topic | Key finding | Proper interpretation |
|---|---|---|
| Descriptive statistics | Average baseline BP: **123.43** mmHg (≤35) and **127.48** mmHg (>35) | Differences and dispersion in these sampled groups |
| Cholesterol–BP regression (≤35) | **r = 0.748**, **R² = 0.560**, slope ≈ **0.599 mmHg per mg/dL** | Positive *sample association*, not a causal effect |
| Required prediction at 105 mg/dL | **70.64 mmHg** | **Invalid for reliable application**: below observed young-group range **164–214 mg/dL** |
| Adult mean vs 130 mmHg | t-test **p = 0.166** | Insufficient evidence to reject H₀; cannot prove equality |
| Post-measurement adult vs young | Welch 95% CI (adult − young): **[−1.79, 8.89] mmHg** | No detected difference at the 5% level |
| Initial BP ≥130 mmHg | **35/100**; 99% Wilson CI **[0.240, 0.479]** | Threshold proportion in the supplied sample only |
| Adults: paired before − after | Mean change **4.03 mmHg**, 95% t CI **[1.90, 6.17]**, paired t **p = 0.00036** | Statistically detectable *temporal change*; causal efficacy **not established** |

The adult within-person differences deviate from normality by Shapiro–Wilk (**p≈0.00034**); Wilcoxon and sign-test sensitivity checks also identify nonzero change. Five-fold cross-validation adds an exploratory perspective on model performance (R²≈0.512 for cholesterol only vs ≈0.696 when baseline BP is added).

## Visualizations

![Grouped systolic pressure distributions and paired measurements](figures/01_blood_pressure_overview.png)

![Cholesterol–pressure regression and residual diagnostics](figures/03_regression_diagnostics.png)

![Adult paired differences](figures/04_adult_paired_change.png)

Additional Q–Q plots are available in [`figures/02_qq_plots_pressure.png`](figures/02_qq_plots_pressure.png).

## Project structure

```text
hypertension-statistical-analysis/
├── data/
│   ├── hypertension.csv             # 100 original measurements; standardized headers
│   └── README.md                    # data dictionary and sharing caveat
├── notebooks/
│   └── hypertension_statistical_analysis.ipynb
├── figures/
│   ├── 01_blood_pressure_overview.png
│   ├── 02_qq_plots_pressure.png
│   ├── 03_regression_diagnostics.png
│   └── 04_adult_paired_change.png
├── src/
│   ├── __init__.py
│   └── analysis.py                  # reusable statistical helpers
├── tests/
│   └── test_analysis.py
├── METHODOLOGY.md                  # assumptions, improvements, limitations
├── requirements.txt
├── requirements-dev.txt
└── .gitignore
```

## Reproduce the analysis

Python 3.10+ recommended. From the repository root:

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
jupyter lab notebooks/hypertension_statistical_analysis.ipynb
```

Open the notebook and select **Run All**. It reads `data/hypertension.csv` with relative paths and regenerates the figures under `figures/`. To run numerical regression tests:

```bash
pip install -r requirements-dev.txt
python -m pytest -q
```

## Methods

- Sample summary statistics, CV, quantiles, Tukey outliers, Shapiro–Wilk and Q–Q plots
- Pearson correlation and simple least-squares regression with residual diagnostics
- Five-fold cross-validation for exploratory models
- One-sample Student-t CIs and hypothesis test for a mean
- Independent two-group Welch t test and CI
- Wilson proportion CI and exact two-sided binomial test
- Paired t, Wilcoxon signed-rank, sign test and bootstrap mean CI for paired differences

See [`METHODOLOGY.md`](METHODOLOGY.md) for method selection, assumptions and corrections.

## Data rights, privacy and limitations

The data were provided for a university exercise. The original spreadsheet has no direct personal identifiers, but this does **not** establish anonymization or permission to redistribute. **Before publishing this GitHub repository, verify with the data owner/course provider that you are authorized to share these measurements; if not, remove/replace `data/hypertension.csv`.** No license for the underlying dataset is implied by this repository.

The fixed 40/60 age-group makeup, undocumented sampling process, absence of a control group, limited sample size, and lack of external validation preclude population-wide clinical and causal claims.

## Origin

Reworked from the author's master's-level statistics evaluation exercise (2025–2026). The original question sheet and original notebook are not redistributed in this public-facing project. All numerical conclusions were recomputed from the supplied workbook.
