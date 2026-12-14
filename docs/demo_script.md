# 5-Minute Demo Script — Employee Attrition Analysis

## 1. Problem & Goal (0:00 – 0:30 | 30 seconds)
- **On screen:** `README.md` or `docs/kpi_definitions.md`.
- **Say:** "Hi everyone. My project is an Employee Attrition Analysis using the IBM HR Analytics dataset of 1,470 employees. The HR team wants to know who is leaving, where attrition is highest, and what factors are associated with turnover. My goal was to build one reproducible pipeline across Python, Oracle SQL, and Power BI where every single number matches across all tools."

## 2. Data & Cleaning (0:30 – 1:30 | 60 seconds)
- **On screen:** `src/clean_data.py` and `docs/cleaning_log.csv`.
- **Say:** "I kept the raw CSV untouched and wrote `src/clean_data.py` in pandas. It standardizes all 35 columns to `snake_case`, drops 3 constant columns, and checks for nulls, duplicate employee IDs, negative salaries, impossible ages, and tenure mismatches—all logged in `docs/cleaning_log.csv`. Zero rows were dropped, so we go from 1,470 raw rows to 1,470 clean rows, with 237 leavers and a 16.12% attrition rate. I also added exact tenure, salary, and age bands defined in `kpi_definitions.md`."

## 3. Oracle Model & Queries (1:30 – 2:30 | 60 seconds)
- **On screen:** `docs/er_diagram.md` and `docs/oracle_results.md`.
- **Say:** "Next, I loaded the clean data into a local Oracle database running in Docker. I designed a star schema with `fact_employee` in the center and five small dimension tables: department, job role, education field, demographics, and tenure band. Using `sql/03_analysis_queries.sql`, I computed department rates, a department-by-tenure matrix with `CASE WHEN`, and `RANK()` over job roles. I also created four reporting views in `04_views.sql` and a PL/SQL validation block in `05_validation.sql`."

## 4. Power BI Walkthrough (2:30 – 4:00 | 90 seconds)
- **On screen:** Power BI Desktop (or `powerbi/layout_spec.md` & `powerbi/measures.dax`).
- **Say:** "From Oracle, I exported the four views to CSV and built a 3-page Power BI dashboard using a neutral grey theme with one red highlight for attrition. On Page 1, Overview, we have five KPI cards at the top, attrition by department and tenure band, and synced slicers for department, gender, and job level. On Page 2, Drivers, we see overtime, salary band, age band, marital status, and a department-to-job-role drill-down. On Page 3, Employee Detail, HR can inspect individual leavers with conditional formatting."

## 5. Validation & Reconciliation (4:00 – 4:45 | 45 seconds)
- **On screen:** `docs/reconciliation.md` and `docs/test_log.md`.
- **Say:** "To prove the numbers are trustworthy, I wrote `src/reconcile.py` to independently compare the raw CSV, clean CSV, Oracle views, and Power BI expected values. Every metric—1,470 employees, 237 leavers, 16.12% overall, and every department and tenure band—matched with PASS. I also documented boundary and data-quality tests in `docs/test_log.md`."

## 6. Key Insights & Recommendations (4:45 – 5:30 | 45 seconds)
- **On screen:** `docs/insights.md` and `images/09_attrition_by_overtime.png`.
- **Say:** "Finally, three key findings stand out: overtime is associated with 30.53% attrition versus 10.44% without overtime; employees in their first 0 to 2 years leave at 29.82%; and employees earning under 3,000 leave at 28.61%, led by Sales Representatives at 39.76%. My recommendations are to monitor overtime, strengthen 0-to-2-year onboarding, and benchmark entry-level pay. Thank you!"
