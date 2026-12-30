"""Unified database adapter supporting MySQL 8.0 (pymysql) with automatic SQLite fallback."""
from __future__ import annotations

import logging
import sqlite3
import threading
from datetime import date, datetime
from decimal import Decimal
from typing import Any

from backend import config

logger = logging.getLogger("sql_vision.db")

_db_lock = threading.RLock()
_active_backend: str = "sqlite"
_backend_info: str = "SQLite (not initialized)"
_initialized = False


def get_backend_status() -> dict[str, str]:
    return {"backend": _active_backend, "label": _backend_info}


def _try_mysql_connection(use_db: bool = True):
    import pymysql
    import pymysql.cursors

    kwargs: dict[str, Any] = {
        "host": config.DB_HOST,
        "port": config.DB_PORT,
        "user": config.DB_USER,
        "password": config.DB_PASSWORD,
        "charset": "utf8mb4",
        "cursorclass": pymysql.cursors.DictCursor,
        "connect_timeout": 3,
        "autocommit": False,
    }
    if use_db:
        kwargs["database"] = config.DB_NAME
    return pymysql.connect(**kwargs)


def _normalize_row(row: dict[str, Any] | None) -> dict[str, Any] | None:
    if row is None:
        return None
    out: dict[str, Any] = {}
    for k, v in row.items():
        if isinstance(v, Decimal):
            out[k] = float(v)
        elif isinstance(v, (date, datetime)):
            out[k] = v.isoformat()
        else:
            out[k] = v
    return out


def _adapt_sql(sql: str) -> str:
    if _active_backend == "mysql":
        return sql.replace("?", "%s")
    return sql


def init_db() -> None:
    global _active_backend, _backend_info, _initialized
    with _db_lock:
        if _initialized:
            return

        if config.DB_BACKEND in ("mysql", "auto"):
            try:
                conn = _try_mysql_connection(use_db=False)
                with conn.cursor() as cur:
                    cur.execute(
                        f"CREATE DATABASE IF NOT EXISTS `{config.DB_NAME}` "
                        "CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"
                    )
                    cur.execute("SELECT VERSION() AS v")
                    ver = (cur.fetchone() or {}).get("v", "8.0")
                conn.commit()
                conn.close()
                _active_backend = "mysql"
                _backend_info = f"MySQL {ver}"
                _init_mysql_schema()
                _initialized = True
                logger.info("Connected to %s", _backend_info)
                return
            except Exception as exc:
                if config.DB_BACKEND == "mysql":
                    raise RuntimeError(
                        f"DB_BACKEND=mysql requested but connection failed: {exc}"
                    ) from exc
                logger.info("MySQL unavailable (%s); using SQLite fallback.", exc)

        _active_backend = "sqlite"
        _backend_info = "SQLite 3 (local fallback)"
        config.SQLITE_PATH.parent.mkdir(parents=True, exist_ok=True)
        _init_sqlite_schema()
        _initialized = True
        logger.info("Using %s at %s", _backend_info, config.SQLITE_PATH)


def _get_sqlite_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(str(config.SQLITE_PATH), timeout=15, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA journal_mode = WAL")
    return conn


def _init_sqlite_schema() -> None:
    schema = """
    CREATE TABLE IF NOT EXISTS users (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      name TEXT NOT NULL,
      email TEXT NOT NULL UNIQUE,
      password_hash TEXT NOT NULL,
      current_level TEXT NOT NULL DEFAULT 'Beginner',
      initial_assessment_completed INTEGER NOT NULL DEFAULT 0,
      initial_score INTEGER DEFAULT NULL,
      initial_percentage REAL DEFAULT NULL,
      total_learning_seconds INTEGER NOT NULL DEFAULT 0,
      current_streak INTEGER NOT NULL DEFAULT 0,
      longest_streak INTEGER NOT NULL DEFAULT 0,
      last_active_date TEXT DEFAULT NULL,
      created_at TEXT NOT NULL DEFAULT (datetime('now'))
    );

    CREATE TABLE IF NOT EXISTS initial_assessments (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      user_id INTEGER NOT NULL,
      score INTEGER NOT NULL,
      total_questions INTEGER NOT NULL DEFAULT 15,
      percentage REAL NOT NULL,
      recommended_level TEXT NOT NULL,
      answers_json TEXT NOT NULL,
      created_at TEXT NOT NULL DEFAULT (datetime('now')),
      FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    );

    CREATE TABLE IF NOT EXISTS topic_progress (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      user_id INTEGER NOT NULL,
      topic_id INTEGER NOT NULL,
      unlocked INTEGER NOT NULL DEFAULT 0,
      completed INTEGER NOT NULL DEFAULT 0,
      best_score INTEGER NOT NULL DEFAULT 0,
      attempts INTEGER NOT NULL DEFAULT 0,
      tested_out INTEGER NOT NULL DEFAULT 0,
      time_spent_seconds INTEGER NOT NULL DEFAULT 0,
      last_viewed_at TEXT DEFAULT NULL,
      completed_at TEXT DEFAULT NULL,
      UNIQUE(user_id, topic_id),
      FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    );

    CREATE TABLE IF NOT EXISTS topic_assessment_attempts (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      user_id INTEGER NOT NULL,
      topic_id INTEGER NOT NULL,
      score INTEGER NOT NULL,
      total_questions INTEGER NOT NULL DEFAULT 5,
      passed INTEGER NOT NULL DEFAULT 0,
      answers_json TEXT NOT NULL,
      created_at TEXT NOT NULL DEFAULT (datetime('now')),
      FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    );

    CREATE TABLE IF NOT EXISTS daily_activity (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      user_id INTEGER NOT NULL,
      activity_date TEXT NOT NULL,
      lessons_viewed INTEGER NOT NULL DEFAULT 0,
      queries_run INTEGER NOT NULL DEFAULT 0,
      assessments_taken INTEGER NOT NULL DEFAULT 0,
      minutes_spent REAL NOT NULL DEFAULT 0,
      UNIQUE(user_id, activity_date),
      FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    );

    CREATE TABLE IF NOT EXISTS query_history (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      user_id INTEGER NOT NULL,
      topic_id INTEGER DEFAULT NULL,
      query_text TEXT NOT NULL,
      succeeded INTEGER NOT NULL DEFAULT 1,
      rows_returned INTEGER NOT NULL DEFAULT 0,
      execution_ms REAL NOT NULL DEFAULT 0,
      created_at TEXT NOT NULL DEFAULT (datetime('now')),
      FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    );
    """
    conn = _get_sqlite_conn()
    try:
        conn.executescript(schema)
        conn.commit()
    finally:
        conn.close()


def _init_mysql_schema() -> None:
    statements = [
        """
        CREATE TABLE IF NOT EXISTS users (
          id INT AUTO_INCREMENT PRIMARY KEY,
          name VARCHAR(120) NOT NULL,
          email VARCHAR(190) NOT NULL UNIQUE,
          password_hash VARCHAR(255) NOT NULL,
          current_level ENUM('Beginner', 'Intermediate', 'Advanced') NOT NULL DEFAULT 'Beginner',
          initial_assessment_completed TINYINT(1) NOT NULL DEFAULT 0,
          initial_score INT DEFAULT NULL,
          initial_percentage DECIMAL(5,2) DEFAULT NULL,
          total_learning_seconds INT NOT NULL DEFAULT 0,
          current_streak INT NOT NULL DEFAULT 0,
          longest_streak INT NOT NULL DEFAULT 0,
          last_active_date DATE DEFAULT NULL,
          created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
        ) ENGINE=InnoDB
        """,
        """
        CREATE TABLE IF NOT EXISTS initial_assessments (
          id INT AUTO_INCREMENT PRIMARY KEY,
          user_id INT NOT NULL,
          score INT NOT NULL,
          total_questions INT NOT NULL DEFAULT 15,
          percentage DECIMAL(5,2) NOT NULL,
          recommended_level ENUM('Beginner', 'Intermediate', 'Advanced') NOT NULL,
          answers_json LONGTEXT NOT NULL,
          created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
          CONSTRAINT fk_initial_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        ) ENGINE=InnoDB
        """,
        """
        CREATE TABLE IF NOT EXISTS topic_progress (
          id INT AUTO_INCREMENT PRIMARY KEY,
          user_id INT NOT NULL,
          topic_id INT NOT NULL,
          unlocked TINYINT(1) NOT NULL DEFAULT 0,
          completed TINYINT(1) NOT NULL DEFAULT 0,
          best_score INT NOT NULL DEFAULT 0,
          attempts INT NOT NULL DEFAULT 0,
          tested_out TINYINT(1) NOT NULL DEFAULT 0,
          time_spent_seconds INT NOT NULL DEFAULT 0,
          last_viewed_at TIMESTAMP NULL DEFAULT NULL,
          completed_at TIMESTAMP NULL DEFAULT NULL,
          UNIQUE KEY uq_user_topic (user_id, topic_id),
          CONSTRAINT fk_progress_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        ) ENGINE=InnoDB
        """,
        """
        CREATE TABLE IF NOT EXISTS topic_assessment_attempts (
          id INT AUTO_INCREMENT PRIMARY KEY,
          user_id INT NOT NULL,
          topic_id INT NOT NULL,
          score INT NOT NULL,
          total_questions INT NOT NULL DEFAULT 5,
          passed TINYINT(1) NOT NULL DEFAULT 0,
          answers_json LONGTEXT NOT NULL,
          created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
          CONSTRAINT fk_attempt_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        ) ENGINE=InnoDB
        """,
        """
        CREATE TABLE IF NOT EXISTS daily_activity (
          id INT AUTO_INCREMENT PRIMARY KEY,
          user_id INT NOT NULL,
          activity_date DATE NOT NULL,
          lessons_viewed INT NOT NULL DEFAULT 0,
          queries_run INT NOT NULL DEFAULT 0,
          assessments_taken INT NOT NULL DEFAULT 0,
          minutes_spent DECIMAL(8,2) NOT NULL DEFAULT 0,
          UNIQUE KEY uq_user_date (user_id, activity_date),
          CONSTRAINT fk_activity_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        ) ENGINE=InnoDB
        """,
        """
        CREATE TABLE IF NOT EXISTS query_history (
          id INT AUTO_INCREMENT PRIMARY KEY,
          user_id INT NOT NULL,
          topic_id INT DEFAULT NULL,
          query_text TEXT NOT NULL,
          succeeded TINYINT(1) NOT NULL DEFAULT 1,
          rows_returned INT NOT NULL DEFAULT 0,
          execution_ms DECIMAL(8,2) NOT NULL DEFAULT 0,
          created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
          CONSTRAINT fk_query_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        ) ENGINE=InnoDB
        """,
    ]
    conn = _try_mysql_connection(use_db=True)
    try:
        with conn.cursor() as cur:
            for stmt in statements:
                cur.execute(stmt)
        conn.commit()
    finally:
        conn.close()


def fetch_one(sql: str, params: tuple[Any, ...] = ()) -> dict[str, Any] | None:
    if not _initialized:
        init_db()
    with _db_lock:
        if _active_backend == "mysql":
            conn = _try_mysql_connection(use_db=True)
            try:
                with conn.cursor() as cur:
                    cur.execute(_adapt_sql(sql), params)
                    return _normalize_row(cur.fetchone())
            finally:
                conn.close()
        conn = _get_sqlite_conn()
        try:
            row = conn.execute(sql, params).fetchone()
            return _normalize_row(dict(row)) if row else None
        finally:
            conn.close()


def fetch_all(sql: str, params: tuple[Any, ...] = ()) -> list[dict[str, Any]]:
    if not _initialized:
        init_db()
    with _db_lock:
        if _active_backend == "mysql":
            conn = _try_mysql_connection(use_db=True)
            try:
                with conn.cursor() as cur:
                    cur.execute(_adapt_sql(sql), params)
                    return [_normalize_row(r) for r in cur.fetchall() if r is not None]
            finally:
                conn.close()
        conn = _get_sqlite_conn()
        try:
            rows = conn.execute(sql, params).fetchall()
            return [_normalize_row(dict(r)) for r in rows]
        finally:
            conn.close()


def execute(sql: str, params: tuple[Any, ...] = ()) -> int:
    """Execute write query and return lastrowid (if insert) or rowcount."""
    if not _initialized:
        init_db()
    with _db_lock:
        if _active_backend == "mysql":
            conn = _try_mysql_connection(use_db=True)
            try:
                with conn.cursor() as cur:
                    cur.execute(_adapt_sql(sql), params)
                    last_id = cur.lastrowid
                    rowcount = cur.rowcount
                conn.commit()
                return int(last_id) if last_id else int(rowcount)
            finally:
                conn.close()
        conn = _get_sqlite_conn()
        try:
            cur = conn.execute(sql, params)
            conn.commit()
            return int(cur.lastrowid) if cur.lastrowid else int(cur.rowcount)
        finally:
            conn.close()


def now_iso() -> str:
    return datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")


def today_str() -> str:
    return date.today().isoformat()


def record_daily_activity(
    user_id: int,
    lessons_viewed: int = 0,
    queries_run: int = 0,
    assessments_taken: int = 0,
    minutes_spent: float = 0.0,
) -> dict[str, int]:
    """Update daily_activity row and recalculate current/longest streak."""
    today = date.today()
    today_s = today.isoformat()

    existing = fetch_one(
        "SELECT id, lessons_viewed, queries_run, assessments_taken, minutes_spent "
        "FROM daily_activity WHERE user_id = ? AND activity_date = ?",
        (user_id, today_s),
    )
    if existing:
        execute(
            """
            UPDATE daily_activity
            SET lessons_viewed = lessons_viewed + ?,
                queries_run = queries_run + ?,
                assessments_taken = assessments_taken + ?,
                minutes_spent = minutes_spent + ?
            WHERE id = ?
            """,
            (lessons_viewed, queries_run, assessments_taken, round(minutes_spent, 2), existing["id"]),
        )
    else:
        execute(
            """
            INSERT INTO daily_activity (user_id, activity_date, lessons_viewed, queries_run, assessments_taken, minutes_spent)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (user_id, today_s, lessons_viewed, queries_run, assessments_taken, round(minutes_spent, 2)),
        )

    user = fetch_one(
        "SELECT current_streak, longest_streak, last_active_date FROM users WHERE id = ?",
        (user_id,),
    )
    cur_streak = int((user or {}).get("current_streak") or 0)
    longest_streak = int((user or {}).get("longest_streak") or 0)
    last_active_raw = (user or {}).get("last_active_date")

    if last_active_raw:
        last_date = date.fromisoformat(str(last_active_raw)[:10])
        delta = (today - last_date).days
        if delta == 0:
            new_streak = max(cur_streak, 1)
        elif delta == 1:
            new_streak = cur_streak + 1
        else:
            new_streak = 1
    else:
        new_streak = 1

    new_longest = max(longest_streak, new_streak)
    execute(
        "UPDATE users SET current_streak = ?, longest_streak = ?, last_active_date = ? WHERE id = ?",
        (new_streak, new_longest, today_s, user_id),
    )
    return {"current_streak": new_streak, "longest_streak": new_longest}
