"""Application configuration loaded from environment variables."""
from __future__ import annotations

import os
import secrets
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

try:
    from dotenv import load_dotenv
    load_dotenv(BASE_DIR / ".env")
except ImportError:
    pass

DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

DB_BACKEND = os.getenv("DB_BACKEND", "auto").strip().lower()
DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_NAME = os.getenv("DB_NAME", "sql_vision")
PRACTICE_DB_NAME = os.getenv("PRACTICE_DB_NAME", "sql_vision_practice")

SQLITE_PATH = BASE_DIR / os.getenv("SQLITE_PATH", "data/sql_vision.db")
PRACTICE_SQLITE_PATH = BASE_DIR / os.getenv("PRACTICE_SQLITE_PATH", "data/sql_vision_practice.db")

_SECRET_FILE = DATA_DIR / ".secret_key"


def _load_secret_key() -> str:
    env_key = os.getenv("SECRET_KEY", "").strip()
    if env_key and env_key != "change-this-to-a-long-random-secret-key-in-production":
        return env_key
    if _SECRET_FILE.exists():
        stored = _SECRET_FILE.read_text(encoding="utf-8").strip()
        if stored:
            return stored
    generated = secrets.token_hex(32)
    _SECRET_FILE.write_text(generated, encoding="utf-8")
    return generated


SECRET_KEY = _load_secret_key()
TOKEN_EXPIRE_HOURS = int(os.getenv("TOKEN_EXPIRE_HOURS", "72"))
FRONTEND_DIR = BASE_DIR / "frontend"
