"""Safe SQL Practice Sandbox database with rich sample tables for hands-on learning."""
from __future__ import annotations

import logging
import re
import sqlite3
import threading
import time
from datetime import date, datetime
from decimal import Decimal
from typing import Any

from backend import config, database

logger = logging.getLogger("sql_vision.practice")

_lock = threading.RLock()
_practice_backend = "sqlite"
_initialized = False

MAX_ROWS = 200

_SEED_STATEMENTS_COMMON = [
    ("departments", [
        (1, "Engineering", "Bengaluru", 950000),
        (2, "Data Science", "Hyderabad", 720000),
        (3, "Product", "Mumbai", 540000),
        (4, "Marketing", "Delhi", 380000),
        (5, "Finance", "Chennai", 460000),
        (6, "HR", "Pune", 290000),
    ]),
    ("employees", [
        (101, "Aarav Sharma", 1, "Principal Engineer", 145000, "2020-03-15", "aarav@sqlvision.io", None),
        (102, "Priya Nair", 1, "Senior Developer", 112000, "2021-06-01", "priya@sqlvision.io", 101),
        (103, "Rohan Verma", 1, "Backend Developer", 88000, "2022-09-10", "rohan@sqlvision.io", 101),
        (104, "Ananya Iyer", 2, "Lead Data Scientist", 138000, "2020-08-20", "ananya@sqlvision.io", None),
        (105, "Vikram Reddy", 2, "Data Analyst", 76000, "2023-01-12", "vikram@sqlvision.io", 104),
        (106, "Sneha Patel", 2, "ML Engineer", 118000, "2021-11-05", "sneha@sqlvision.io", 104),
        (107, "Kabir Mehta", 3, "Product Manager", 125000, "2019-04-18", "kabir@sqlvision.io", None),
        (108, "Meera Joshi", 3, "UX Designer", 92000, "2022-02-28", "meera@sqlvision.io", 107),
        (109, "Arjun Das", 4, "Marketing Lead", 95000, "2021-07-19", "arjun@sqlvision.io", None),
        (110, "Divya Kapoor", 4, "Content Strategist", 64000, "2023-05-03", "divya@sqlvision.io", 109),
        (111, "Siddharth Rao", 5, "Finance Manager", 110000, "2020-01-08", "siddharth@sqlvision.io", None),
        (112, "Kavya Menon", 5, "Accountant", 68000, "2022-10-14", "kavya@sqlvision.io", 111),
        (113, "Nikhil Gupta", 6, "HR Partner", 74000, "2021-03-22", "nikhil@sqlvision.io", None),
        (114, "Tara Singh", 1, "QA Engineer", 72000, "2023-08-11", "tara@sqlvision.io", 102),
        (115, "Ishaan Malhotra", 2, "Junior Data Analyst", 58000, "2024-02-05", "ishaan@sqlvision.io", 104),
    ]),
    ("projects", [
        (1, "SQL Vision 3D", 1, 320000, "2024-01-10", "Active"),
        (2, "Analytics Engine", 2, 280000, "2023-11-01", "Active"),
        (3, "Mobile Redesign", 3, 180000, "2024-03-15", "Active"),
        (4, "Brand Campaign", 4, 120000, "2023-09-20", "Completed"),
        (5, "Budget Forecasting", 5, 95000, "2024-02-01", "Active"),
    ]),
    ("employee_projects", [
        (101, 1, "Architect", 30),
        (102, 1, "Lead Dev", 35),
        (103, 1, "API Dev", 40),
        (114, 1, "QA Lead", 25),
        (104, 2, "Lead Scientist", 35),
        (105, 2, "Analyst", 30),
        (106, 2, "ML Dev", 38),
        (107, 3, "PM", 20),
        (108, 3, "Lead Designer", 35),
        (109, 4, "Campaign Lead", 30),
        (110, 4, "Copywriter", 25),
        (111, 5, "Owner", 20),
        (112, 5, "Analyst", 30),
        (101, 2, "Advisor", 10),
        (106, 1, "3D Data Viz", 15),
    ]),
    ("customers", [
        (1, "Orion Labs", "Bengaluru", "Enterprise", "2022-01-14"),
        (2, "Nova Retail", "Mumbai", "Mid-Market", "2022-05-22"),
        (3, "Zenith FinTech", "Hyderabad", "Enterprise", "2021-11-08"),
        (4, "Pixel Studio", "Pune", "Startup", "2023-03-19"),
        (5, "Vertex Health", "Delhi", "Enterprise", "2022-08-30"),
        (6, "CloudNest", "Chennai", "Mid-Market", "2023-07-04"),
        (7, "SparkEdu", "Bengaluru", "Startup", "2024-01-11"),
        (8, "Apex Logistics", "Mumbai", "Enterprise", "2021-06-15"),
    ]),
    ("orders", [
        (5001, 1, "2024-01-12", "Completed", 24500.00, "SQL Cloud Pro"),
        (5002, 2, "2024-01-20", "Completed", 8900.00, "Analytics Pack"),
        (5003, 3, "2024-02-05", "Completed", 32000.00, "Enterprise Suite"),
        (5004, 1, "2024-02-18", "Completed", 15400.00, "Support Add-on"),
        (5005, 4, "2024-03-02", "Pending", 3200.00, "Starter Plan"),
        (5006, 5, "2024-03-10", "Completed", 28700.00, "Enterprise Suite"),
        (5007, 6, "2024-03-22", "Cancelled", 7600.00, "Analytics Pack"),
        (5008, 3, "2024-04-04", "Completed", 19800.00, "SQL Cloud Pro"),
        (5009, 7, "2024-04-16", "Completed", 4500.00, "Starter Plan"),
        (5010, 8, "2024-05-01", "Pending", 36500.00, "Enterprise Suite"),
        (5011, 2, "2024-05-14", "Completed", 11200.00, "Analytics Pack"),
        (5012, 5, "2024-06-02", "Completed", 17900.00, "SQL Cloud Pro"),
        (5013, 1, "2024-06-19", "Completed", 22000.00, "Enterprise Suite"),
        (5014, 6, "2024-07-08", "Pending", 9400.00, "SQL Cloud Pro"),
        (5015, 8, "2024-07-21", "Completed", 41000.00, "Enterprise Suite"),
        (5016, 4, "2024-08-03", "Completed", 5100.00, "Starter Plan"),
    ]),
]

SAMPLE_SCHEMAS = [
    {
        "table": "departments",
        "columns": [
            {"name": "dept_id", "type": "INT", "key": "PK"},
            {"name": "dept_name", "type": "VARCHAR(60)", "key": ""},
            {"name": "location", "type": "VARCHAR(60)", "key": ""},
            {"name": "budget", "type": "DECIMAL(12,2)", "key": ""},
        ],
    },
    {
        "table": "employees",
        "columns": [
            {"name": "emp_id", "type": "INT", "key": "PK"},
            {"name": "full_name", "type": "VARCHAR(100)", "key": ""},
            {"name": "dept_id", "type": "INT", "key": "FK -> departments"},
            {"name": "job_title", "type": "VARCHAR(80)", "key": ""},
            {"name": "salary", "type": "DECIMAL(10,2)", "key": ""},
            {"name": "hire_date", "type": "DATE", "key": ""},
            {"name": "email", "type": "VARCHAR(120)", "key": "UNIQUE"},
            {"name": "manager_id", "type": "INT", "key": "FK -> employees"},
        ],
    },
    {
        "table": "projects",
        "columns": [
            {"name": "project_id", "type": "INT", "key": "PK"},
            {"name": "project_name", "type": "VARCHAR(100)", "key": ""},
            {"name": "dept_id", "type": "INT", "key": "FK -> departments"},
            {"name": "budget", "type": "DECIMAL(12,2)", "key": ""},
            {"name": "start_date", "type": "DATE", "key": ""},
            {"name": "status", "type": "VARCHAR(30)", "key": ""},
        ],
    },
    {
        "table": "employee_projects",
        "columns": [
            {"name": "emp_id", "type": "INT", "key": "PK, FK"},
            {"name": "project_id", "type": "INT", "key": "PK, FK"},
            {"name": "role", "type": "VARCHAR(60)", "key": ""},
            {"name": "hours_per_week", "type": "INT", "key": ""},
        ],
    },
    {
        "table": "customers",
        "columns": [
            {"name": "customer_id", "type": "INT", "key": "PK"},
            {"name": "company_name", "type": "VARCHAR(100)", "key": ""},
            {"name": "city", "type": "VARCHAR(60)", "key": ""},
            {"name": "segment", "type": "VARCHAR(40)", "key": ""},
            {"name": "joined_date", "type": "DATE", "key": ""},
        ],
    },
    {
        "table": "orders",
        "columns": [
            {"name": "order_id", "type": "INT", "key": "PK"},
            {"name": "customer_id", "type": "INT", "key": "FK -> customers"},
            {"name": "order_date", "type": "DATE", "key": ""},
            {"name": "status", "type": "VARCHAR(30)", "key": ""},
            {"name": "amount", "type": "DECIMAL(10,2)", "key": ""},
            {"name": "product", "type": "VARCHAR(80)", "key": ""},
        ],
    },
]


def _get_mysql_practice_conn(use_db: bool = True):
    import pymysql
    import pymysql.cursors

    kwargs: dict[str, Any] = {
        "host": config.DB_HOST,
        "port": config.DB_PORT,
        "user": config.DB_USER,
        "password": config.DB_PASSWORD,
        "charset": "utf8mb4",
        "cursorclass": pymysql.cursors.Cursor,
        "connect_timeout": 3,
    }
    if use_db:
        kwargs["database"] = config.PRACTICE_DB_NAME
    return pymysql.connect(**kwargs)


def init_practice_db() -> None:
    global _practice_backend, _initialized
    with _lock:
        if _initialized:
            return
        if not database._initialized:
            database.init_db()

        if database.get_backend_status()["backend"] == "mysql":
            try:
                _init_mysql_practice()
                _practice_backend = "mysql"
                _initialized = True
                return
            except Exception as exc:
                logger.warning("MySQL practice DB init failed (%s); using SQLite practice DB.", exc)

        _init_sqlite_practice()
        _practice_backend = "sqlite"
        _initialized = True


def _init_sqlite_practice() -> None:
    config.PRACTICE_SQLITE_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(config.PRACTICE_SQLITE_PATH), timeout=15)
    try:
        conn.execute("PRAGMA foreign_keys = ON")
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS departments (
              dept_id INTEGER PRIMARY KEY,
              dept_name TEXT NOT NULL,
              location TEXT NOT NULL,
              budget REAL NOT NULL
            );
            CREATE TABLE IF NOT EXISTS employees (
              emp_id INTEGER PRIMARY KEY,
              full_name TEXT NOT NULL,
              dept_id INTEGER NOT NULL,
              job_title TEXT NOT NULL,
              salary REAL NOT NULL,
              hire_date TEXT NOT NULL,
              email TEXT UNIQUE,
              manager_id INTEGER,
              FOREIGN KEY (dept_id) REFERENCES departments(dept_id)
            );
            CREATE TABLE IF NOT EXISTS projects (
              project_id INTEGER PRIMARY KEY,
              project_name TEXT NOT NULL,
              dept_id INTEGER NOT NULL,
              budget REAL NOT NULL,
              start_date TEXT NOT NULL,
              status TEXT NOT NULL,
              FOREIGN KEY (dept_id) REFERENCES departments(dept_id)
            );
            CREATE TABLE IF NOT EXISTS employee_projects (
              emp_id INTEGER NOT NULL,
              project_id INTEGER NOT NULL,
              role TEXT NOT NULL,
              hours_per_week INTEGER NOT NULL,
              PRIMARY KEY (emp_id, project_id),
              FOREIGN KEY (emp_id) REFERENCES employees(emp_id),
              FOREIGN KEY (project_id) REFERENCES projects(project_id)
            );
            CREATE TABLE IF NOT EXISTS customers (
              customer_id INTEGER PRIMARY KEY,
              company_name TEXT NOT NULL,
              city TEXT NOT NULL,
              segment TEXT NOT NULL,
              joined_date TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS orders (
              order_id INTEGER PRIMARY KEY,
              customer_id INTEGER NOT NULL,
              order_date TEXT NOT NULL,
              status TEXT NOT NULL,
              amount REAL NOT NULL,
              product TEXT NOT NULL,
              FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
            );
            CREATE VIEW IF NOT EXISTS high_earners AS
              SELECT emp_id, full_name, dept_id, job_title, salary
              FROM employees WHERE salary >= 100000;
            CREATE INDEX IF NOT EXISTS idx_employees_dept ON employees(dept_id);
            CREATE INDEX IF NOT EXISTS idx_orders_customer ON orders(customer_id);
            """
        )
        for table_name, rows in _SEED_STATEMENTS_COMMON:
            count = conn.execute(f"SELECT COUNT(*) FROM {table_name}").fetchone()[0]
            if count == 0:
                placeholders = ",".join(["?"] * len(rows[0]))
                conn.executemany(
                    f"INSERT INTO {table_name} VALUES ({placeholders})",
                    rows,
                )
        conn.commit()
    finally:
        conn.close()


def _init_mysql_practice() -> None:
    conn = _get_mysql_practice_conn(use_db=False)
    try:
        with conn.cursor() as cur:
            cur.execute(
                f"CREATE DATABASE IF NOT EXISTS `{config.PRACTICE_DB_NAME}` "
                "CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"
            )
        conn.commit()
    finally:
        conn.close()

    conn = _get_mysql_practice_conn(use_db=True)
    try:
        with conn.cursor() as cur:
            stmts = [
                """CREATE TABLE IF NOT EXISTS departments (
                    dept_id INT PRIMARY KEY,
                    dept_name VARCHAR(60) NOT NULL,
                    location VARCHAR(60) NOT NULL,
                    budget DECIMAL(12,2) NOT NULL
                ) ENGINE=InnoDB""",
                """CREATE TABLE IF NOT EXISTS employees (
                    emp_id INT PRIMARY KEY,
                    full_name VARCHAR(100) NOT NULL,
                    dept_id INT NOT NULL,
                    job_title VARCHAR(80) NOT NULL,
                    salary DECIMAL(10,2) NOT NULL,
                    hire_date DATE NOT NULL,
                    email VARCHAR(120) UNIQUE,
                    manager_id INT NULL,
                    FOREIGN KEY (dept_id) REFERENCES departments(dept_id)
                ) ENGINE=InnoDB""",
                """CREATE TABLE IF NOT EXISTS projects (
                    project_id INT PRIMARY KEY,
                    project_name VARCHAR(100) NOT NULL,
                    dept_id INT NOT NULL,
                    budget DECIMAL(12,2) NOT NULL,
                    start_date DATE NOT NULL,
                    status VARCHAR(30) NOT NULL,
                    FOREIGN KEY (dept_id) REFERENCES departments(dept_id)
                ) ENGINE=InnoDB""",
                """CREATE TABLE IF NOT EXISTS employee_projects (
                    emp_id INT NOT NULL,
                    project_id INT NOT NULL,
                    role VARCHAR(60) NOT NULL,
                    hours_per_week INT NOT NULL,
                    PRIMARY KEY (emp_id, project_id),
                    FOREIGN KEY (emp_id) REFERENCES employees(emp_id),
                    FOREIGN KEY (project_id) REFERENCES projects(project_id)
                ) ENGINE=InnoDB""",
                """CREATE TABLE IF NOT EXISTS customers (
                    customer_id INT PRIMARY KEY,
                    company_name VARCHAR(100) NOT NULL,
                    city VARCHAR(60) NOT NULL,
                    segment VARCHAR(40) NOT NULL,
                    joined_date DATE NOT NULL
                ) ENGINE=InnoDB""",
                """CREATE TABLE IF NOT EXISTS orders (
                    order_id INT PRIMARY KEY,
                    customer_id INT NOT NULL,
                    order_date DATE NOT NULL,
                    status VARCHAR(30) NOT NULL,
                    amount DECIMAL(10,2) NOT NULL,
                    product VARCHAR(80) NOT NULL,
                    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
                ) ENGINE=InnoDB""",
                """CREATE OR REPLACE VIEW high_earners AS
                    SELECT emp_id, full_name, dept_id, job_title, salary
                    FROM employees WHERE salary >= 100000""",
            ]
            for s in stmts:
                cur.execute(s)
            for table_name, rows in _SEED_STATEMENTS_COMMON:
                cur.execute(f"SELECT COUNT(*) FROM {table_name}")
                if cur.fetchone()[0] == 0:
                    placeholders = ",".join(["%s"] * len(rows[0]))
                    cur.executemany(
                        f"INSERT INTO {table_name} VALUES ({placeholders})",
                        rows,
                    )
        conn.commit()
    finally:
        conn.close()


_FORBIDDEN_RE = re.compile(
    r"\b(DROP|DELETE|UPDATE|INSERT|ALTER|TRUNCATE|REPLACE|CREATE|GRANT|REVOKE|ATTACH|DETACH|PRAGMA|LOAD_EXTENSION|INTO\s+OUTFILE|INTO\s+DUMPFILE)\b",
    re.IGNORECASE,
)


def _strip_comments(sql: str) -> str:
    sql = re.sub(r"--[^\n]*", "", sql)
    sql = re.sub(r"/\*.*?\*/", "", sql, flags=re.DOTALL)
    return sql.strip()


def _serialize_cell(val: Any) -> Any:
    if isinstance(val, Decimal):
        return float(val)
    if isinstance(val, (date, datetime)):
        return val.isoformat()
    if isinstance(val, bytes):
        return val.decode("utf-8", errors="replace")
    return val


def execute_practice_query(raw_sql: str) -> dict[str, Any]:
    if not _initialized:
        init_practice_db()

    cleaned = _strip_comments(raw_sql).rstrip(";").strip()
    if not cleaned:
        return {"ok": False, "error": "Please enter a SQL query.", "columns": [], "rows": [], "row_count": 0, "execution_ms": 0.0}

    # Prevent multi-statement injection
    if ";" in cleaned:
        return {
            "ok": False,
            "error": "Please run one SQL statement at a time in the practice sandbox.",
            "columns": [],
            "rows": [],
            "row_count": 0,
            "execution_ms": 0.0,
        }

    first_word = cleaned.split()[0].upper()
    allowed_starts = {"SELECT", "WITH", "SHOW", "DESCRIBE", "DESC", "EXPLAIN"}
    if first_word not in allowed_starts or _FORBIDDEN_RE.search(cleaned):
        return {
            "ok": False,
            "error": "The interactive practice sandbox is read-only (SELECT, WITH, EXPLAIN, SHOW/DESCRIBE). Destructive or DDL statements are disabled here to protect the shared dataset.",
            "columns": [],
            "rows": [],
            "row_count": 0,
            "execution_ms": 0.0,
        }

    start = time.perf_counter()
    with _lock:
        try:
            if _practice_backend == "mysql":
                conn = _get_mysql_practice_conn(use_db=True)
                try:
                    with conn.cursor() as cur:
                        cur.execute(cleaned)
                        columns = [d[0] for d in (cur.description or [])]
                        rows_raw = cur.fetchmany(MAX_ROWS + 1)
                finally:
                    conn.close()
            else:
                # Helpful compatibility translation for SHOW TABLES / DESCRIBE in SQLite sandbox
                exec_sql = cleaned
                if re.match(r"^SHOW\s+TABLES\s*$", cleaned, re.IGNORECASE):
                    exec_sql = "SELECT name AS table_name, type FROM sqlite_master WHERE type IN ('table','view') AND name NOT LIKE 'sqlite_%' ORDER BY name"
                elif m := re.match(r"^(?:DESCRIBE|DESC)\s+(\w+)\s*$", cleaned, re.IGNORECASE):
                    table = m.group(1)
                    exec_sql = f"SELECT cid, name AS Field, type AS Type, 'YES' AS NullAllowed, pk AS PrimaryKey FROM pragma_table_info('{table}')"

                uri = f"file:{config.PRACTICE_SQLITE_PATH.as_posix()}?mode=ro"
                conn = sqlite3.connect(uri, uri=True, timeout=5)
                try:
                    cur = conn.execute(exec_sql)
                    columns = [d[0] for d in (cur.description or [])]
                    rows_raw = cur.fetchmany(MAX_ROWS + 1)
                finally:
                    conn.close()

            elapsed_ms = round((time.perf_counter() - start) * 1000, 2)
            truncated = len(rows_raw) > MAX_ROWS
            rows = [[_serialize_cell(c) for c in row] for row in rows_raw[:MAX_ROWS]]
            return {
                "ok": True,
                "engine": "MySQL" if _practice_backend == "mysql" else "SQLite",
                "columns": columns,
                "rows": rows,
                "row_count": len(rows),
                "truncated": truncated,
                "execution_ms": elapsed_ms,
            }
        except Exception as exc:
            elapsed_ms = round((time.perf_counter() - start) * 1000, 2)
            return {
                "ok": False,
                "engine": "MySQL" if _practice_backend == "mysql" else "SQLite",
                "error": str(exc),
                "columns": [],
                "rows": [],
                "row_count": 0,
                "execution_ms": elapsed_ms,
            }


def get_schema_info() -> dict[str, Any]:
    if not _initialized:
        init_practice_db()
    return {
        "engine": "MySQL 8.0" if _practice_backend == "mysql" else "SQLite 3",
        "tables": SAMPLE_SCHEMAS,
    }
