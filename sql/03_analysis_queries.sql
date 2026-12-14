-- 03_analysis_queries.sql — Oracle SQL analysis queries

-- Query 1: Overall Totals and Attrition Rate
SELECT
    COUNT(*) AS total_employees,
    SUM(attrition_flag) AS attrition_count,
    ROUND(100 * SUM(attrition_flag) / COUNT(*), 2) AS attrition_rate_pct
FROM fact_employee;

-- Query 2: Attrition Rate by Department
SELECT
    d.department_name AS department,
    COUNT(*) AS headcount,
    SUM(f.attrition_flag) AS leavers,
    ROUND(100 * SUM(f.attrition_flag) / COUNT(*), 2) AS attrition_rate_pct
FROM fact_employee f
JOIN dim_department d ON f.department_id = d.department_id
GROUP BY d.department_name
ORDER BY attrition_rate_pct DESC;

-- Query 3: Attrition Rate by Job Role
SELECT
    jr.job_role_name AS job_role,
    COUNT(*) AS headcount,
    SUM(f.attrition_flag) AS leavers,
    ROUND(100 * SUM(f.attrition_flag) / COUNT(*), 2) AS attrition_rate_pct
FROM fact_employee f
JOIN dim_job_role jr ON f.job_role_id = jr.job_role_id
GROUP BY jr.job_role_name
ORDER BY attrition_rate_pct DESC;

-- Query 4: Attrition Rate by Tenure Band
SELECT
    tb.tenure_band,
    COUNT(*) AS headcount,
    SUM(f.attrition_flag) AS leavers,
    ROUND(100 * SUM(f.attrition_flag) / COUNT(*), 2) AS attrition_rate_pct
FROM fact_employee f
JOIN dim_tenure_band tb ON f.tenure_band_id = tb.tenure_band_id
GROUP BY tb.tenure_band, tb.min_years
ORDER BY tb.min_years;

-- Query 5: Attrition Rate by Salary Band
SELECT
    f.salary_band,
    COUNT(*) AS headcount,
    SUM(f.attrition_flag) AS leavers,
    ROUND(100 * SUM(f.attrition_flag) / COUNT(*), 2) AS attrition_rate_pct
FROM fact_employee f
GROUP BY f.salary_band
ORDER BY attrition_rate_pct DESC;

-- Query 6: Attrition Rate by Age Band
SELECT
    dm.age_band,
    COUNT(*) AS headcount,
    SUM(f.attrition_flag) AS leavers,
    ROUND(100 * SUM(f.attrition_flag) / COUNT(*), 2) AS attrition_rate_pct
FROM fact_employee f
JOIN dim_demographics dm ON f.demographics_id = dm.demographics_id
GROUP BY dm.age_band
ORDER BY dm.age_band;

-- Query 7: Attrition Rate by Gender
SELECT
    dm.gender,
    COUNT(*) AS headcount,
    SUM(f.attrition_flag) AS leavers,
    ROUND(100 * SUM(f.attrition_flag) / COUNT(*), 2) AS attrition_rate_pct
FROM fact_employee f
JOIN dim_demographics dm ON f.demographics_id = dm.demographics_id
GROUP BY dm.gender
ORDER BY attrition_rate_pct DESC;

-- Query 8: Attrition Rate by Overtime
SELECT
    CASE WHEN f.overtime_flag = 1 THEN 'Yes' ELSE 'No' END AS over_time,
    COUNT(*) AS headcount,
    SUM(f.attrition_flag) AS leavers,
    ROUND(100 * SUM(f.attrition_flag) / COUNT(*), 2) AS attrition_rate_pct
FROM fact_employee f
GROUP BY f.overtime_flag
ORDER BY attrition_rate_pct DESC;

-- Query 9: Attrition Rate by Marital Status
SELECT
    dm.marital_status,
    COUNT(*) AS headcount,
    SUM(f.attrition_flag) AS leavers,
    ROUND(100 * SUM(f.attrition_flag) / COUNT(*), 2) AS attrition_rate_pct
FROM fact_employee f
JOIN dim_demographics dm ON f.demographics_id = dm.demographics_id
GROUP BY dm.marital_status
ORDER BY attrition_rate_pct DESC;

-- Query 10: Department x Tenure Band Attrition Matrix
SELECT
    d.department_name AS department,
    ROUND(100 * SUM(CASE WHEN tb.tenure_band = '0-2'  AND f.attrition_flag = 1 THEN 1 ELSE 0 END) /
          NULLIF(SUM(CASE WHEN tb.tenure_band = '0-2'  THEN 1 ELSE 0 END), 0), 2) AS rate_0_2_pct,
    ROUND(100 * SUM(CASE WHEN tb.tenure_band = '3-5'  AND f.attrition_flag = 1 THEN 1 ELSE 0 END) /
          NULLIF(SUM(CASE WHEN tb.tenure_band = '3-5'  THEN 1 ELSE 0 END), 0), 2) AS rate_3_5_pct,
    ROUND(100 * SUM(CASE WHEN tb.tenure_band = '6-10' AND f.attrition_flag = 1 THEN 1 ELSE 0 END) /
          NULLIF(SUM(CASE WHEN tb.tenure_band = '6-10' THEN 1 ELSE 0 END), 0), 2) AS rate_6_10_pct,
    ROUND(100 * SUM(CASE WHEN tb.tenure_band = '11+'  AND f.attrition_flag = 1 THEN 1 ELSE 0 END) /
          NULLIF(SUM(CASE WHEN tb.tenure_band = '11+'  THEN 1 ELSE 0 END), 0), 2) AS rate_11_plus_pct
FROM fact_employee f
JOIN dim_department d ON f.department_id = d.department_id
JOIN dim_tenure_band tb ON f.tenure_band_id = tb.tenure_band_id
GROUP BY d.department_name
ORDER BY d.department_name;

-- Query 11: Job Roles Ranked by Attrition Rate (Minimum 20 Employees)
SELECT
    jr.job_role_name AS job_role,
    COUNT(*) AS headcount,
    SUM(f.attrition_flag) AS leavers,
    ROUND(100 * SUM(f.attrition_flag) / COUNT(*), 2) AS attrition_rate_pct,
    RANK() OVER (ORDER BY ROUND(100 * SUM(f.attrition_flag) / COUNT(*), 2) DESC) AS attrition_rank,
    DENSE_RANK() OVER (ORDER BY ROUND(100 * SUM(f.attrition_flag) / COUNT(*), 2) DESC) AS attrition_dense_rank
FROM fact_employee f
JOIN dim_job_role jr ON f.job_role_id = jr.job_role_id
GROUP BY jr.job_role_name
HAVING COUNT(*) >= 20
ORDER BY attrition_rate_pct DESC;

-- Query 12: Average Monthly Income of Leavers vs Stayers per Department
SELECT
    d.department_name AS department,
    ROUND(AVG(CASE WHEN f.attrition_flag = 0 THEN f.monthly_income END), 2) AS avg_income_stayers,
    ROUND(AVG(CASE WHEN f.attrition_flag = 1 THEN f.monthly_income END), 2) AS avg_income_leavers,
    ROUND(
        AVG(CASE WHEN f.attrition_flag = 0 THEN f.monthly_income END)
        - AVG(CASE WHEN f.attrition_flag = 1 THEN f.monthly_income END),
        2
    ) AS income_gap
FROM fact_employee f
JOIN dim_department d ON f.department_id = d.department_id
GROUP BY d.department_name
ORDER BY income_gap DESC;

-- Query 13: Data Quality Check for NULLs and Duplicate Employee Numbers
SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT employee_number) AS distinct_employees,
    COUNT(*) - COUNT(DISTINCT employee_number) AS duplicate_employee_numbers,
    SUM(CASE WHEN monthly_income IS NULL OR years_at_company IS NULL OR attrition_flag IS NULL THEN 1 ELSE 0 END) AS null_key_measures
FROM fact_employee;
