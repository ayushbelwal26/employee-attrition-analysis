# Employee Attrition Analysis (Python + Oracle SQL + Power BI)

## Problem Statement
Employee turnover disrupts team continuity, increases hiring and training costs, and slows departmental delivery. This project analyzes the IBM HR Analytics Employee Attrition dataset (`1,470` employees, `35` raw attributes) to answer **who** leaves, **where** attrition is concentrated, and **what factors are associated with** exits—with 100% reproducible metrics across Python, Oracle SQL, and Power BI.

## Tech Stack
- **Python (`pandas`, `matplotlib`, `seaborn`, `jupyter`)**: Data cleaning, validation, and exploratory data analysis (EDA)
- **Oracle Database (`gvenzl/oracle-free:slim`, `python-oracledb`)**: Star schema warehouse (`stg_employees`, 5 dimension tables, `fact_employee`), analytical SQL queries, reporting views, and PL/SQL validation
- **Power BI Desktop**: 3-page interactive dashboard (`Overview`, `Drivers`, `Employee Detail`) with DAX measures and custom theme

## Dataset Source
- **File:** `data/raw/WA_Fn-UseC_-HR-Employee-Attrition.csv` (immutable; `1,470` rows, `35` columns)
- **Target:** `Attrition` (`Yes` / `No`) — `237` leavers (`16.12%` overall attrition rate)

## Architecture Flow
```mermaid
flowchart LR
    A["Raw CSV (1,470 rows)"] --> B["Python Cleaning (src/clean_data.py)"]
    B --> C["Clean CSV (data/clean/employees_clean.csv)"]
    C --> D["Oracle Star Schema (src/load_to_oracle.py)"]
    D --> E["Oracle Views (sql/04_views.sql)"]
    E --> F["Power BI CSV Exports (powerbi/data/)"]
    F --> G["Power BI Dashboard (3 Pages)"]
```

## Project Structure
```text
.
├── README.md                   # Project overview and reproduction guide
├── requirements.txt            # Python dependencies
├── data/
│   ├── raw/                    # Immutable raw dataset
│   └── clean/                  # Cleaned dataset (employees_clean.csv)
├── notebooks/                  # 01_cleaning.ipynb & 02_eda.ipynb
├── src/                        # Python scripts (clean, load, run_sql, export, reconcile)
├── sql/                        # Oracle DDL, load, analysis queries, views, validation
├── powerbi/                    # DAX measures, M steps, theme JSON, layout spec, CSV exports
├── docs/                       # KPI definitions, ER diagram, test log, insights, demo script
└── images/                     # Exported EDA PNG charts
```

## Step-by-Step Reproduction
1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Clean the dataset:**
   ```bash
   python3 src/clean_data.py
   ```
3. **Start the local Oracle database:**
   ```bash
   docker start oracle-attrition
   ```
   *(First-time setup: `docker run -d --name oracle-attrition -p 1521:1521 -e ORACLE_PASSWORD=<your_oracle_password> gvenzl/oracle-free:slim`, create `attrition_user`, and configure `.env`.)*
4. **Load Oracle star schema, views, and PL/SQL validation:**
   ```bash
   python3 src/load_to_oracle.py
   python3 src/run_sql.py sql/04_views.sql
   python3 src/run_sql.py sql/05_validation.sql
   ```
5. **Export Power BI CSVs and run cross-tool reconciliation:**
   ```bash
   python3 src/export_powerbi_data.py
   python3 src/reconcile.py
   ```
6. **Build Power BI Dashboard:** Follow [powerbi/power_query_steps.md](powerbi/power_query_steps.md), [powerbi/measures.dax](powerbi/measures.dax), and [powerbi/layout_spec.md](powerbi/layout_spec.md).

## Key KPIs
Defined in [docs/kpi_definitions.md](docs/kpi_definitions.md):
- **Total Employees:** `1,470`
- **Attrition Count:** `237`
- **Attrition Rate %:** `16.12%`
- **Avg Monthly Income:** `$6,502.93`
- **Avg Years at Company:** `7.01`
- **Overtime Share %:** `28.30%`
- **Avg Job Satisfaction:** `2.73`

## Key Insights
See full analysis and chart evidence in [docs/insights.md](docs/insights.md):
- **Overtime:** `30.53%` attrition (`127/416`) vs `10.44%` (`110/1,054`) without overtime.
- **Early Tenure (`0-2` years):** `29.82%` attrition (`102/342`) vs `8.13%` (`20/246`) at `11+` years.
- **Compensation & Role:** `< 3,000` salary band has `28.61%` attrition (`113/395`); Sales Representatives reach `39.76%` (`33/83`).

## Dashboard Screenshots (Placeholders)
- *Page 1 — Overview:* `[Add screenshot: images/powerbi_page1_overview.png]`
- *Page 2 — Drivers:* `[Add screenshot: images/powerbi_page2_drivers.png]`
- *Page 3 — Employee Detail:* `[Add screenshot: images/powerbi_page3_detail.png]`

## Validation & Reconciliation
- Cross-tool parity (Raw CSV, Clean CSV, Oracle, `expected_values.md`): [docs/reconciliation.md](docs/reconciliation.md)
- Data quality & test cases: [docs/data_quality_report.md](docs/data_quality_report.md) and [docs/test_log.md](docs/test_log.md)

## Limitations
Synthetic IBM sample, single point-in-time snapshot (no hire/exit dates), and small subgroup counts in Human Resources (`63` employees) and `56+` age band (`47` employees).

## Author
- **Name:** `[Your Name]`
- **College:** `[Your College / University]`
