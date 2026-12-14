# Test Log — Employee Attrition Analysis

| ID | Test Case | Expected | Actual | Pass / Fail |
| :--- | :--- | :--- | :--- | :---: |
| **T01** | Row count parity (raw CSV vs clean CSV vs Oracle `stg_employees` vs `fact_employee` vs `vw_employee_detail`) | `1,470` rows in all 5 | `1,470` in all 5 (`src/reconcile.py` & `05_validation.sql`) | `PASS` |
| **T02** | Attrition count parity across tools | `237` leavers in raw CSV, clean CSV, Oracle, `expected_values.md` | `237` across all 4 sources (`src/reconcile.py`) | `PASS` |
| **T03** | Overall attrition rate parity across tools | `16.12%` across all sources | `16.12%` across raw CSV, clean CSV, Oracle, `expected_values.md` | `PASS` |
| **T04** | Attrition rate by department (Sales, HR, R&D) | Sales `20.63%`, HR `19.05%`, R&D `13.84%` | Exact match across raw CSV, clean CSV, Oracle, `expected_values.md` | `PASS` |
| **T05** | Attrition rate by tenure band (`0-2`, `3-5`, `6-10`, `11+`) | `29.82%`, `13.82%`, `12.28%`, `8.13%` | Exact match across raw CSV, clean CSV, Oracle, `expected_values.md` | `PASS` |
| **T06** | Tenure band boundary values (`years_at_company` 2/3, 5/6, 10/11) | `2→0-2`, `3→3-5`, `5→3-5`, `6→6-10`, `10→6-10`, `11→11+` | Verified programmatically (`2→0-2`, `3→3-5`, `5→3-5`, `6→6-10`, `10→6-10`, `11→11+`) | `PASS` |
| **T07** | Missing tenure / blank band check | `0` nulls or blanks in `years_at_company`, `tenure_band`, `salary_band`, `age_band`, `overtime_flag` | `0` nulls/blanks in clean CSV and Oracle `NOT NULL` constraints | `PASS` |
| **T08** | Salary outliers (`monthly_income` > 1.5×IQR upper fence) | Outliers identified and retained without silent deletion | `114` rows above `16,581.0` (`max = 19,999`) retained; `1,470` rows preserved | `PASS` |
| **T09** | Small-group count visibility (HR dept `n=63`, `56+` age `n=47`) | Counts displayed alongside every rate in EDA, SQL, and Power BI docs | HR (`12/63`) and `56+` (`8/47`) reported with counts | `PASS` |
| **T10** | Acceptance Criterion 1: Attrition rate correct by department and tenure | Exact match across CSV, Python, Oracle | `PASS` in `docs/reconciliation.md` | `PASS` |
| **T11** | Acceptance Criterion 2: At least 3 insights supported by charts | ≥ 3 insights backed by PNG charts in `images/` | `11` PNG charts generated in `images/`, `3+` insights in `docs/insights.md` (Power BI visual check pending) | `PASS` (Python/EDA) / `Pending: Power BI` |
| **T12** | Acceptance Criterion 3: Slicers for department and gender in Power BI | Interactive slicers on all 3 Power BI pages | `Pending: Power BI` | `Pending: Power BI` |
| **T13** | Acceptance Criterion 4: Totals match across CSV, Python, Oracle, and Power BI | `1,470` / `237` / `16.12%` match in Power BI cards | CSV/Python/Oracle `PASS`; Power BI Desktop visual check `Pending: Power BI` | `Pending: Power BI` |
