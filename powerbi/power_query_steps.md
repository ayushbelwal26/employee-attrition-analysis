# Power Query Steps — Loading & Preparing Oracle View CSVs

## 1. Load the Four CSVs into Power BI Desktop
1. Open **Power BI Desktop**.
2. On the **Home** ribbon, click **Get data** > **Text/CSV**.
3. Load each of the four files from `powerbi/data/`:
   - `vw_employee_detail.csv` (1,470 rows)
   - `vw_attrition_by_department.csv` (3 rows)
   - `vw_attrition_by_tenure.csv` (4 rows)
   - `vw_attrition_summary.csv` (1 row)
4. For each file, click **Transform Data** (instead of *Load*) to open the **Power Query Editor**.
5. Confirm Power BI promoted the first row as headers (**Use First Row as Headers**).

---

## 2. Set Data Types

### `vw_employee_detail`
- **Whole Number (`Int64.Type`)**: `employee_number`, `age`, `job_level`, `monthly_income`, `years_at_company`, `total_working_years`, `job_satisfaction`, `work_life_balance`, `environment_satisfaction`, `overtime_flag`, `attrition_flag`
- **Text (`type text`)**: `department`, `job_role`, `education_field`, `gender`, `marital_status`, `age_band`, `tenure_band`, `salary_band`, `business_travel`

### `vw_attrition_by_department`
- **Text**: `department`
- **Whole Number**: `total_employees`, `attrition_count`
- **Decimal Number (`type number`)**: `attrition_rate_pct`, `avg_monthly_income`, `avg_years_at_company`

### `vw_attrition_by_tenure`
- **Text**: `tenure_band`
- **Whole Number**: `min_years`, `total_employees`, `attrition_count`
- **Decimal Number**: `attrition_rate_pct`

### `vw_attrition_summary`
- **Whole Number**: `total_employees`, `attrition_count`
- **Decimal Number**: `attrition_rate_pct`, `avg_monthly_income`, `avg_years_at_company`, `overtime_share_pct`, `avg_job_satisfaction`

---

## 3. Add Band Sort-Order Columns in Power Query (M Code)
Without sort-order columns, Power BI sorts bands alphabetically (`11+`, `0-2`, `3-5`, `6-10` or `< 3,000`, `3,000-4,999`, `5,000-7,999`, `8,000+`).

In **Power Query Editor**, select `vw_employee_detail`, open **Home > Advanced Editor**, and add these three steps before the final `in` line (replacing `#previous_step` with the name of your previous step, e.g., `#"Changed Type"`):

```powerquery
    #"Added Tenure Sort" = Table.AddColumn(#"Changed Type", "tenure_band_sort", each
        if [tenure_band] = "0-2" then 1
        else if [tenure_band] = "3-5" then 2
        else if [tenure_band] = "6-10" then 3
        else 4, Int64.Type),

    #"Added Salary Sort" = Table.AddColumn(#"Added Tenure Sort", "salary_band_sort", each
        if [salary_band] = "< 3,000" then 1
        else if [salary_band] = "3,000-4,999" then 2
        else if [salary_band] = "5,000-7,999" then 3
        else 4, Int64.Type),

    #"Added Age Sort" = Table.AddColumn(#"Added Salary Sort", "age_band_sort", each
        if [age_band] = "18-25" then 1
        else if [age_band] = "26-35" then 2
        else if [age_band] = "36-45" then 3
        else if [age_band] = "46-55" then 4
        else 5, Int64.Type)
```

*(Optional: add a readable `overtime_label` column: `if [overtime_flag] = 1 then "Yes" else "No"`.)*

4. Click **Done**, then **Home > Close & Apply**.

---

## 4. Configure "Sort by Column" in Power BI Desktop
1. Switch to **Table view** (left sidebar).
2. Select `vw_employee_detail[tenure_band]` → **Column tools > Sort by column** → choose `tenure_band_sort`.
3. Select `vw_employee_detail[salary_band]` → **Column tools > Sort by column** → choose `salary_band_sort`.
4. Select `vw_employee_detail[age_band]` → **Column tools > Sort by column** → choose `age_band_sort`.
5. On `vw_attrition_by_tenure`, sort `tenure_band` by `min_years`.
