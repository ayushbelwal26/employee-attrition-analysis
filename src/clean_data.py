"""
Clean the raw IBM HR Analytics Employee Attrition dataset and write:
  - data/clean/employees_clean.csv
  - docs/cleaning_log.csv

Run from the project root:
    python src/clean_data.py
"""

from pathlib import Path
import re
import pandas as pd

# Define project paths relative to the repository root
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_PATH = PROJECT_ROOT / "data" / "raw" / "WA_Fn-UseC_-HR-Employee-Attrition.csv"
CLEAN_PATH = PROJECT_ROOT / "data" / "clean" / "employees_clean.csv"
LOG_PATH = PROJECT_ROOT / "docs" / "cleaning_log.csv"

# Expected categories for text columns (used to catch typos or mixed case)
EXPECTED_CATEGORIES = {
    "attrition": {"Yes", "No"},
    "business_travel": {"Non-Travel", "Travel_Frequently", "Travel_Rarely"},
    "department": {"Human Resources", "Research & Development", "Sales"},
    "education_field": {
        "Human Resources",
        "Life Sciences",
        "Marketing",
        "Medical",
        "Other",
        "Technical Degree",
    },
    "gender": {"Female", "Male"},
    "job_role": {
        "Healthcare Representative",
        "Human Resources",
        "Laboratory Technician",
        "Manager",
        "Manufacturing Director",
        "Research Director",
        "Research Scientist",
        "Sales Executive",
        "Sales Representative",
    },
    "marital_status": {"Divorced", "Married", "Single"},
    "over_time": {"Yes", "No"},
}

# Standard IBM HR numeric rating mappings (original numeric column is kept)
RATING_MAPPINGS = {
    "education": {
        1: "Below College",
        2: "College",
        3: "Bachelor",
        4: "Master",
        5: "Doctor",
    },
    "environment_satisfaction": {1: "Low", 2: "Medium", 3: "High", 4: "Very High"},
    "job_involvement": {1: "Low", 2: "Medium", 3: "High", 4: "Very High"},
    "job_satisfaction": {1: "Low", 2: "Medium", 3: "High", 4: "Very High"},
    "performance_rating": {1: "Low", 2: "Good", 3: "Excellent", 4: "Outstanding"},
    "relationship_satisfaction": {1: "Low", 2: "Medium", 3: "High", 4: "Very High"},
    "work_life_balance": {1: "Bad", 2: "Good", 3: "Better", 4: "Best"},
}


def to_snake_case(name: str) -> str:
    """Convert a CamelCase or PascalCase column name to snake_case."""
    return re.sub(r"(?<!^)(?=[A-Z])", "_", name.strip()).lower()


def load_raw_data(path: Path = RAW_PATH) -> pd.DataFrame:
    """Load the immutable raw CSV and print pre-cleaning diagnostics."""
    df = pd.read_csv(path)
    print("=== BEFORE CLEANING ===")
    print(f"Input rows: {len(df)}, Input columns: {df.shape[1]}")
    print(f"Shape: {df.shape}")
    print("\nData types:")
    print(df.dtypes)
    print("\nNull counts (total):", int(df.isna().sum().sum()))
    print("Duplicate full rows:", int(df.duplicated().sum()))
    return df


def rename_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Return a copy with all column names converted to snake_case."""
    out = df.copy()
    out.columns = [to_snake_case(col) for col in out.columns]
    return out


def drop_constant_columns(df: pd.DataFrame, log_entries: list[dict]) -> pd.DataFrame:
    """Drop zero-variance constant columns and record the action in the log."""
    constant_cols = ["employee_count", "over18", "standard_hours"]
    existing = [col for col in constant_cols if col in df.columns]
    out = df.drop(columns=existing)
    log_entries.append(
        {
            "check": "drop_constant_columns",
            "rows_affected": len(out),
            "action_taken": f"Dropped constant columns: {', '.join(existing)}",
        }
    )
    return out


def run_quality_checks(df: pd.DataFrame, log_entries: list[dict]) -> pd.DataFrame:
    """Check data validity rules; fix whitespace or flag anomalies without deleting rows."""
    out = df.copy()

    # 1. Duplicate employee_number
    dup_emp_count = int(out["employee_number"].duplicated().sum())
    log_entries.append(
        {
            "check": "duplicate_employee_number",
            "rows_affected": dup_emp_count,
            "action_taken": "No duplicates found" if dup_emp_count == 0 else "Flagged duplicate employee_number",
        }
    )

    # 2. Negative or zero monthly_income
    bad_income = int((out["monthly_income"] <= 0).sum())
    log_entries.append(
        {
            "check": "non_positive_monthly_income",
            "rows_affected": bad_income,
            "action_taken": "All monthly_income values > 0" if bad_income == 0 else "Flagged monthly_income <= 0",
        }
    )

    # 3. Impossible ages (< 18 or > 65)
    bad_age = int(((out["age"] < 18) | (out["age"] > 65)).sum())
    log_entries.append(
        {
            "check": "impossible_age_outside_18_65",
            "rows_affected": bad_age,
            "action_taken": "All ages within 18-65" if bad_age == 0 else "Flagged age < 18 or > 65",
        }
    )

    # 4. YearsAtCompany greater than TotalWorkingYears
    bad_tenure = int((out["years_at_company"] > out["total_working_years"]).sum())
    log_entries.append(
        {
            "check": "years_at_company_gt_total_working_years",
            "rows_affected": bad_tenure,
            "action_taken": (
                "No tenure inconsistencies found"
                if bad_tenure == 0
                else "Flagged years_at_company > total_working_years"
            ),
        }
    )

    # 5. Unexpected category values (whitespace, typos, mixed case)
    unexpected_total = 0
    unexpected_details = []
    for col, allowed in EXPECTED_CATEGORIES.items():
        # Strip accidental leading/trailing whitespace first
        out[col] = out[col].astype(str).str.strip()
        bad_mask = ~out[col].isin(allowed)
        count = int(bad_mask.sum())
        if count > 0:
            unexpected_total += count
            unexpected_details.append(f"{col}: {sorted(out.loc[bad_mask, col].unique().tolist())}")

    log_entries.append(
        {
            "check": "unexpected_category_values",
            "rows_affected": unexpected_total,
            "action_taken": (
                "All categorical values matched expected sets after stripping whitespace"
                if unexpected_total == 0
                else f"Unexpected values found: {'; '.join(unexpected_details)}"
            ),
        }
    )
    return out


def assign_bands(df: pd.DataFrame) -> pd.DataFrame:
    """Add flags and tenure_band, salary_band, age_band per docs/kpi_definitions.md."""
    out = df.copy()

    # Binary flags (1 = Yes, 0 = No)
    out["attrition_flag"] = (out["attrition"] == "Yes").astype(int)
    out["overtime_flag"] = (out["over_time"] == "Yes").astype(int)

    # Tenure bands from years_at_company: 0-2, 3-5, 6-10, 11+
    out["tenure_band"] = pd.cut(
        out["years_at_company"],
        bins=[-1, 2, 5, 10, float("inf")],
        labels=["0-2", "3-5", "6-10", "11+"],
    ).astype(str)

    # Salary bands from monthly_income: < 3,000, 3,000-4,999, 5,000-7,999, 8,000+
    out["salary_band"] = pd.cut(
        out["monthly_income"],
        bins=[-1, 2999, 4999, 7999, float("inf")],
        labels=["< 3,000", "3,000-4,999", "5,000-7,999", "8,000+"],
    ).astype(str)

    # Age bands from age: 18-25, 26-35, 36-45, 46-55, 56+
    out["age_band"] = pd.cut(
        out["age"],
        bins=[17, 25, 35, 45, 55, float("inf")],
        labels=["18-25", "26-35", "36-45", "46-55", "56+"],
    ).astype(str)

    return out


def add_rating_labels(df: pd.DataFrame) -> pd.DataFrame:
    """Add human-readable label columns for numeric codes while keeping original numbers."""
    out = df.copy()
    for col, mapping in RATING_MAPPINGS.items():
        out[f"{col}_label"] = out[col].map(mapping)
    return out


def clean_dataset(
    raw_path: Path = RAW_PATH,
    clean_path: Path = CLEAN_PATH,
    log_path: Path = LOG_PATH,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Run the full cleaning pipeline and save cleaned CSV and cleaning log."""
    log_entries: list[dict] = []

    df = load_raw_data(raw_path)
    df = rename_columns(df)
    df = drop_constant_columns(df, log_entries)
    df = run_quality_checks(df, log_entries)
    df = assign_bands(df)
    df = add_rating_labels(df)

    # Save cleaned dataset and cleaning log
    clean_path.parent.mkdir(parents=True, exist_ok=True)
    log_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(clean_path, index=False)

    log_df = pd.DataFrame(log_entries, columns=["check", "rows_affected", "action_taken"])
    log_df.to_csv(log_path, index=False)

    # Print post-cleaning summary
    attrition_count = int(df["attrition_flag"].sum())
    attrition_rate = round(df["attrition_flag"].mean() * 100, 2)
    print("\n=== AFTER CLEANING ===")
    print(f"Output rows: {len(df)}, Output columns: {df.shape[1]}")
    print(f"Shape: {df.shape}")
    print(f"Attrition count: {attrition_count}")
    print(f"Attrition rate %: {attrition_rate}%")
    print(f"Saved cleaned data to: {clean_path}")
    print(f"Saved cleaning log to: {log_path}")

    return df, log_df


if __name__ == "__main__":
    clean_dataset()
