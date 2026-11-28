# Dataset and sharing notice

`hypertension.csv` contains the **100 rows** provided with the UCM master's coursework assignment (academic year 2025–26). The project was derived from the supplied `HIPERTENSION.xlsx` file, with column names standardized to English and values otherwise preserved.

| Column | Description |
|---|---|
| `group` | 1: age <= 35 (40 records); 2: age > 35 (60 records) |
| `age_years` | Age, in years |
| `systolic_before_mmhg` | Systolic blood pressure before administration, mmHg |
| `systolic_after_60min_mmhg` | Systolic blood pressure 60 minutes later, mmHg |
| `total_cholesterol_mg_dl` | Total cholesterol, mg/dL |

There are no directly identifying names or IDs in the spreadsheet. **This alone does not establish that the observations are anonymous or that the dataset may be redistributed.** Before uploading publicly, obtain permission from the data owner/course provider if needed and assess applicable privacy obligations. If permission is not available, remove `data/hypertension.csv` before publishing and provide authorized or synthetic data instead; without data, the notebook is not fully reproducible.

The dataset is provided for statistical learning. There is no randomized untreated control group, no clinical provenance or treatment-adherence information, and no basis for conclusions about drug efficacy, safety or causality. The intentionally fixed age-group composition also limits prevalence inference to a wider population.
