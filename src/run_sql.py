"""
Execute any Oracle .sql script using python-oracledb (thin mode).

Usage from project root:
    python3 src/run_sql.py sql/04_views.sql
"""

from pathlib import Path
import os
import sys
import oracledb
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")


def get_connection() -> oracledb.Connection:
    """Create a thin-mode Oracle connection using .env credentials."""
    host = os.getenv("ORACLE_HOST", "localhost")
    port = int(os.getenv("ORACLE_PORT", "1521"))
    service = os.getenv("ORACLE_SERVICE", "FREEPDB1")
    user = os.getenv("ORACLE_USER", "attrition_user")
    password = os.getenv("ORACLE_PASSWORD")
    if not password:
        raise ValueError("ORACLE_PASSWORD is not set in .env")
    dsn = f"{host}:{port}/{service}"
    return oracledb.connect(user=user, password=password, dsn=dsn)


def split_sql_statements(sql_text: str) -> list[tuple[str, str]]:
    """
    Split a .sql file into (title, statement) pairs.
    Handles PL/SQL blocks terminated by '/' on its own line and SQL statements terminated by ';'.
    """
    statements: list[tuple[str, str]] = []
    buffer: list[str] = []
    in_plsql = False
    last_comment = ""

    for raw_line in sql_text.splitlines():
        stripped = raw_line.strip()
        if not buffer and not stripped:
            continue
        if not buffer and stripped.startswith("--"):
            last_comment = stripped.lstrip("- ").strip()
            continue

        upper_start = stripped.upper()
        if not buffer and (upper_start.startswith("BEGIN") or upper_start.startswith("DECLARE")):
            in_plsql = True

        if in_plsql:
            if stripped == "/":
                stmt = "\n".join(buffer).strip()
                if stmt:
                    statements.append((last_comment or "PL/SQL Block", stmt))
                buffer = []
                in_plsql = False
                last_comment = ""
            else:
                buffer.append(raw_line)
        else:
            buffer.append(raw_line)
            if stripped.endswith(";"):
                stmt = "\n".join(buffer).strip()[:-1].strip()
                if stmt:
                    statements.append((last_comment or "SQL Statement", stmt))
                buffer = []
                last_comment = ""

    leftover = "\n".join(buffer).strip().rstrip(";").strip()
    if leftover:
        statements.append((last_comment or "SQL Statement", leftover))
    return statements


def fetch_dbms_output(cursor: oracledb.Cursor) -> list[str]:
    """Read buffered DBMS_OUTPUT lines from Oracle."""
    lines_var = cursor.arrayvar(str, 100)
    num_lines_var = cursor.var(int)
    num_lines_var.setvalue(0, 100)
    output_lines: list[str] = []
    while True:
        cursor.callproc("dbms_output.get_lines", (lines_var, num_lines_var))
        count = num_lines_var.getvalue()
        if count == 0:
            break
        output_lines.extend(lines_var.getvalue()[:count])
        if count < 100:
            break
    return output_lines


def execute_sql_file(conn: oracledb.Connection, sql_path: Path, print_results: bool = True) -> list[dict]:
    """Execute all statements in a .sql file and return query results."""
    sql_text = sql_path.read_text(encoding="utf-8")
    statements = split_sql_statements(sql_text)
    results: list[dict] = []

    with conn.cursor() as cursor:
        cursor.callproc("dbms_output.enable", [None])
        for title, stmt in statements:
            cursor.execute(stmt)
            if cursor.description is not None:
                columns = [col[0].lower() for col in cursor.description]
                rows = cursor.fetchall()
                results.append({"title": title, "columns": columns, "rows": rows})
                if print_results:
                    print(f"\n--- {title} ({len(rows)} rows) ---")
                    print(" | ".join(columns))
                    for row in rows:
                        print(" | ".join(str(val) for val in row))
            else:
                dbms_lines = fetch_dbms_output(cursor)
                if dbms_lines and print_results:
                    print(f"\n--- {title} ---")
                    for line in dbms_lines:
                        print(line)
                results.append({"title": title, "columns": [], "rows": dbms_lines})

    conn.commit()
    return results


def main() -> None:
    """CLI entry point to execute a single .sql file."""
    if len(sys.argv) < 2:
        print("Usage: python3 src/run_sql.py <path_to_sql_file>")
        sys.exit(1)

    sql_path = Path(sys.argv[1])
    if not sql_path.is_absolute():
        sql_path = PROJECT_ROOT / sql_path

    print(f"Executing SQL script: {sql_path}")
    with get_connection() as conn:
        execute_sql_file(conn, sql_path, print_results=True)
    print(f"Completed: {sql_path.name}")


if __name__ == "__main__":
    main()
