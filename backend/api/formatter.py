from __future__ import annotations

import re


_SECTION_RE = re.compile(r"^===([A-Z_]+)===$", re.MULTILINE)


def parse_output(raw: str) -> dict[str, str]:
    """
    Expected LLM output:
    ===PYTEST===
    ...
    ===JUNIT===
    ...
    ===JEST===
    ...
    """
    raw = (raw or "").strip()
    if not raw:
        return {"pytest": "", "junit": "", "jest": ""}

    parts: dict[str, str] = {}
    matches = list(_SECTION_RE.finditer(raw))
    for idx, m in enumerate(matches):
        key = m.group(1).lower()
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(raw)
        parts[key] = raw[start:end].strip()

    return {
        "pytest": parts.get("pytest", ""),
        "junit": parts.get("junit", ""),
        "jest": parts.get("jest", ""),
    }
