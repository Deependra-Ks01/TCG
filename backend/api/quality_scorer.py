from __future__ import annotations

import json
import os

from .llm_client import call_llm


def score_tests(tests: dict) -> dict:
    if os.getenv("LLM_PROVIDER", "mock").lower().strip() == "mock":
        return {
            "coverage": 65,
            "edge_cases": 55,
            "security": 50,
            "readability": 70,
            "overall": 60,
            "suggestions": [
                "Add explicit boundary value tests.",
                "Include at least one negative/security scenario per input type.",
            ],
        }

    prompt = f"""
Rate the following test suite on a scale of 0-100 for each dimension.
Return ONLY valid JSON — no markdown, no explanation.

TESTS:
{json.dumps(tests)}

JSON FORMAT:
{{
  "coverage": 0-100,
  "edge_cases": 0-100,
  "security": 0-100,
  "readability": 0-100,
  "overall": 0-100,
  "suggestions": ["...", "..."]
}}
""".strip()
    raw = call_llm(prompt)
    try:
        return json.loads(raw.strip())
    except Exception:
        return {
            "coverage": 0,
            "edge_cases": 0,
            "security": 0,
            "readability": 0,
            "overall": 0,
            "suggestions": ["Scoring failed: model returned invalid JSON."],
        }
