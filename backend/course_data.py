"""Unified accessors for SQL VISION's 20 topics and 15-question initial assessment."""
from __future__ import annotations

from typing import Any

from backend.course_content_1 import TOPICS_1_TO_10
from backend.course_content_2 import TOPICS_11_TO_20
from backend.initial_assessment import INITIAL_ASSESSMENT_QUESTIONS

ALL_TOPICS: list[dict[str, Any]] = TOPICS_1_TO_10 + TOPICS_11_TO_20
TOPICS_BY_ID: dict[int, dict[str, Any]] = {t["id"]: t for t in ALL_TOPICS}
TOTAL_TOPICS = len(ALL_TOPICS)


def public_initial_questions() -> list[dict[str, Any]]:
    return [
        {
            "id": q["id"],
            "level": q["level"],
            "topic": q["topic"],
            "question": q["question"],
            "options": q["options"],
        }
        for q in INITIAL_ASSESSMENT_QUESTIONS
    ]


def public_topic_summary(topic: dict[str, Any]) -> dict[str, Any]:
    return {
        "id": topic["id"],
        "slug": topic["slug"],
        "title": topic["title"],
        "level": topic["level"],
        "duration_minutes": topic["duration_minutes"],
        "scene_type": topic["scene_type"],
        "tagline": topic["tagline"],
    }


def public_topic_detail(topic: dict[str, Any]) -> dict[str, Any]:
    return {
        "id": topic["id"],
        "slug": topic["slug"],
        "title": topic["title"],
        "level": topic["level"],
        "duration_minutes": topic["duration_minutes"],
        "scene_type": topic["scene_type"],
        "tagline": topic["tagline"],
        "summary": topic["summary"],
        "steps": topic["steps"],
        "key_concepts": topic["key_concepts"],
        "examples": topic["examples"],
        "activity": {
            "title": topic["activity"]["title"],
            "prompt": topic["activity"]["prompt"],
            "hint": topic["activity"]["hint"],
            "solution_sql": topic["activity"]["solution_sql"],
        },
        "quiz": [
            {
                "id": q["id"],
                "question": q["question"],
                "options": q["options"],
            }
            for q in topic["quiz"]
        ],
    }
