# Data Quality Report — Employee Attrition Analysis

## 1. Summary of Automated Quality Checks (`docs/cleaning_log.csv`)

| Check | Scope / Rule | What Was Found | What Was Done |
| :--- | :--- | :--- | :--- |
| **Null Values** | All 35 raw columns (`1,470` rows) | `0` missing/null values across the entire dataset | Verified and logged; no imputation required |
| **Full-Row & Key Duplicates** | Exact duplicate rows and duplicate `employee_number` | `0` duplicate full rows; `0` duplicate `employee_number` values (`1,470` distinct) | Verified in both Python (`src/clean_data.py`) and Oracle (`03_analysis_queries.sql` Query 13) |
| **Constant Columns** | Zero-variance columns (`employee_count = 1`, `over18 = 'Y'`, `standard_hours = 80`) | `3` constant columns affecting all `1,470` rows | Dropped in `data/clean/employees_clean.csv` and logged in `docs/cleaning_log.csv` |
| **Non-Positive Income** | `monthly_income <= 0` | `0` rows affected (`min = 1,009`) | Passed; no rows removed |
| **Impossible Ages** | `age < 18` or `age > 65` | `0` rows affected (all ages within `18–65`) | Passed; no rows removed |
| **Tenure Consistency** | `years_at_company > total_working_years` | `0` rows affected | Passed; no rows removed |
| **Inconsistent Categories** | Leading/trailing whitespace, typos, mixed case across 8 text columns | `0` unexpected values after stripping whitespace | Stripped whitespace (`str.strip()`) and validated against expected category sets |

---

## 2. Outlier Analysis (`monthly_income` and `years_at_company`)
- **`monthly_income`**: Range `1,009` to `19,999` (Q1 = `2,911.0`, median = `4,919.0`, Q3 = `8,379.0`, IQR upper fence = `16,581.0`). There are `114` values above the 1.5×IQR upper fence, representing legitimate senior/executive roles (`Manager`, `Research Director`). **Action:** Retained all values without capping or deletion.
- **`years_at_company`**: Range `0` to `40` (Q1 = `3.0`, median = `5.0`, Q3 = `9.0`, IQR upper fence = `18.0`). There are `104` values above the 1.5×IQR upper fence, representing long-tenured employees. **Action:** Retained all values and grouped `11+` into the top tenure band.

---

## 3. Dataset Limitations
1. **Synthetic IBM Sample:** The dataset is a synthetic HR dataset created by IBM data scientists, so patterns may be cleaner than real-world HRIS extracts.
2. **Single Point-in-Time Snapshot:** There are no hire dates, termination dates, or longitudinal monthly records, which prevents survival/cohort analysis over calendar time.
3. **Small Subgroup Sizes:** The **Human Resources** department has only `63` employees (`12` leavers) and the `56+` age band has only `47` employees (`8` leavers), so percentage rates in small groups are sensitive to small count changes.
