"""
อันนี้ก็อปมาจากอาจารย์ทั้งดุ้นเลยจ้าสวยๆ
"""
import sys
from pathlib import Path

import duckdb

# ให้พิมพ์ภาษาไทยได้บน Windows ทุกรุ่น
# sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "Data"
DB_PATH = ROOT / "Netflix.duckdb"

# # ตารางใน schema raw → ไฟล์ต้นทาง (มาจาก 2 ระบบ)
SOURCES = {
"movie": "movies.csv",
"recommendation_log": "recommendation_logs.csv",
"review": "reviews.csv",
"search_log": "search_logs.csv",
"user": "users.csv",
"watch_history": "watch_history.csv"
}


def main() -> None:
    con = duckdb.connect(str(DB_PATH))
    con.execute("CREATE SCHEMA IF NOT EXISTS raw")

    print(f"โหลดข้อมูลเข้า {DB_PATH.name}")
    for table, relative_path in SOURCES.items():
        csv_path = DATA_DIR / relative_path
        if not csv_path.exists():
            raise FileNotFoundError(f"ไม่พบไฟล์ {csv_path}")

        # Extract: read_csv อ่านไฟล์และเดาชนิดข้อมูลให้
        # Load: CREATE OR REPLACE TABLE เขียนทับตารางเดิมทั้งตาราง (full refresh)
        con.execute(
            f"""
                CREATE OR REPLACE TABLE raw.{table} AS
                SELECT *
                FROM read_csv('{csv_path.as_posix()}', header = true)
                """
        )
        n = con.execute(f"SELECT COUNT(*) FROM raw.{table}").fetchall()[0][0]
        print(f" raw.{table:<22} {n:>6,} แถว")

    con.close()
    print("เสร็จแล้ว — ขั้นต่อไป: dbt run")


if __name__ == "__main__":
    main()