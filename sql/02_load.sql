-- 02_load.sql — Populate star schema dimensions and fact table from stg_employees

-- 1. Load dim_department
INSERT INTO dim_department (department_name)
SELECT DISTINCT department
FROM stg_employees
ORDER BY department;

-- 2. Load dim_job_role
INSERT INTO dim_job_role (job_role_name)
SELECT DISTINCT job_role
FROM stg_employees
ORDER BY job_role;

-- 3. Load dim_education_field
INSERT INTO dim_education_field (education_field_name)
SELECT DISTINCT education_field
FROM stg_employees
ORDER BY education_field;

-- 4. Load dim_demographics
INSERT INTO dim_demographics (gender, marital_status, age_band)
SELECT DISTINCT gender, marital_status, age_band
FROM stg_employees
ORDER BY gender, marital_status, age_band;

-- 5. Load dim_tenure_band (exact boundaries from docs/kpi_definitions.md)
INSERT INTO dim_tenure_band (tenure_band, min_years, max_years)
SELECT '0-2', 0, 2 FROM dual
UNION ALL
SELECT '3-5', 3, 5 FROM dual
UNION ALL
SELECT '6-10', 6, 10 FROM dual
UNION ALL
SELECT '11+', 11, NULL FROM dual;

-- 6. Load fact_employee via dimension lookups
INSERT INTO fact_employee (
    employee_number,
    department_id,
    job_role_id,
    education_field_id,
    demographics_id,
    tenure_band_id,
    attrition_flag,
    overtime_flag,
    business_travel,
    salary_band,
    age,
    daily_rate,
    distance_from_home,
    education,
    environment_satisfaction,
    hourly_rate,
    job_involvement,
    job_level,
    job_satisfaction,
    monthly_income,
    monthly_rate,
    num_companies_worked,
    percent_salary_hike,
    performance_rating,
    relationship_satisfaction,
    stock_option_level,
    total_working_years,
    training_times_last_year,
    work_life_balance,
    years_at_company,
    years_in_current_role,
    years_since_last_promotion,
    years_with_curr_manager
)
SELECT
    s.employee_number,
    d.department_id,
    jr.job_role_id,
    ef.education_field_id,
    dm.demographics_id,
    tb.tenure_band_id,
    s.attrition_flag,
    s.overtime_flag,
    s.business_travel,
    s.salary_band,
    s.age,
    s.daily_rate,
    s.distance_from_home,
    s.education,
    s.environment_satisfaction,
    s.hourly_rate,
    s.job_involvement,
    s.job_level,
    s.job_satisfaction,
    s.monthly_income,
    s.monthly_rate,
    s.num_companies_worked,
    s.percent_salary_hike,
    s.performance_rating,
    s.relationship_satisfaction,
    s.stock_option_level,
    s.total_working_years,
    s.training_times_last_year,
    s.work_life_balance,
    s.years_at_company,
    s.years_in_current_role,
    s.years_since_last_promotion,
    s.years_with_curr_manager
FROM stg_employees s
JOIN dim_department d
    ON s.department = d.department_name
JOIN dim_job_role jr
    ON s.job_role = jr.job_role_name
JOIN dim_education_field ef
    ON s.education_field = ef.education_field_name
JOIN dim_demographics dm
    ON s.gender = dm.gender
   AND s.marital_status = dm.marital_status
   AND s.age_band = dm.age_band
JOIN dim_tenure_band tb
    ON s.tenure_band = tb.tenure_band;

COMMIT;
