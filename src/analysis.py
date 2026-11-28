"""Reusable, testable statistical functions.

This project is an educational reanalysis, not an evaluation of causal treatment efficacy.
"""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats


REQUIRED_COLUMNS = {
    "group", "age_years", "systolic_before_mmhg",
    "systolic_after_60min_mmhg", "total_cholesterol_mg_dl",
}


def load_data(path: str | Path) -> pd.DataFrame:
    """Load the five-column course dataset and check basic structural assumptions."""
    df = pd.read_csv(path)
    if set(df.columns) != REQUIRED_COLUMNS:
        raise ValueError(f"Unexpected dataset columns: {set(df.columns) ^ REQUIRED_COLUMNS}")
    if df.empty or df.isna().any().any():
        raise ValueError("Dataset must be non-empty and free of missing values")
    if not set(df["group"].unique()).issubset({1, 2}):
        raise ValueError("Unknown group code")
    expected = np.where(df["age_years"] <= 35, 1, 2)
    if not np.array_equal(df["group"].to_numpy(), expected):
        raise ValueError("Group labels do not match the documented age cutoff")
    for col in ("age_years", "systolic_before_mmhg", "systolic_after_60min_mmhg", "total_cholesterol_mg_dl"):
        if not np.isfinite(df[col]).all():
            raise ValueError(f"Non-finite values in {col}")
    return df


def t_mean_interval(values, confidence: float = 0.95):
    """Student-t CI for a population mean with unknown population SD."""
    a = np.asarray(values, dtype=float)
    if len(a) < 2 or not 0 < confidence < 1:
        raise ValueError("Need at least two values and a confidence in (0,1)")
    return stats.t.interval(confidence, df=len(a)-1, loc=a.mean(), scale=stats.sem(a))


def welch_difference_ci(group_a, group_b, confidence: float = 0.95):
    """Welch-Satterthwaite CI for mean(group_a) - mean(group_b)."""
    a, b = np.asarray(group_a, dtype=float), np.asarray(group_b, dtype=float)
    if min(len(a), len(b)) < 2:
        raise ValueError("Need at least two values per group")
    va, vb = a.var(ddof=1), b.var(ddof=1)
    na, nb = len(a), len(b)
    sa, sb = va / na, vb / nb
    se = np.sqrt(sa + sb)
    df = (sa + sb) ** 2 / (sa**2 / (na - 1) + sb**2 / (nb - 1))
    estimate = a.mean() - b.mean()
    low, high = stats.t.interval(confidence, df=df, loc=estimate, scale=se)
    return dict(estimate=estimate, df=df, low=low, high=high, p_value=stats.ttest_ind(a,b,equal_var=False).pvalue)


def wilson_proportion_ci(successes: int, trials: int, confidence: float = 0.99):
    """Wilson score interval for a single Bernoulli proportion."""
    if not (0 <= successes <= trials and trials > 0 and 0 < confidence < 1):
        raise ValueError("Invalid successes/trials/confidence")
    z = stats.norm.ppf((1 + confidence)/2)
    phat = successes / trials
    denominator = 1 + z**2/trials
    center = (phat + z**2/(2*trials))/denominator
    margin = z*np.sqrt(phat*(1-phat)/trials + z**2/(4*trials**2))/denominator
    return center - margin, center + margin


def tukey_outliers(values):
    """Return a Series marking observations outside 1.5 times the IQR fences."""
    a = pd.Series(values)
    q1, q3 = a.quantile([0.25,0.75])
    iqr = q3-q1
    return a[(a < q1-1.5*iqr) | (a > q3+1.5*iqr)]
