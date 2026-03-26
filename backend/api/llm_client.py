from __future__ import annotations

import os


def _mock_response(prompt: str) -> str:
    sample_pytest = """import pytest

def test_happy_path():
    \"\"\"Basic sanity test for provided input.\"\"\"
    assert True
"""

    sample_junit = """import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

public class GeneratedTests {
  @Test
  void happyPath() {
    assertTrue(true);
  }
}
"""

    sample_jest = """test('happy path', () => {
  expect(true).toBe(true);
});
"""
    return "\n".join(
        [
            "===PYTEST===",
            sample_pytest.strip(),
            "===JUNIT===",
            sample_junit.strip(),
            "===JEST===",
            sample_jest.strip(),
        ]
    )


def call_llm(prompt: str) -> str:
    provider = os.getenv("LLM_PROVIDER", "mock").lower().strip()

    if provider == "openai" and os.getenv("OPENAI_API_KEY"):
        try:
            from openai import OpenAI

            client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
            model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
            resp = client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": "Return only the requested output format."},
                    {"role": "user", "content": prompt},
                ],
                temperature=float(os.getenv("OPENAI_TEMPERATURE", "0.2")),
            )
            return resp.choices[0].message.content or ""
        except Exception:
            return _mock_response(prompt)

    if provider == "gemini" and os.getenv("GEMINI_API_KEY"):
        try:
            import google.generativeai as genai

            genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
            model = genai.GenerativeModel(os.getenv("GEMINI_MODEL", "gemini-1.5-flash"))
            resp = model.generate_content(prompt)
            return (resp.text or "").strip()
        except Exception:
            return _mock_response(prompt)

    return _mock_response(prompt)
