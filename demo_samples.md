# TestGen AI Sample Inputs and API Guide

Use these samples to test the **TestGen AI** generator. You can copy-paste these snippets into the **Input Panel** in the UI.

---

## 1. Sample Inputs for Generation

### Type: Code (White Box Recommendation)
**Snippet: `math_utils.py`**
```python
def calculate_grade(score):
    if not isinstance(score, (int, float)):
        raise TypeError("Score must be numeric")
    
    if score < 0 or score > 100:
        raise ValueError("Score must be between 0 and 100")
        
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    elif score >= 60:
        return 'D'
    else:
        return 'F'
```

### Type: API Endpoint (Black Box Recommendation)
**Snippet: `User Registration API`**
```text
POST /api/v1/register
Content-Type: application/json

Payload:
{
  "username": "string (min 5, max 20, alphanumeric)",
  "email": "valid email format",
  "password": "string (min 8, must contain 1 special char)",
  "age": "integer (optional, min 13)"
}

Responses:
201 Created: { "id": "uuid", "status": "success" }
400 Bad Request: { "error": "validation_failed", "details": "..." }
409 Conflict: { "error": "user_exists" }
```

### Type: User Story
**Snippet: `Bank Withdrawal`**
```text
As a bank customer, 
I want to withdraw money from my account,
So that I can have cash on hand.

Acceptance Criteria:
- Customer must have sufficient balance.
- Withdrawal amount must be a positive number.
- Daily withdrawal limit is $500.
- Should update account balance after successful withdrawal.
```

---

## 2. TestGen AI Backend API Endpoints

If you want to interact with the backend programmatically, use these endpoints:

### 1. Generate Tests
**Endpoint:** `POST /api/generate/`  
**Description:** Main endpoint to generate test suites and quality scores.

```bash
curl -X POST http://localhost:8000/api/generate/ \
     -H "Content-Type: application/json" \
     -d '{
       "input": "def add(a, b): return a + b",
       "type": "code",
       "mode": "black_box"
     }'
```

### 2. Heal a Failing Test
**Endpoint:** `POST /api/heal/`  
**Description:** Repairs a failing test based on the error message.

```bash
curl -X POST http://localhost:8000/api/heal/ \
     -H "Content-Type: application/json" \
     -d '{
       "failing_test": "def test_sum(): assert sum(1, 2) == 4",
       "error_msg": "AssertionError: 3 != 4"
     }'
```

### 3. Export GitHub Actions Workflow
**Endpoint:** `POST /api/export/`  
**Description:** Generates a `.github/workflows/test.yml` content.

```bash
curl -X POST http://localhost:8000/api/export/ \
     -H "Content-Type: application/json" \
     -d '{
       "framework": "pytest",
       "tests": {
         "pytest": "import pytest\ndef test_pass(): assert True"
       }
     }'
```

### 4. Recent Sessions
**Endpoint:** `GET /api/sessions/`  
**Description:** Retrieves the last 20 generation sessions.

```bash
curl -X GET http://localhost:8000/api/sessions/
```
