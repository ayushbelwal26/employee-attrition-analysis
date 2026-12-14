"""
Create Oracle star schema tables, bulk-load data/clean/employees_clean.csv into stg_employees,
and populate dimension and fact tables via sql/02_load.sql.

Usage from project root:
    python3 src/load_to_oracle.py
"""

from pathlib import Path
import sys
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.run_sql import execute_sql_file, get_connection

CLEAN_CSV = PROJECT_ROOT / "data" / "clean" / "employees_clean.csv"
DDL_SQL = PROJECT_ROOT / "sql" / "01_ddl.sql"
LOAD_SQL = PROJECT_ROOT / "sql" / "02_load.sql"


def bulk_load_staging(conn, df: pd.DataFrame) -> int:
    """Bulk-insert cleaned DataFrame rows into stg_employees."""
    cols = df.columns.tolist()
    col_list = ", ".join(cols)
    bind_list = ", ".join(f":{i + 1}" for i in range(len(cols)))
    insert_sql = f"INSERT INTO stg_employees ({col_list}) VALUES ({bind_list})"

    # Convert pandas values to native Python types for oracledb
    records = [tuple(row) for row in df.itertuples(index=False, name=None)]
    with conn.cursor() as cursor:
        cursor.executemany(insert_sql, records)
    conn.commit()
    return len(records)


def main() -> None:
    """Run DDL, load staging CSV, populate star schema, and print row counts."""
    df = pd.read_csv(CLEAN_CSV)
    print(f"Input CSV rows: {len(df)}, columns: {df.shape[1]}")

    with get_connection() as conn:
        print(f"Running {DDL_SQL.name}...")
        execute_sql_file(conn, DDL_SQL, print_results=False)

        loaded_rows = bulk_load_staging(conn, df)
        print(f"Loaded into stg_employees: {loaded_rows} rows")

        print(f"Running {LOAD_SQL.name}...")
        execute_sql_file(conn, LOAD_SQL, print_results=False)

        tables = [
            "stg_employees",
            "dim_department",
            "dim_job_role",
            "dim_education_field",
            "dim_demographics",
            "dim_tenure_band",
            "fact_employee",
        ]
        with conn.cursor() as cursor:
            print("\n=== ORACLE TABLE ROW COUNTS ===")
            for table in tables:
                cursor.execute(f"SELECT COUNT(*) FROM {table}")
                cnt = cursor.fetchone()[0]
                print(f"{table}: {cnt} rows")


if __name__ == "__main__":
    main()
