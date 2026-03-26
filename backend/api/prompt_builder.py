from __future__ import annotations


def build_black_box_prompt(user_input: str, input_type: str) -> str:
    return f"""
You are a QA engineer performing BLACK BOX testing.
You have NO access to internal code implementation.
Treat the following {input_type} as a sealed black box.

INTERFACE / CONTRACT:
{user_input}

RULES (strict):
- Test ONLY external behavior and observable outputs
- Do NOT reference internal variable names or logic
- Cover: happy path, equivalence classes, boundary values,
  negative cases, null/empty inputs, error conditions,
  and at least one SQL injection / security test
- Each test must have a clear docstring explaining the scenario
- Return ONLY code with no explanation

OUTPUT:
===PYTEST===
<pytest tests here>
===JUNIT===
<junit tests here>
===JEST===
<jest tests here>
""".strip()


def build_white_box_prompt(user_input: str, input_type: str) -> str:
    return f"""
You are a senior engineer performing WHITE BOX testing.
You have FULL access to the source code below.
Analyze every branch, condition, loop, and exception handler.

SOURCE CODE:
{user_input}

REQUIREMENTS:
1. Identify every conditional branch (if/elif/else, try/except)
2. Write at least one test per branch to ensure it is executed
3. Test loop boundaries: 0 iterations, 1 iteration, N iterations
4. Assert internal state changes where observable via return value
5. Use mocking/patching for external dependencies
6. Include code coverage comments: # covers: branch X
7. Achieve 100% statement and branch coverage
8. Return ONLY runnable code

OUTPUT:
===PYTEST===
<pytest with full branch coverage>
===JUNIT===
<junit with full branch coverage>
===JEST===
<jest with full branch coverage>
""".strip()


def build_prompt(user_input: str, input_type: str, test_mode: str) -> str:
    if test_mode == "white_box":
        return build_white_box_prompt(user_input, input_type)
    return build_black_box_prompt(user_input, input_type)

