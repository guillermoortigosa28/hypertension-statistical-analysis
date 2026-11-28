# Methodology and corrections to the original assignment

This version maintains the assignment's exercise structure but fixes methodological and communication issues.

1. **Grouping & quality:** Use the provided `group` column, validate the age cutoff, inspect missingness and duplicates, and describe all 100 observations.
2. **Descriptive statistics:** Standard deviation is expressed in mmHg; variance is in mmHg². CV is contextual, not a universal pass/fail measure of the mean's representativeness. Kurtosis is *excess kurtosis*; a change in kurtosis is not evidence of clinical improvement.
3. **Normality & outliers:** Shapiro–Wilk tests and Q–Q plots are descriptive diagnostics, not proofs of normality; Tukey outliers are flags, not automatically bad records. Adult paired differences are conspicuously non-normal.
4. **Linear regression:** Pearson r measures sample linear association, not causality. The simple model's slope is significant (p≈2.81e-8), but a significant slope does not establish clinical usefulness. R²≈0.560 represents the share of **sample variance** accounted for by the fitted line, not a causal percentage. The requested 105 mg/dL lies **below** the observed 164–214 mg/dL young-group range: its estimated pressure (≈70.64 mmHg) is an out-of-range extrapolation. The hypothetical +5 mg/dL comparison is between model predictions, not evidence for intervening on an individual patient.
5. **Model improvement:** Compare pre-specified predictors under shuffled five-fold cross-validation. With n=40, CV estimates are unstable and these models are exploratory, not clinically validated.
6. **Adult mean:** Use Student-t CIs for unknown population SD; test H0: mean =130. Failure to reject is *not proof of equality*.
7. **Adult vs young:** Use Welch's t and a Welch CI (no assumption of equal group variances); this is a difference between groups, **not** evidence that age itself caused a difference.
8. **Threshold proportion:** Report the share at or above 130 mmHg *in this sample*. Use a Wilson 99% interval and exact two-sided binomial test for H0: p=0.30. Clinical diagnostic labels and population-generalization are deliberately avoided.
9. **Paired before vs after, adults:** Work with within-person differences. Report paired t and mean t-CI, but also inspect differences for normality and include Wilcoxon and a simple sign test as sensitivity analyses. A sample-level change after 60 minutes does **not establish medication efficacy** in the absence of an untreated control or randomization.

Other limitations: small subgroup sample sizes, sampling mechanism unknown, potentially nonrepresentative age-group allocation, residual confounding, and lack of external validation.
