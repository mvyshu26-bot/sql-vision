"""SQL VISION - FastAPI Backend Application."""
from __future__ import annotations

import calendar
import json
import re
from contextlib import asynccontextmanager
from datetime import date, timedelta
from typing import Any

from fastapi import Depends, FastAPI, HTTPException, Query, Response, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from backend import auth, config, course_data, database, practice_db
from backend.initial_assessment import INITIAL_ASSESSMENT_QUESTIONS

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


@asynccontextmanager
async def lifespan(_app: FastAPI):
    database.init_db()
    practice_db.init_practice_db()
    yield


app = FastAPI(title="SQL VISION API", version="1.0.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -------------------- Request Models --------------------


class RegisterRequest(BaseModel):
    name: str = Field(..., min_length=2, max_length=120)
    email: str = Field(..., min_length=5, max_length=190)
    password: str = Field(..., min_length=6, max_length=128)
    confirm_password: str = Field(..., min_length=6, max_length=128)


class LoginRequest(BaseModel):
    email: str = Field(..., min_length=5, max_length=190)
    password: str = Field(..., min_length=1, max_length=128)


class InitialAssessmentSubmit(BaseModel):
    answers: dict[str, int]  # question_id -> selected option index


class TopicAssessmentSubmit(BaseModel):
    answers: dict[str, int]  # question_id -> selected option index


class PracticeQueryRequest(BaseModel):
    sql: str = Field(..., min_length=1, max_length=4000)
    topic_id: int | None = None


class HeartbeatRequest(BaseModel):
    seconds: int = Field(default=30, ge=1, le=120)
    topic_id: int | None = None


# -------------------- Helpers --------------------


def _ensure_topic_rows(user_id: int) -> None:
    existing = database.fetch_all("SELECT topic_id FROM topic_progress WHERE user_id = ?", (user_id,))
    existing_ids = {int(r["topic_id"]) for r in existing}
    for topic in course_data.ALL_TOPICS:
        tid = topic["id"]
        if tid not in existing_ids:
            database.execute(
                """
                INSERT INTO topic_progress (user_id, topic_id, unlocked, completed, best_score, attempts, tested_out, time_spent_seconds)
                VALUES (?, ?, ?, 0, 0, 0, 0, 0)
                """,
                (user_id, tid, 1 if tid == 1 else 0),
            )


def _get_progress_map(user_id: int) -> dict[int, dict[str, Any]]:
    _ensure_topic_rows(user_id)
    rows = database.fetch_all("SELECT * FROM topic_progress WHERE user_id = ? ORDER BY topic_id ASC", (user_id,))
    return {int(r["topic_id"]): r for r in rows}


def _set_auth_cookie(response: Response, token: str) -> None:
    response.set_cookie(
        key="sql_vision_token",
        value=token,
        httponly=True,
        samesite="lax",
        max_age=config.TOKEN_EXPIRE_HOURS * 3600,
    )


def _determine_level_and_unlock(percentage: float) -> tuple[str, int]:
    """
    Criteria from specification:
    - <= 60%: Beginner (start at Topic 1)
    - > 60% and <= 80%: Intermediate (start at Topic 8)
    - > 80%: Advanced (start at Topic 15)
    Returns (level_name, start_topic_id).
    """
    if percentage <= 60.0:
        return ("Beginner", 1)
    if percentage <= 80.0:
        return ("Intermediate", 8)
    return ("Advanced", 15)


# -------------------- Health --------------------


@app.get("/api/health")
def health():
    return {
        "status": "ok",
        "app_db": database.get_backend_status(),
        "practice_db": practice_db.get_schema_info()["engine"],
        "total_topics": course_data.TOTAL_TOPICS,
    }


# -------------------- Auth --------------------


@app.post("/api/auth/register", status_code=status.HTTP_201_CREATED)
def register(payload: RegisterRequest, response: Response):
    name = payload.name.strip()
    email = payload.email.strip().lower()
    if len(name) < 2:
        raise HTTPException(status_code=400, detail="Please enter your full name (at least 2 characters).")
    if not EMAIL_RE.match(email):
        raise HTTPException(status_code=400, detail="Please enter a valid email address.")
    if payload.password != payload.confirm_password:
        raise HTTPException(status_code=400, detail="Passwords do not match.")
    if len(payload.password) < 6:
        raise HTTPException(status_code=400, detail="Password must be at least 6 characters long.")

    existing = database.fetch_one("SELECT id FROM users WHERE email = ?", (email,))
    if existing:
        raise HTTPException(status_code=409, detail="An account with this email already exists.")

    pw_hash = auth.hash_password(payload.password)
    user_id = database.execute(
        """
        INSERT INTO users (name, email, password_hash, current_level, initial_assessment_completed, current_streak, longest_streak)
        VALUES (?, ?, ?, 'Beginner', 0, 0, 0)
        """,
        (name, email, pw_hash),
    )
    _ensure_topic_rows(user_id)
    database.record_daily_activity(user_id)

    token = auth.create_access_token(user_id, email)
    _set_auth_cookie(response, token)
    user = database.fetch_one("SELECT * FROM users WHERE id = ?", (user_id,))
    return {"token": token, "user": auth.public_user(user)}


@app.post("/api/auth/login")
def login(payload: LoginRequest, response: Response):
    email = payload.email.strip().lower()
    user = database.fetch_one("SELECT * FROM users WHERE email = ?", (email,))
    if not user or not auth.verify_password(payload.password, user["password_hash"]):
        raise HTTPException(status_code=401, detail="Invalid email address or password.")

    _ensure_topic_rows(int(user["id"]))
    database.record_daily_activity(int(user["id"]))
    user = database.fetch_one("SELECT * FROM users WHERE id = ?", (user["id"],))
    token = auth.create_access_token(int(user["id"]), user["email"])
    _set_auth_cookie(response, token)
    return {"token": token, "user": auth.public_user(user)}


@app.post("/api/auth/logout")
def logout(response: Response):
    response.delete_cookie("sql_vision_token")
    return {"ok": True}


@app.get("/api/auth/me")
def me(user: dict[str, Any] = Depends(auth.get_current_user)):
    return {
        "user": auth.public_user(user),
        "app_db": database.get_backend_status(),
    }


# -------------------- Initial 15-Question Assessment --------------------


@app.get("/api/assessment/initial")
def get_initial_assessment(user: dict[str, Any] = Depends(auth.get_current_user)):
    latest = database.fetch_one(
        "SELECT id, score, total_questions, percentage, recommended_level, created_at "
        "FROM initial_assessments WHERE user_id = ? ORDER BY id DESC LIMIT 1",
        (user["id"],),
    )
    return {
        "completed": bool(user["initial_assessment_completed"]),
        "total_questions": len(INITIAL_ASSESSMENT_QUESTIONS),
        "questions": course_data.public_initial_questions(),
        "latest_result": latest,
    }


@app.post("/api/assessment/initial/submit")
def submit_initial_assessment(
    payload: InitialAssessmentSubmit,
    user: dict[str, Any] = Depends(auth.get_current_user),
):
    if len(payload.answers) < len(INITIAL_ASSESSMENT_QUESTIONS):
        raise HTTPException(
            status_code=400,
            detail=f"Please answer all {len(INITIAL_ASSESSMENT_QUESTIONS)} questions before submitting.",
        )

    score = 0
    breakdown = []
    for q in INITIAL_ASSESSMENT_QUESTIONS:
        qid_str = str(q["id"])
        selected = payload.answers.get(qid_str)
        if selected is None:
            raise HTTPException(status_code=400, detail=f"Question {q['id']} is missing an answer.")
        is_correct = int(selected) == q["answer_index"]
        if is_correct:
            score += 1
        breakdown.append(
            {
                "id": q["id"],
                "level": q["level"],
                "topic": q["topic"],
                "question": q["question"],
                "options": q["options"],
                "selected_index": int(selected),
                "correct_index": q["answer_index"],
                "is_correct": is_correct,
                "explanation": q["explanation"],
            }
        )

    total = len(INITIAL_ASSESSMENT_QUESTIONS)
    percentage = round((score / total) * 100.0, 2)
    recommended_level, start_topic_id = _determine_level_and_unlock(percentage)

    user_id = int(user["id"])
    database.execute(
        """
        INSERT INTO initial_assessments (user_id, score, total_questions, percentage, recommended_level, answers_json)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (user_id, score, total, percentage, recommended_level, json.dumps(payload.answers)),
    )
    database.execute(
        """
        UPDATE users
        SET initial_assessment_completed = 1,
            initial_score = ?,
            initial_percentage = ?,
            current_level = ?
        WHERE id = ?
        """,
        (score, percentage, recommended_level, user_id),
    )

    _ensure_topic_rows(user_id)
    # Unlock up to start_topic_id. Topics before start_topic_id are unlocked & marked tested_out/completed
    # ONLY if student tested above 60%; prior progress from real assessments is never downgraded.
    for topic in course_data.ALL_TOPICS:
        tid = topic["id"]
        if tid < start_topic_id:
            database.execute(
                """
                UPDATE topic_progress
                SET unlocked = 1,
                    completed = 1,
                    tested_out = CASE WHEN attempts = 0 THEN 1 ELSE tested_out END
                WHERE user_id = ? AND topic_id = ?
                """,
                (user_id, tid),
            )
        elif tid == start_topic_id:
            database.execute(
                "UPDATE topic_progress SET unlocked = 1 WHERE user_id = ? AND topic_id = ?",
                (user_id, tid),
            )

    database.record_daily_activity(user_id, assessments_taken=1, minutes_spent=5.0)
    updated_user = database.fetch_one("SELECT * FROM users WHERE id = ?", (user_id,))
    start_topic = course_data.TOPICS_BY_ID[start_topic_id]

    return {
        "score": score,
        "total_questions": total,
        "percentage": percentage,
        "recommended_level": recommended_level,
        "start_topic": course_data.public_topic_summary(start_topic),
        "message": (
            f"Great work! You scored {percentage:.1f}% (above 60%). We've placed you on the {recommended_level} path starting at Topic {start_topic_id}: {start_topic['title']}."
            if percentage > 60.0
            else f"You scored {percentage:.1f}% (60% or below). We recommend starting from the Beginner level at Topic 1: {start_topic['title']} to build rock-solid foundations."
        ),
        "breakdown": breakdown,
        "user": auth.public_user(updated_user),
    }


# -------------------- Topics & Topic Assessments --------------------


@app.get("/api/topics")
def list_topics(user: dict[str, Any] = Depends(auth.get_current_user)):
    progress_map = _get_progress_map(int(user["id"]))
    items = []
    for topic in course_data.ALL_TOPICS:
        tid = topic["id"]
        p = progress_map.get(tid, {})
        summary = course_data.public_topic_summary(topic)
        summary.update(
            {
                "unlocked": bool(p.get("unlocked", tid == 1)),
                "completed": bool(p.get("completed", 0)),
                "tested_out": bool(p.get("tested_out", 0)),
                "best_score": int(p.get("best_score", 0)),
                "attempts": int(p.get("attempts", 0)),
                "time_spent_seconds": int(p.get("time_spent_seconds", 0)),
                "last_viewed_at": p.get("last_viewed_at"),
                "completed_at": p.get("completed_at"),
            }
        )
        items.append(summary)
    return {"topics": items}


@app.get("/api/topics/{topic_id}")
def get_topic(topic_id: int, user: dict[str, Any] = Depends(auth.get_current_user)):
    topic = course_data.TOPICS_BY_ID.get(topic_id)
    if not topic:
        raise HTTPException(status_code=404, detail="Topic not found.")

    user_id = int(user["id"])
    progress_map = _get_progress_map(user_id)
    p = progress_map.get(topic_id)
    if not p or not bool(p.get("unlocked")):
        raise HTTPException(
            status_code=403,
            detail="This topic is locked. Score at least 3/5 on the previous topic's assessment to unlock it.",
        )

    database.execute(
        "UPDATE topic_progress SET last_viewed_at = ? WHERE user_id = ? AND topic_id = ?",
        (database.now_iso(), user_id, topic_id),
    )
    database.record_daily_activity(user_id, lessons_viewed=1)

    detail = course_data.public_topic_detail(topic)
    detail["progress"] = {
        "unlocked": True,
        "completed": bool(p.get("completed", 0)),
        "tested_out": bool(p.get("tested_out", 0)),
        "best_score": int(p.get("best_score", 0)),
        "attempts": int(p.get("attempts", 0)),
        "time_spent_seconds": int(p.get("time_spent_seconds", 0)),
    }
    prev_topic = course_data.TOPICS_BY_ID.get(topic_id - 1)
    next_topic = course_data.TOPICS_BY_ID.get(topic_id + 1)
    detail["prev_topic"] = {"id": prev_topic["id"], "title": prev_topic["title"]} if prev_topic else None
    detail["next_topic"] = (
        {
            "id": next_topic["id"],
            "title": next_topic["title"],
            "unlocked": bool(progress_map.get(next_topic["id"], {}).get("unlocked", 0)),
        }
        if next_topic
        else None
    )
    return detail


@app.post("/api/topics/{topic_id}/assessment")
def submit_topic_assessment(
    topic_id: int,
    payload: TopicAssessmentSubmit,
    user: dict[str, Any] = Depends(auth.get_current_user),
):
    topic = course_data.TOPICS_BY_ID.get(topic_id)
    if not topic:
        raise HTTPException(status_code=404, detail="Topic not found.")

    user_id = int(user["id"])
    progress_map = _get_progress_map(user_id)
    p = progress_map.get(topic_id)
    if not p or not bool(p.get("unlocked")):
        raise HTTPException(status_code=403, detail="This topic is locked.")

    quiz = topic["quiz"]
    if len(payload.answers) < len(quiz):
        raise HTTPException(status_code=400, detail="Please answer all 5 questions before submitting.")

    score = 0
    breakdown = []
    for q in quiz:
        selected = payload.answers.get(str(q["id"]))
        if selected is None:
            raise HTTPException(status_code=400, detail=f"Question {q['id']} is missing an answer.")
        is_correct = int(selected) == q["answer_index"]
        if is_correct:
            score += 1
        breakdown.append(
            {
                "id": q["id"],
                "question": q["question"],
                "options": q["options"],
                "selected_index": int(selected),
                "correct_index": q["answer_index"],
                "is_correct": is_correct,
                "explanation": q["explanation"],
            }
        )

    passed = score >= 3
    database.execute(
        """
        INSERT INTO topic_assessment_attempts (user_id, topic_id, score, total_questions, passed, answers_json)
        VALUES (?, ?, ?, 5, ?, ?)
        """,
        (user_id, topic_id, score, 1 if passed else 0, json.dumps(payload.answers)),
    )

    new_best = max(int(p.get("best_score", 0)), score)
    new_completed = 1 if (passed or bool(p.get("completed"))) else 0
    completed_at = p.get("completed_at") or (database.now_iso() if passed else None)
    database.execute(
        """
        UPDATE topic_progress
        SET best_score = ?,
            attempts = attempts + 1,
            completed = ?,
            tested_out = CASE WHEN ? = 1 THEN 0 ELSE tested_out END,
            completed_at = ?
        WHERE user_id = ? AND topic_id = ?
        """,
        (new_best, new_completed, 1 if passed else 0, completed_at, user_id, topic_id),
    )

    unlocked_next = None
    if passed and topic_id < course_data.TOTAL_TOPICS:
        next_id = topic_id + 1
        database.execute(
            "UPDATE topic_progress SET unlocked = 1 WHERE user_id = ? AND topic_id = ?",
            (user_id, next_id),
        )
        next_topic = course_data.TOPICS_BY_ID[next_id]
        unlocked_next = {"id": next_topic["id"], "title": next_topic["title"]}

    # Update user current level dynamically when advancing
    if passed:
        if topic_id >= 14:
            database.execute("UPDATE users SET current_level = 'Advanced' WHERE id = ?", (user_id,))
        elif topic_id >= 7 and user.get("current_level") == "Beginner":
            database.execute("UPDATE users SET current_level = 'Intermediate' WHERE id = ?", (user_id,))

    streak = database.record_daily_activity(user_id, assessments_taken=1, minutes_spent=2.0)

    return {
        "topic_id": topic_id,
        "topic_title": topic["title"],
        "score": score,
        "total_questions": 5,
        "passed": passed,
        "best_score": new_best,
        "pass_mark": 3,
        "unlocked_next": unlocked_next,
        "streak": streak,
        "message": (
            f"Awesome! You scored {score}/5 and unlocked the next topic!"
            if passed and unlocked_next
            else (
                f"Congratulations! You scored {score}/5 and completed the final capstone topic!"
                if passed
                else f"You scored {score}/5. You need at least 3/5 to unlock the next topic. Review the explanations below and retake when ready!"
            )
        ),
        "breakdown": breakdown,
    }


# -------------------- Dashboard --------------------


@app.get("/api/dashboard")
def get_dashboard(user: dict[str, Any] = Depends(auth.get_current_user)):
    user_id = int(user["id"])
    progress_map = _get_progress_map(user_id)

    completed_count = sum(1 for p in progress_map.values() if bool(p.get("completed")))
    remaining_count = course_data.TOTAL_TOPICS - completed_count
    completion_pct = round((completed_count / course_data.TOTAL_TOPICS) * 100.0, 1)

    # Current topic: first unlocked & incomplete topic, else last unlocked
    current_topic = None
    for topic in course_data.ALL_TOPICS:
        p = progress_map.get(topic["id"], {})
        if bool(p.get("unlocked")) and not bool(p.get("completed")):
            current_topic = {**course_data.public_topic_summary(topic), "best_score": int(p.get("best_score", 0))}
            break
    if current_topic is None:
        last_topic = course_data.ALL_TOPICS[-1]
        current_topic = {**course_data.public_topic_summary(last_topic), "best_score": int(progress_map[last_topic["id"]].get("best_score", 0))}

    upcoming_topics = []
    for topic in course_data.ALL_TOPICS:
        if topic["id"] > current_topic["id"]:
            p = progress_map.get(topic["id"], {})
            upcoming_topics.append(
                {
                    **course_data.public_topic_summary(topic),
                    "unlocked": bool(p.get("unlocked")),
                    "completed": bool(p.get("completed")),
                }
            )
            if len(upcoming_topics) >= 4:
                break

    # Assessment scores list for Chart.js
    topic_scores = []
    for topic in course_data.ALL_TOPICS:
        p = progress_map.get(topic["id"], {})
        if int(p.get("attempts", 0)) > 0:
            topic_scores.append(
                {
                    "topic_id": topic["id"],
                    "title": topic["title"],
                    "best_score": int(p.get("best_score", 0)),
                    "passed": int(p.get("best_score", 0)) >= 3,
                }
            )

    # Level breakdown
    level_stats = {}
    for lvl in ("Beginner", "Intermediate", "Advanced"):
        lvl_topics = [t for t in course_data.ALL_TOPICS if t["level"] == lvl]
        done = sum(1 for t in lvl_topics if bool(progress_map.get(t["id"], {}).get("completed")))
        level_stats[lvl] = {"completed": done, "total": len(lvl_topics)}

    # Last 7 days activity
    today = date.today()
    start_7 = (today - timedelta(days=6)).isoformat()
    recent_rows = database.fetch_all(
        "SELECT activity_date, lessons_viewed, queries_run, assessments_taken, minutes_spent "
        "FROM daily_activity WHERE user_id = ? AND activity_date >= ? ORDER BY activity_date ASC",
        (user_id, start_7),
    )
    by_date = {str(r["activity_date"])[:10]: r for r in recent_rows}
    weekly_activity = []
    for i in range(6, -1, -1):
        d = today - timedelta(days=i)
        ds = d.isoformat()
        row = by_date.get(ds)
        weekly_activity.append(
            {
                "date": ds,
                "label": d.strftime("%a"),
                "minutes_spent": round(float(row["minutes_spent"]), 1) if row else 0,
                "queries_run": int(row["queries_run"]) if row else 0,
                "assessments_taken": int(row["assessments_taken"]) if row else 0,
                "lessons_viewed": int(row["lessons_viewed"]) if row else 0,
            }
        )

    queries_total_row = database.fetch_one(
        "SELECT COUNT(*) AS cnt FROM query_history WHERE user_id = ?", (user_id,)
    )
    fresh_user = database.fetch_one("SELECT * FROM users WHERE id = ?", (user_id,))

    return {
        "user": auth.public_user(fresh_user),
        "app_db": database.get_backend_status(),
        "practice_db": practice_db.get_schema_info()["engine"],
        "completion_percentage": completion_pct,
        "completed_lessons": completed_count,
        "remaining_lessons": remaining_count,
        "total_lessons": course_data.TOTAL_TOPICS,
        "queries_run_total": int((queries_total_row or {}).get("cnt") or 0),
        "current_topic": current_topic,
        "upcoming_topics": upcoming_topics,
        "topic_scores": topic_scores,
        "level_stats": level_stats,
        "weekly_activity": weekly_activity,
    }


# -------------------- Practice SQL Sandbox --------------------


@app.get("/api/practice/schema")
def practice_schema(_user: dict[str, Any] = Depends(auth.get_current_user)):
    return practice_db.get_schema_info()


@app.post("/api/practice/run")
def run_practice_query(
    payload: PracticeQueryRequest,
    user: dict[str, Any] = Depends(auth.get_current_user),
):
    result = practice_db.execute_practice_query(payload.sql)
    user_id = int(user["id"])
    database.execute(
        """
        INSERT INTO query_history (user_id, topic_id, query_text, succeeded, rows_returned, execution_ms)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            user_id,
            payload.topic_id,
            payload.sql.strip()[:2000],
            1 if result["ok"] else 0,
            int(result.get("row_count", 0)),
            float(result.get("execution_ms", 0.0)),
        ),
    )
    streak = database.record_daily_activity(user_id, queries_run=1, minutes_spent=0.5)
    result["streak"] = streak
    return result


@app.get("/api/practice/history")
def practice_history(user: dict[str, Any] = Depends(auth.get_current_user)):
    rows = database.fetch_all(
        """
        SELECT id, topic_id, query_text, succeeded, rows_returned, execution_ms, created_at
        FROM query_history
        WHERE user_id = ?
        ORDER BY id DESC
        LIMIT 25
        """,
        (user["id"],),
    )
    return {"history": rows}


# -------------------- Streak System --------------------


@app.get("/api/streak")
def get_streak(
    year: int | None = Query(default=None, ge=2020, le=2100),
    month: int | None = Query(default=None, ge=1, le=12),
    user: dict[str, Any] = Depends(auth.get_current_user),
):
    today = date.today()
    y = year or today.year
    m = month or today.month
    first_day = date(y, m, 1)
    last_day_num = calendar.monthrange(y, m)[1]
    last_day = date(y, m, last_day_num)

    user_id = int(user["id"])
    rows = database.fetch_all(
        """
        SELECT activity_date, lessons_viewed, queries_run, assessments_taken, minutes_spent
        FROM daily_activity
        WHERE user_id = ? AND activity_date >= ? AND activity_date <= ?
        ORDER BY activity_date ASC
        """,
        (user_id, first_day.isoformat(), last_day.isoformat()),
    )
    total_active_row = database.fetch_one(
        "SELECT COUNT(*) AS cnt FROM daily_activity WHERE user_id = ?",
        (user_id,),
    )
    fresh_user = database.fetch_one("SELECT current_streak, longest_streak, last_active_date FROM users WHERE id = ?", (user_id,))
    cur_streak = int((fresh_user or {}).get("current_streak") or 0)
    longest_streak = int((fresh_user or {}).get("longest_streak") or 0)

    milestones = [
        {"days": 3, "title": "Starter Spark", "unlocked": longest_streak >= 3},
        {"days": 7, "title": "Weekly Warrior", "unlocked": longest_streak >= 7},
        {"days": 14, "title": "Fortnight Focus", "unlocked": longest_streak >= 14},
        {"days": 30, "title": "SQL Master Habit", "unlocked": longest_streak >= 30},
    ]

    if cur_streak >= 14:
        encouragement = "Unstoppable momentum! Your daily SQL habit is putting you ahead of the curve."
    elif cur_streak >= 7:
        encouragement = "A full week strong! Keep practicing one query a day to hit 14 days."
    elif cur_streak >= 3:
        encouragement = "Nice rhythm! You're building real muscle memory with SQL."
    else:
        encouragement = "Great start! Complete a lesson or run one SQL query each day to grow your streak."

    return {
        "year": y,
        "month": m,
        "month_name": first_day.strftime("%B"),
        "current_streak": cur_streak,
        "longest_streak": longest_streak,
        "total_active_days": int((total_active_row or {}).get("cnt") or 0),
        "last_active_date": str((fresh_user or {}).get("last_active_date") or ""),
        "activities": rows,
        "milestones": milestones,
        "encouragement": encouragement,
    }


# -------------------- Progress & Analytics --------------------


@app.get("/api/progress")
def get_progress(user: dict[str, Any] = Depends(auth.get_current_user)):
    user_id = int(user["id"])
    progress_map = _get_progress_map(user_id)
    fresh_user = database.fetch_one("SELECT * FROM users WHERE id = ?", (user_id,))

    topics_out = []
    for topic in course_data.ALL_TOPICS:
        p = progress_map.get(topic["id"], {})
        topics_out.append(
            {
                "id": topic["id"],
                "title": topic["title"],
                "level": topic["level"],
                "duration_minutes": topic["duration_minutes"],
                "unlocked": bool(p.get("unlocked", topic["id"] == 1)),
                "completed": bool(p.get("completed", 0)),
                "tested_out": bool(p.get("tested_out", 0)),
                "best_score": int(p.get("best_score", 0)),
                "attempts": int(p.get("attempts", 0)),
                "time_spent_seconds": int(p.get("time_spent_seconds", 0)),
                "completed_at": p.get("completed_at"),
            }
        )

    attempts = database.fetch_all(
        """
        SELECT id, topic_id, score, total_questions, passed, created_at
        FROM topic_assessment_attempts
        WHERE user_id = ?
        ORDER BY id DESC
        LIMIT 50
        """,
        (user_id,),
    )
    for a in attempts:
        t = course_data.TOPICS_BY_ID.get(int(a["topic_id"]))
        a["topic_title"] = t["title"] if t else f"Topic {a['topic_id']}"

    initial_history = database.fetch_all(
        """
        SELECT id, score, total_questions, percentage, recommended_level, created_at
        FROM initial_assessments
        WHERE user_id = ?
        ORDER BY id DESC
        LIMIT 10
        """,
        (user_id,),
    )

    completed_count = sum(1 for t in topics_out if t["completed"])
    unlocked_count = sum(1 for t in topics_out if t["unlocked"])
    locked_count = course_data.TOTAL_TOPICS - unlocked_count

    return {
        "user": auth.public_user(fresh_user),
        "completion_percentage": round((completed_count / course_data.TOTAL_TOPICS) * 100.0, 1),
        "completed_count": completed_count,
        "pending_count": course_data.TOTAL_TOPICS - completed_count,
        "unlocked_count": unlocked_count,
        "locked_count": locked_count,
        "total_topics": course_data.TOTAL_TOPICS,
        "total_learning_seconds": int(fresh_user.get("total_learning_seconds") or 0),
        "topics": topics_out,
        "attempts": attempts,
        "initial_history": initial_history,
    }


@app.post("/api/tracking/heartbeat")
def track_heartbeat(
    payload: HeartbeatRequest,
    user: dict[str, Any] = Depends(auth.get_current_user),
):
    user_id = int(user["id"])
    sec = int(payload.seconds)
    database.execute(
        "UPDATE users SET total_learning_seconds = total_learning_seconds + ? WHERE id = ?",
        (sec, user_id),
    )
    if payload.topic_id and payload.topic_id in course_data.TOPICS_BY_ID:
        database.execute(
            "UPDATE topic_progress SET time_spent_seconds = time_spent_seconds + ? WHERE user_id = ? AND topic_id = ?",
            (sec, user_id, payload.topic_id),
        )
    database.record_daily_activity(user_id, minutes_spent=sec / 60.0)
    return {"ok": True}


# -------------------- Static Frontend Serving --------------------

if config.FRONTEND_DIR.exists():
    app.mount("/css", StaticFiles(directory=str(config.FRONTEND_DIR / "css")), name="css")
    app.mount("/js", StaticFiles(directory=str(config.FRONTEND_DIR / "js")), name="js")
    app.mount("/vendor", StaticFiles(directory=str(config.FRONTEND_DIR / "vendor")), name="vendor")


@app.get("/{full_path:path}")
def serve_spa(full_path: str):
    if full_path.startswith("api/"):
        raise HTTPException(status_code=404, detail="API endpoint not found.")
    index_file = config.FRONTEND_DIR / "index.html"
    if index_file.exists():
        return FileResponse(str(index_file))
    return {"message": "SQL VISION API running. Frontend files not found yet."}
