# KPI Definitions & Business Rules — Employee Attrition Analysis

## 1. Problem Statement
Employee turnover disrupts team continuity, increases hiring and training costs, and slows departmental delivery.
Our HR team needs a clear, reproducible view of **who** is leaving, **where** attrition is concentrated, and **why** employees exit.
Using the IBM HR Analytics dataset (`1,470` employees, `35` attributes), this project tracks attrition across departments, tenure, demographics, workload, and compensation.
All metrics and bands defined below must produce identical totals across Python (`pandas`), Oracle SQL (Oracle XE), and Power BI.
The goal is to give HR leadership actionable retention insights backed by consistent, auditable numbers.

---

## 2. KPI Definitions

All Python and Oracle SQL expressions below assume cleaned `snake_case` column names (`attrition`, `department`, `monthly_income`, `years_at_company`, `over_time`, `job_satisfaction`, `tenure_band`).

| KPI Name | Business Meaning | Exact Formula | Python Column Logic (`pandas`) | Oracle SQL Expression | DAX Measure Name |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Total Employees** | Total headcount in scope | $\text{COUNT}(\text{employees})$ | `len(df)` (or `df['employee_number'].nunique()`) | `COUNT(*)` | `Total Employees` |
| **Attrition Count** | Number of employees who left (`Attrition = Yes`) | $\text{COUNT}(\text{attrition} = \text{'Yes'})$ | `(df['attrition'] == 'Yes').sum()` | `SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END)` | `Attrition Count` |
| **Attrition Rate %** | Percentage of employees who left | $\frac{\text{Attrition Count}}{\text{Total Employees}} \times 100$ | `(df['attrition'] == 'Yes').mean() * 100` | `ROUND(100 * SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2)` | `Attrition Rate %` |
| **Avg Monthly Income** | Mean monthly salary of employees in scope | $\frac{\sum \text{monthly\_income}}{\text{Total Employees}}$ | `df['monthly_income'].mean()` | `ROUND(AVG(monthly_income), 2)` | `Avg Monthly Income` |
| **Avg Years at Company** | Mean company tenure in years | $\frac{\sum \text{years\_at\_company}}{\text{Total Employees}}$ | `df['years_at_company'].mean()` | `ROUND(AVG(years_at_company), 2)` | `Avg Years at Company` |
| **Overtime Share %** | Percentage of employees working overtime (`OverTime = Yes`) | $\frac{\text{COUNT}(\text{over\_time} = \text{'Yes'})}{\text{Total Employees}} \times 100$ | `(df['over_time'] == 'Yes').mean() * 100` | `ROUND(100 * SUM(CASE WHEN over_time = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2)` | `Overtime Share %` |
| **Avg Job Satisfaction** | Mean job satisfaction score (1–4 scale) | $\frac{\sum \text{job\_satisfaction}}{\text{Total Employees}}$ | `df['job_satisfaction'].mean()` | `ROUND(AVG(job_satisfaction), 2)` | `Avg Job Satisfaction` |
| **Attrition Rate by Department** | Attrition Rate % broken down by `Department` | $\frac{\text{Attrition Count}_{\text{dept}}}{\text{Total Employees}_{\text{dept}}} \times 100$ | `df.groupby('department')['attrition'].apply(lambda s: (s == 'Yes').mean() * 100)` | `ROUND(100 * SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2)` with `GROUP BY department` | `Attrition Rate %` (sliced by `Department`) |
| **Attrition Rate by Tenure Band** | Attrition Rate % broken down by `tenure_band` | $\frac{\text{Attrition Count}_{\text{band}}}{\text{Total Employees}_{\text{band}}} \times 100$ | `df.groupby('tenure_band')['attrition'].apply(lambda s: (s == 'Yes').mean() * 100)` | `ROUND(100 * SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2)` with `GROUP BY tenure_band` | `Attrition Rate %` (sliced by `Tenure Band`) |

---

## 3. Banding Rules (Cross-Tool Standard)

All three tools (Python, Oracle SQL, Power BI) must implement these exact inclusive integer boundaries.

### Tenure Bands (`YearsAtCompany` → `tenure_band`)
- **`0-2`**: `0 <= years_at_company <= 2`
- **`3-5`**: `3 <= years_at_company <= 5`
- **`6-10`**: `6 <= years_at_company <= 10`
- **`11+`**: `years_at_company >= 11`

### Salary Bands (`MonthlyIncome` → `salary_band`)
**Choice: Fixed bands** (`< 3,000`, `3,000-4,999`, `5,000-7,999`, `8,000+`).
- **`< 3,000`**: `monthly_income < 3000`
- **`3,000-4,999`**: `3000 <= monthly_income <= 4999`
- **`5,000-7,999`**: `5000 <= monthly_income <= 7999`
- **`8,000+`**: `monthly_income >= 8000`

**Justification:** Fixed round thresholds align closely with the dataset's observed quartiles (`p25 = 2,911`, `p50 = 4,930`, `p75 = 8,380`; `min = 1,009`, `max = 19,999`) while ensuring 100% deterministic, identical band assignments across Python (`pd.cut`), Oracle SQL (`CASE`), and Power BI (DAX `SWITCH`) without tie-breaking differences.

### Age Bands (`Age` → `age_band`)
- **`18-25`**: `18 <= age <= 25`
- **`26-35`**: `26 <= age <= 35`
- **`36-45`**: `36 <= age <= 45`
- **`46-55`**: `46 <= age <= 55`
- **`56+`**: `age >= 56`

---

## 4. Five Business Questions the Dashboard Must Answer
1. **Where is attrition highest?** Which departments and job roles experience the highest attrition rates and headcount losses?
2. **When do employees leave?** How does attrition vary across tenure bands (`0-2`, `3-5`, `6-10`, `11+` years) and age groups?
3. **Does compensation drive exits?** How do attrition rates compare across salary bands and between leavers and stayers?
4. **What is the impact of workload?** How strongly is working overtime (`OverTime = Yes`) associated with higher attrition across departments?
5. **How do satisfaction and demographics relate to retention?** How do job satisfaction scores and gender differences interact with department-level attrition?
