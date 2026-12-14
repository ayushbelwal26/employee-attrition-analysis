-- 04_views.sql — Reporting views for Power BI and downstream analysis

CREATE OR REPLACE VIEW vw_employee_detail AS
SELECT
    f.employee_number,
    d.department_name AS department,
    jr.job_role_name AS job_role,
    ef.education_field_name AS education_field,
    dm.gender,
    dm.marital_status,
    dm.age_band,
    tb.tenure_band,
    f.salary_band,
    f.business_travel,
    f.age,
    f.job_level,
    f.monthly_income,
    f.years_at_company,
    f.total_working_years,
    f.job_satisfaction,
    f.work_life_balance,
    f.environment_satisfaction,
    f.overtime_flag,
    f.attrition_flag
FROM fact_employee f
JOIN dim_department d ON f.department_id = d.department_id
JOIN dim_job_role jr ON f.job_role_id = jr.job_role_id
JOIN dim_education_field ef ON f.education_field_id = ef.education_field_id
JOIN dim_demographics dm ON f.demographics_id = dm.demographics_id
JOIN dim_tenure_band tb ON f.tenure_band_id = tb.tenure_band_id;

CREATE OR REPLACE VIEW vw_attrition_by_department AS
SELECT
    d.department_name AS department,
    COUNT(*) AS total_employees,
    SUM(f.attrition_flag) AS attrition_count,
    ROUND(100 * SUM(f.attrition_flag) / COUNT(*), 2) AS attrition_rate_pct,
    ROUND(AVG(f.monthly_income), 2) AS avg_monthly_income,
    ROUND(AVG(f.years_at_company), 2) AS avg_years_at_company
FROM fact_employee f
JOIN dim_department d ON f.department_id = d.department_id
GROUP BY d.department_name;

CREATE OR REPLACE VIEW vw_attrition_by_tenure AS
SELECT
    tb.tenure_band,
    tb.min_years,
    COUNT(*) AS total_employees,
    SUM(f.attrition_flag) AS attrition_count,
    ROUND(100 * SUM(f.attrition_flag) / COUNT(*), 2) AS attrition_rate_pct
FROM fact_employee f
JOIN dim_tenure_band tb ON f.tenure_band_id = tb.tenure_band_id
GROUP BY tb.tenure_band, tb.min_years;

CREATE OR REPLACE VIEW vw_attrition_summary AS
SELECT
    COUNT(*) AS total_employees,
    SUM(attrition_flag) AS attrition_count,
    ROUND(100 * SUM(attrition_flag) / COUNT(*), 2) AS attrition_rate_pct,
    ROUND(AVG(monthly_income), 2) AS avg_monthly_income,
    ROUND(AVG(years_at_company), 2) AS avg_years_at_company,
    ROUND(100 * SUM(overtime_flag) / COUNT(*), 2) AS overtime_share_pct,
    ROUND(AVG(job_satisfaction), 2) AS avg_job_satisfaction
FROM fact_employee;
