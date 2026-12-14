# Key Insights & HR Recommendations — Employee Attrition Analysis

## 1. Headline Attrition Rate
Across **1,470** employees in the dataset, **237** left the company, resulting in an overall attrition rate of **16.12%** (`1,233` stayed, `83.88%`) — see [01_overall_attrition.png](../images/01_overall_attrition.png).

---

## 2. Top 3 Attrition Drivers & Supporting Chart Evidence

1. **Overtime Work Is Associated with Nearly 3x Higher Attrition**
   - Employees working overtime (`Yes`) have an attrition rate of **30.53%** (`127/416`), compared with **10.44%** (`110/1,054`) among employees not working overtime (`r = +0.25`, strongest positive correlation with `attrition_flag`).
   - Chart evidence: [09_attrition_by_overtime.png](../images/09_attrition_by_overtime.png) and [11_correlation_heatmap.png](../images/11_correlation_heatmap.png).

2. **Early Company Tenure (`0-2` Years) Is Associated with the Highest Turnover**
   - Employees in their first `0-2` years leave at **29.82%** (`102/342`), nearly 3.7x higher than employees with `11+` years at the company (**8.13%**, `20/246`).
   - Chart evidence: [03_attrition_by_tenure_band.png](../images/03_attrition_by_tenure_band.png).

3. **Lower Monthly Income (`< 3,000`) and Entry-Level Sales/Lab Roles Are Associated with Elevated Exits**
   - Employees earning `< 3,000` per month have a **28.61%** attrition rate (`113/395`), compared with **10.00%** (`34/340`) in the `5,000-7,999` band; leavers' median income is **$3,202** vs **$5,204** for stayers.
   - By department and role, **Sales** leads attrition at **20.63%** (`92/446`), driven by **Sales Representatives** at **39.76%** (`33/83`), followed by **Laboratory Technicians** at **23.94%** (`62/259`).
   - Chart evidence: [04_attrition_by_salary_band.png](../images/04_attrition_by_salary_band.png), [10_monthly_income_boxplot.png](../images/10_monthly_income_boxplot.png), [02_attrition_by_department.png](../images/02_attrition_by_department.png), and [08_attrition_by_job_role.png](../images/08_attrition_by_job_role.png).

---

## 3. Three Practical HR Recommendations
1. **Audit and Cap Overtime in High-Attrition Teams:** Monitor overtime hours monthly in Sales and Laboratory Technician roles, and redistribute workload or add part-time/rotational coverage where overtime exceeds thresholds.
2. **Strengthen `0-2` Year Onboarding and Check-Ins:** Introduce structured 90-day, 6-month, and 1-year career check-ins and mentorship for new hires—especially in Sales (`34.95%` attrition in `0-2` years) and HR (`46.15%` in `0-2` years, small sample `n=13`).
3. **Review Entry-Level Compensation & Career Progression:** Benchmark pay for `< 3,000` salary band roles (such as Sales Representatives and Lab Technicians) and define transparent promotion milestones to narrow the compensation gap between leavers and stayers.

---

## 4. Limitations
- **Synthetic Dataset:** IBM's synthetic HR sample may exhibit cleaner relationships than real-world HRIS data.
- **Single Point-in-Time Snapshot:** No hire/exit dates exist, preventing time-series or cohort survival analysis.
- **Small Subgroup Counts:** Human Resources (`n = 63`, `12` leavers) and the `56+` age band (`n = 47`, `8` leavers) have small denominators, so percentage rates should always be read alongside raw counts.
- **Observational Patterns:** Findings show statistical associations, not causal proof.
