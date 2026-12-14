"""
Independent cross-tool reconciliation across:
  1. Raw CSV (data/raw/WA_Fn-UseC_-HR-Employee-Attrition.csv)
  2. Clean CSV (data/clean/employees_clean.csv)
  3. Oracle reporting views (vw_attrition_summary, vw_attrition_by_department, vw_attrition_by_tenure)
  4. Power BI expected_values.md
  5. Power BI Desktop ("pending")

Writes docs/reconciliation.md and prints the reconciliation table.

Usage from project root:
    python3 src/reconcile.py
"""

from pathlib import Path
import re
import sys
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.run_sql import get_connection

RAW_CSV = PROJECT_ROOT / "data" / "raw" / "WA_Fn-UseC_-HR-Employee-Attrition.csv"
CLEAN_CSV = PROJECT_ROOT / "data" / "clean" / "employees_clean.csv"
EXPECTED_MD = PROJECT_ROOT / "powerbi" / "expected_values.md"
OUT_MD = PROJECT_ROOT / "docs" / "reconciliation.md"


def tenure_band_from_years(years: int) -> str:
    """Assign tenure_band using exact boundaries from docs/kpi_definitions.md."""
    if years <= 2:
        return "0-2"
    if years <= 5:
        return "3-5"
    if years <= 10:
        return "6-10"
    return "11+"


def compute_raw_metrics() -> dict[str, str]:
    """Compute metrics independently from the raw CSV."""
    df = pd.read_csv(RAW_CSV)
    print(f"Raw CSV rows: {len(df)}")
    is_attr = df["Attrition"] == "Yes"
    df["tenure_band"] = df["YearsAtCompany"].apply(tenure_band_from_years)

    metrics = {
        "Total Employees": str(len(df)),
        "Attrition Count": str(int(is_attr.sum())),
        "Attrition Rate %": f"{is_attr.mean() * 100:.2f}%",
    }
    for dept, grp in df.groupby("Department"):
        metrics[f"Dept Rate: {dept}"] = f"{(grp['Attrition'] == 'Yes').mean() * 100:.2f}%"
    for band in ["0-2", "3-5", "6-10", "11+"]:
        grp = df[df["tenure_band"] == band]
        metrics[f"Tenure Rate: {band}"] = f"{(grp['Attrition'] == 'Yes').mean() * 100:.2f}%"
    return metrics


def compute_clean_metrics() -> dict[str, str]:
    """Compute the same metrics from the cleaned CSV."""
    df = pd.read_csv(CLEAN_CSV)
    print(f"Clean CSV rows: {len(df)}")
    metrics = {
        "Total Employees": str(len(df)),
        "Attrition Count": str(int(df["attrition_flag"].sum())),
        "Attrition Rate %": f"{df['attrition_flag'].mean() * 100:.2f}%",
    }
    for dept, grp in df.groupby("department"):
        metrics[f"Dept Rate: {dept}"] = f"{grp['attrition_flag'].mean() * 100:.2f}%"
    for band in ["0-2", "3-5", "6-10", "11+"]:
        grp = df[df["tenure_band"] == band]
        metrics[f"Tenure Rate: {band}"] = f"{grp['attrition_flag'].mean() * 100:.2f}%"
    return metrics


def query_oracle_metrics() -> dict[str, str]:
    """Query the same metrics from Oracle reporting views."""
    metrics: dict[str, str] = {}
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT total_employees, attrition_count, attrition_rate_pct FROM vw_attrition_summary")
            total_emp, attr_cnt, attr_rate = cur.fetchone()
            print(f"Oracle vw_attrition_summary total_employees: {total_emp}")
            metrics["Total Employees"] = str(int(total_emp))
            metrics["Attrition Count"] = str(int(attr_cnt))
            metrics["Attrition Rate %"] = f"{float(attr_rate):.2f}%"

            cur.execute("SELECT department, attrition_rate_pct FROM vw_attrition_by_department")
            for dept, rate in cur.fetchall():
                metrics[f"Dept Rate: {dept}"] = f"{float(rate):.2f}%"

            cur.execute("SELECT tenure_band, attrition_rate_pct FROM vw_attrition_by_tenure")
            for band, rate in cur.fetchall():
                metrics[f"Tenure Rate: {band}"] = f"{float(rate):.2f}%"
    return metrics


def parse_expected_values_md() -> dict[str, str]:
    """Parse matching metrics from powerbi/expected_values.md."""
    text = EXPECTED_MD.read_text(encoding="utf-8")
    metrics: dict[str, str] = {}

    for label, key in [
        (r"\*\*Total Employees\*\*\s*\|\s*`([\d,]+)`", "Total Employees"),
        (r"\*\*Attrition Count\*\*\s*\|\s*`([\d,]+)`", "Attrition Count"),
        (r"\*\*Attrition Rate %\*\*\s*\|\s*`([\d.]+%)`", "Attrition Rate %"),
    ]:
        m = re.search(label, text)
        if m:
            metrics[key] = m.group(1).replace(",", "")

    for dept in ["Human Resources", "Research & Development", "Sales"]:
        m = re.search(rf"\|\s*{re.escape(dept)}\s*\|\s*\d+\s*\|\s*\d+\s*\|\s*([\d.]+%)\s*\|", text)
        if m:
            metrics[f"Dept Rate: {dept}"] = m.group(1)

    for band in ["0-2", "3-5", "6-10", "11+"]:
        m = re.search(rf"\|\s*{re.escape(band)}\s*\|\s*\d+\s*\|\s*\d+\s*\|\s*([\d.]+%)\s*\|", text)
        if m:
            metrics[f"Tenure Rate: {band}"] = m.group(1)

    return metrics


def main() -> None:
    """Run reconciliation across all sources and write docs/reconciliation.md."""
    raw_m = compute_raw_metrics()
    clean_m = compute_clean_metrics()
    oracle_m = query_oracle_metrics()
    exp_m = parse_expected_values_md()

    ordered_keys = [
        "Total Employees",
        "Attrition Count",
        "Attrition Rate %",
        "Dept Rate: Human Resources",
        "Dept Rate: Research & Development",
        "Dept Rate: Sales",
        "Tenure Rate: 0-2",
        "Tenure Rate: 3-5",
        "Tenure Rate: 6-10",
        "Tenure Rate: 11+",
    ]

    lines = [
        "# Cross-Tool Reconciliation Report\n",
        "| Metric | Raw CSV | Clean CSV | Oracle | expected_values.md | Power BI | Match |",
        "| :--- | ---: | ---: | ---: | ---: | :--- | :---: |",
    ]

    print("\n=== RECONCILIATION TABLE ===")
    for key in ordered_keys:
        v_raw = raw_m.get(key, "MISSING")
        v_clean = clean_m.get(key, "MISSING")
        v_ora = oracle_m.get(key, "MISSING")
        v_exp = exp_m.get(key, "MISSING")
        is_match = (v_raw == v_clean == v_ora == v_exp) and (v_raw != "MISSING")
        status = "PASS" if is_match else "FAIL"
        lines.append(f"| {key} | {v_raw} | {v_clean} | {v_ora} | {v_exp} | pending | {status} |")
        print(f"{key:35s} | raw={v_raw:8s} | clean={v_clean:8s} | oracle={v_ora:8s} | exp={v_exp:8s} | pbi=pending | {status}")

    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\nSaved reconciliation table to {OUT_MD}")


if __name__ == "__main__":
    main()
