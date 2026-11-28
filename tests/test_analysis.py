"""Smoke/regression tests against the supplied course data."""
from pathlib import Path
import numpy as np
import pytest
from scipy import stats
from src.analysis import load_data, t_mean_interval, welch_difference_ci, wilson_proportion_ci, tukey_outliers

ROOT=Path(__file__).resolve().parents[1]

@pytest.fixture(scope="module")
def data():
    return load_data(ROOT/'data'/'hypertension.csv')


def test_integrity_and_groups(data):
    assert data.shape == (100, 5)
    assert data['group'].value_counts().to_dict() == {2:60, 1:40}
    assert not data.duplicated().any()


def test_descriptives(data):
    young=data.query('group == 1')
    adult=data.query('group == 2')
    assert young['systolic_before_mmhg'].mean() == pytest.approx(123.425)
    assert adult['systolic_before_mmhg'].mean() == pytest.approx(127.4833333)
    assert len(tukey_outliers(data['systolic_after_60min_mmhg'])) == 5


def test_regression_extrapolation(data):
    young=data.query('group == 1')
    x=young['total_cholesterol_mg_dl']; y=young['systolic_after_60min_mmhg']
    lr=stats.linregress(x,y)
    assert lr.slope == pytest.approx(.59870338)
    assert lr.rvalue**2 == pytest.approx(.5602, abs=.0002)
    assert 105 < x.min()
    assert lr.slope*105+lr.intercept == pytest.approx(70.641679,abs=.001)


def test_adult_mean_ci(data):
    adult=data.query('group == 2')['systolic_before_mmhg']
    lo,hi=t_mean_interval(adult,.95)
    assert lo == pytest.approx(123.89548,abs=.001)
    assert hi == pytest.approx(131.07118,abs=.001)
    assert lo < 130 < hi


def test_welch_conclusion(data):
    adult=data.query('group == 2')['systolic_after_60min_mmhg']
    young=data.query('group == 1')['systolic_after_60min_mmhg']
    result=welch_difference_ci(adult,young)
    assert result['estimate']==pytest.approx(3.55)
    assert result['low'] < 0 < result['high']
    assert result['p_value'] > 0.05


def test_proportion(data):
    count=int((data['systolic_before_mmhg']>=130).sum())
    assert count==35
    lo,hi=wilson_proportion_ci(count,100,.99)
    assert (lo,hi)==pytest.approx((.23999194,.47867427))
    assert stats.binomtest(count,100,.30).pvalue > 0.05


def test_paired_adult_findings(data):
    adult=data.query('group == 2')
    change=adult['systolic_before_mmhg']-adult['systolic_after_60min_mmhg']
    assert change.mean()==pytest.approx(4.0333333)
    assert stats.shapiro(change).pvalue < .05
    assert stats.ttest_1samp(change,0).pvalue < .05
    assert stats.wilcoxon(change,zero_method='wilcox').pvalue < .05
    assert stats.binomtest(int((change>0).sum()),int((change!=0).sum()),.5).pvalue < .05
