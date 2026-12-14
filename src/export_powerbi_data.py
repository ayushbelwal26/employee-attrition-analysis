"""
Export Oracle reporting views to CSV files in powerbi/data/ using python-oracledb and .env.

Usage from project root:
    python3 src/export_powerbi_data.py
"""

from pathlib import Path
import csv
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.run_sql import get_connection

EXPORT_DIR = PROJECT_ROOT / "powerbi" / "data"
VIEWS = [
    "vw_employee_detail",
    "vw_attrition_by_department",
    "vw_attrition_by_tenure",
    "vw_attrition_summary",
]


def export_views() -> dict[str, int]:
    """Export each Oracle view to powerbi/data/<view>.csv and return row counts."""
    EXPORT_DIR.mkdir(parents=True, exist_ok=True)
    counts: dict[str, int] = {}

    with get_connection() as conn:
        with conn.cursor() as cursor:
            for view_name in VIEWS:
                cursor.execute(f"SELECT * FROM {view_name}")
                columns = [col[0].lower() for col in cursor.description]
                rows = cursor.fetchall()

                out_path = EXPORT_DIR / f"{view_name}.csv"
                with out_path.open("w", newline="", encoding="utf-8") as f:
                    writer = csv.writer(f)
                    writer.writerow(columns)
                    writer.writerows(rows)

                counts[view_name] = len(rows)
                print(f"Exported {out_path.name}: {len(rows)} rows, {len(columns)} columns")

    return counts


if __name__ == "__main__":
    export_views()
