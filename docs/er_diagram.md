# Oracle Data Model & ER Diagram — Employee Attrition Analysis

## 1. Star Schema ER Diagram (Oracle XE)

```mermaid
erDiagram
    dim_department ||--o{ fact_employee : "employs"
    dim_job_role ||--o{ fact_employee : "defines"
    dim_education_field ||--o{ fact_employee : "classifies"
    dim_demographics ||--o{ fact_employee : "profiles"
    dim_tenure_band ||--o{ fact_employee : "bands"

    dim_department {
        NUMBER department_id PK
        VARCHAR2 department_name UK
    }

    dim_job_role {
        NUMBER job_role_id PK
        VARCHAR2 job_role_name UK
    }

    dim_education_field {
        NUMBER education_field_id PK
        VARCHAR2 education_field_name UK
    }

    dim_demographics {
        NUMBER demographics_id PK
        VARCHAR2 gender
        VARCHAR2 marital_status
        VARCHAR2 age_band
    }

    dim_tenure_band {
        NUMBER tenure_band_id PK
        VARCHAR2 tenure_band UK
        NUMBER min_years
        NUMBER max_years
    }

    fact_employee {
        NUMBER employee_number PK
        NUMBER department_id FK
        NUMBER job_role_id FK
        NUMBER education_field_id FK
        NUMBER demographics_id FK
        NUMBER tenure_band_id FK
        NUMBER attrition_flag
        NUMBER over_time_flag
        VARCHAR2 over_18
        VARCHAR2 business_travel
        VARCHAR2 salary_band
        NUMBER age
        NUMBER daily_rate
        NUMBER distance_from_home
        NUMBER education
        NUMBER employee_count
        NUMBER environment_satisfaction
        NUMBER hourly_rate
        NUMBER job_involvement
        NUMBER job_level
        NUMBER job_satisfaction
        NUMBER monthly_income
        NUMBER monthly_rate
        NUMBER num_companies_worked
        NUMBER percent_salary_hike
        NUMBER performance_rating
        NUMBER relationship_satisfaction
        NUMBER standard_hours
        NUMBER stock_option_level
        NUMBER total_working_years
        NUMBER training_times_last_year
        NUMBER work_life_balance
        NUMBER years_at_company
        NUMBER years_in_current_role
        NUMBER years_since_last_promotion
        NUMBER years_with_curr_manager
    }
```

---

## 2. Why a Star Schema Suits Power BI
1. **Clean single-direction filtering:** Dimension tables filter `fact_employee` via 1-to-many (`1:*`) relationships, preventing ambiguous filter paths and circular joins.
2. **Faster VertiPaq compression & queries:** Keeping numeric measures in one narrow fact table and repeating text labels in small dimension tables reduces memory usage and speeds up aggregations.
3. **Simpler DAX measures:** Measures like `Total Employees`, `Attrition Count`, and `Attrition Rate %` can be written once on `fact_employee` and sliced effortlessly by any dimension.
4. **Consistent slicer behavior:** Slicers for `Department`, `Gender`, and `Tenure Band` come directly from dedicated dimension tables without duplicate or conflicting values.
5. **Easy maintenance & auditability:** Adding derived bands (like `tenure_band` or `age_band`) in dimension tables keeps business rules centralized and easy to verify against Oracle SQL and Python.

---

## 3. CSV Column-to-Table Mapping (All 35 Columns)

| # | Raw CSV Column | Target Table | Target Column (`snake_case`) | Notes / Transformation |
| :---: | :--- | :--- | :--- | :--- |
| 1 | `Age` | `fact_employee` (+ `dim_demographics`) | `age` (+ `age_band`) | Raw age stored in fact; mapped to `age_band` (`18-25`, `26-35`, `36-45`, `46-55`, `56+`) in `dim_demographics` |
| 2 | `Attrition` | `fact_employee` | `attrition_flag` | Encoded as `1` (`Yes`) / `0` (`No`) |
| 3 | `BusinessTravel` | `fact_employee` | `business_travel` | Categorical attribute retained on fact |
| 4 | `DailyRate` | `fact_employee` | `daily_rate` | Numeric measure |
| 5 | `Department` | `dim_department` | `department_name` | Linked via `department_id` FK |
| 6 | `DistanceFromHome` | `fact_employee` | `distance_from_home` | Numeric measure |
| 7 | `Education` | `fact_employee` | `education` | Ordinal rating (1–5) |
| 8 | `EducationField` | `dim_education_field` | `education_field_name` | Linked via `education_field_id` FK |
| 9 | `EmployeeCount` | `fact_employee` | `employee_count` | Constant numeric measure (`1`) |
| 10 | `EmployeeNumber` | `fact_employee` | `employee_number` | Primary key (`PK`) |
| 11 | `EnvironmentSatisfaction` | `fact_employee` | `environment_satisfaction` | Ordinal rating (1–4) |
| 12 | `Gender` | `dim_demographics` | `gender` | Linked via `demographics_id` FK |
| 13 | `HourlyRate` | `fact_employee` | `hourly_rate` | Numeric measure |
| 14 | `JobInvolvement` | `fact_employee` | `job_involvement` | Ordinal rating (1–4) |
| 15 | `JobLevel` | `fact_employee` | `job_level` | Ordinal level (1–5) |
| 16 | `JobRole` | `dim_job_role` | `job_role_name` | Linked via `job_role_id` FK |
| 17 | `JobSatisfaction` | `fact_employee` | `job_satisfaction` | Ordinal rating (1–4) |
| 18 | `MaritalStatus` | `dim_demographics` | `marital_status` | Linked via `demographics_id` FK |
| 19 | `MonthlyIncome` | `fact_employee` | `monthly_income` (+ `salary_band`) | Numeric measure; also derives `salary_band` |
| 20 | `MonthlyRate` | `fact_employee` | `monthly_rate` | Numeric measure |
| 21 | `NumCompaniesWorked` | `fact_employee` | `num_companies_worked` | Numeric measure |
| 22 | `Over18` | `fact_employee` | `over_18` | Flag/text (`Y`) |
| 23 | `OverTime` | `fact_employee` | `over_time_flag` | Encoded as `1` (`Yes`) / `0` (`No`) |
| 24 | `PercentSalaryHike` | `fact_employee` | `percent_salary_hike` | Numeric measure |
| 25 | `PerformanceRating` | `fact_employee` | `performance_rating` | Ordinal rating (1–4) |
| 26 | `RelationshipSatisfaction` | `fact_employee` | `relationship_satisfaction` | Ordinal rating (1–4) |
| 27 | `StandardHours` | `fact_employee` | `standard_hours` | Constant numeric measure (`80`) |
| 28 | `StockOptionLevel` | `fact_employee` | `stock_option_level` | Ordinal level (0–3) |
| 29 | `TotalWorkingYears` | `fact_employee` | `total_working_years` | Numeric measure |
| 30 | `TrainingTimesLastYear` | `fact_employee` | `training_times_last_year` | Numeric measure |
| 31 | `WorkLifeBalance` | `fact_employee` | `work_life_balance` | Ordinal rating (1–4) |
| 32 | `YearsAtCompany` | `fact_employee` (+ `dim_tenure_band`) | `years_at_company` (+ `tenure_band`) | Numeric measure in fact; mapped to `tenure_band_id` FK |
| 33 | `YearsInCurrentRole` | `fact_employee` | `years_in_current_role` | Numeric measure |
| 34 | `YearsSinceLastPromotion` | `fact_employee` | `years_since_last_promotion` | Numeric measure |
| 35 | `YearsWithCurrManager` | `fact_employee` | `years_with_curr_manager` | Numeric measure |
