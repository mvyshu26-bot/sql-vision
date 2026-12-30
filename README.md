# SQL VISION — Interactive 3D SQL Learning Platform

SQL VISION is a full-stack interactive SQL learning platform built with **FastAPI**, **MySQL** (with automatic local SQLite fallback), **Three.js**, **Chart.js**, and modern vanilla **HTML / CSS / JavaScript**.

## Features Implemented

- **Login & Registration** with salted PBKDF2-SHA256 password hashing and signed HMAC-SHA256 session tokens + ambient 3D hero background.
- **Initial 15-Question SQL Knowledge Assessment** covering Beginner, Intermediate, and Advanced concepts:
  - Scores **≤ 60%** start at **Beginner** (Topic 1 unlocked).
  - Scores **> 60%** automatically recommend **Intermediate** (Topic 8) or **Advanced** (Topic 15) and mark earlier foundational topics as tested out.
- **Personalized Student Dashboard** with KPI cards, current/upcoming topics, and **Chart.js** visualizations.
- **All 20 SQL Course Topics**, each with:
  - A bespoke interactive **Three.js 3D demonstration** (OrbitControls, play/pause, camera reset, step sync, and interactive mode toggles such as `INNER`/`LEFT`/`RIGHT`/`FULL` JOIN and `ASC`/`DESC` ORDER BY).
  - Step-by-step explanations, key concepts, practical SQL examples, an interactive challenge activity, and a live read-only SQL sandbox runner.
  - A **5-question topic assessment** (1 mark each, **≥ 3/5** unlocks the next topic, full answer key & explanations after submission).
- **Interactive SQL Practice Playground** with schema explorer, preset queries, `Ctrl+Enter` execution, and query history.
- **Daily Streak System** with current streak, longest streak, milestones, and interactive monthly activity calendar.
- **Learning Progress Tracking** with completion matrix, locked/unlocked status, attempt history, and auto-tracked learning time.

## Quick Start

```powershell
# 1. Activate the virtual environment (or create one & pip install -r requirements.txt)
.\.venv\Scripts\python.exe run.py
```

Open **http://127.0.0.1:8000** in your browser.

## Connecting to MySQL 8.0

By default (`DB_BACKEND=auto`), SQL VISION tries to connect to MySQL using `.env` and automatically falls back to local SQLite (`data/sql_vision.db` & `data/sql_vision_practice.db`) if MySQL credentials aren't configured yet.

To run directly on your local **MySQL 8.0** server:

1. Copy `.env.example` to `.env`:
   ```powershell
   Copy-Item .env.example .env
   ```
2. Set `DB_BACKEND=mysql` and fill in your MySQL `DB_USER` and `DB_PASSWORD`.
3. (Optional) You can also load the schema manually via `SOURCE backend/mysql_schema.sql;`; otherwise the backend creates both `sql_vision` and `sql_vision_practice` automatically on startup.
4. Restart `.\.venv\Scripts\python.exe run.py`.
