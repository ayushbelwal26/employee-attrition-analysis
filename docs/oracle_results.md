# Oracle Analysis Query Results

## Query 1: Overall Totals and Attrition Rate

| total_employees | attrition_count | attrition_rate_pct |
| --- | --- | --- |
| 1470 | 237 | 16.12 |

## Query 2: Attrition Rate by Department

| department | headcount | leavers | attrition_rate_pct |
| --- | --- | --- | --- |
| Sales | 446 | 92 | 20.63 |
| Human Resources | 63 | 12 | 19.05 |
| Research & Development | 961 | 133 | 13.84 |

## Query 3: Attrition Rate by Job Role

| job_role | headcount | leavers | attrition_rate_pct |
| --- | --- | --- | --- |
| Sales Representative | 83 | 33 | 39.76 |
| Laboratory Technician | 259 | 62 | 23.94 |
| Human Resources | 52 | 12 | 23.08 |
| Sales Executive | 326 | 57 | 17.48 |
| Research Scientist | 292 | 47 | 16.1 |
| Manufacturing Director | 145 | 10 | 6.9 |
| Healthcare Representative | 131 | 9 | 6.87 |
| Manager | 102 | 5 | 4.9 |
| Research Director | 80 | 2 | 2.5 |

## Query 4: Attrition Rate by Tenure Band

| tenure_band | headcount | leavers | attrition_rate_pct |
| --- | --- | --- | --- |
| 0-2 | 342 | 102 | 29.82 |
| 3-5 | 434 | 60 | 13.82 |
| 6-10 | 448 | 55 | 12.28 |
| 11+ | 246 | 20 | 8.13 |

## Query 5: Attrition Rate by Salary Band

| salary_band | headcount | leavers | attrition_rate_pct |
| --- | --- | --- | --- |
| < 3,000 | 395 | 113 | 28.61 |
| 3,000-4,999 | 354 | 50 | 14.12 |
| 8,000+ | 381 | 40 | 10.5 |
| 5,000-7,999 | 340 | 34 | 10 |

## Query 6: Attrition Rate by Age Band

| age_band | headcount | leavers | attrition_rate_pct |
| --- | --- | --- | --- |
| 18-25 | 123 | 44 | 35.77 |
| 26-35 | 606 | 116 | 19.14 |
| 36-45 | 468 | 43 | 9.19 |
| 46-55 | 226 | 26 | 11.5 |
| 56+ | 47 | 8 | 17.02 |

## Query 7: Attrition Rate by Gender

| gender | headcount | leavers | attrition_rate_pct |
| --- | --- | --- | --- |
| Male | 882 | 150 | 17.01 |
| Female | 588 | 87 | 14.8 |

## Query 8: Attrition Rate by Overtime

| over_time | headcount | leavers | attrition_rate_pct |
| --- | --- | --- | --- |
| Yes | 416 | 127 | 30.53 |
| No | 1054 | 110 | 10.44 |

## Query 9: Attrition Rate by Marital Status

| marital_status | headcount | leavers | attrition_rate_pct |
| --- | --- | --- | --- |
| Single | 470 | 120 | 25.53 |
| Married | 673 | 84 | 12.48 |
| Divorced | 327 | 33 | 10.09 |

## Query 10: Department x Tenure Band Attrition Matrix

| department | rate_0_2_pct | rate_3_5_pct | rate_6_10_pct | rate_11_plus_pct |
| --- | --- | --- | --- | --- |
| Human Resources | 46.15 | 17.39 | 5.56 | 11.11 |
| Research & Development | 26.55 | 10.88 | 11.89 | 4.52 |
| Sales | 34.95 | 20.51 | 13.89 | 14.63 |

## Query 11: Job Roles Ranked by Attrition Rate (Minimum 20 Employees)

| job_role | headcount | leavers | attrition_rate_pct | attrition_rank | attrition_dense_rank |
| --- | --- | --- | --- | --- | --- |
| Sales Representative | 83 | 33 | 39.76 | 1 | 1 |
| Laboratory Technician | 259 | 62 | 23.94 | 2 | 2 |
| Human Resources | 52 | 12 | 23.08 | 3 | 3 |
| Sales Executive | 326 | 57 | 17.48 | 4 | 4 |
| Research Scientist | 292 | 47 | 16.1 | 5 | 5 |
| Manufacturing Director | 145 | 10 | 6.9 | 6 | 6 |
| Healthcare Representative | 131 | 9 | 6.87 | 7 | 7 |
| Manager | 102 | 5 | 4.9 | 8 | 8 |
| Research Director | 80 | 2 | 2.5 | 9 | 9 |

## Query 12: Average Monthly Income of Leavers vs Stayers per Department

| department | avg_income_stayers | avg_income_leavers | income_gap |
| --- | --- | --- | --- |
| Human Resources | 7345.98 | 3715.75 | 3630.23 |
| Research & Development | 6630.33 | 4108.08 | 2522.25 |
| Sales | 7232.24 | 5908.46 | 1323.78 |

## Query 13: Data Quality Check for NULLs and Duplicate Employee Numbers

| total_rows | distinct_employees | duplicate_employee_numbers | null_key_measures |
| --- | --- | --- | --- |
| 1470 | 1470 | 0 | 0 |
