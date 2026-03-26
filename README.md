# TestGen AI

AI-powered automatic test case generator supporting **Black Box** and **White Box** testing, exporting **Pytest**, **JUnit**, and **Jest** suites, plus **Quality Scoring**, **Self-Healing**, and **GitHub Actions CI/CD export**.

## Run with Docker (recommended)

1. Create an env file:

```bash
cp .env.example .env
```

2. Start everything:

```bash
docker compose up --build
```

3. Open:
- Frontend: `http://localhost:5173`
- Backend API: `http://localhost:8000/api/generate/`

By default, `.env.example` uses `LLM_PROVIDER=mock` so the app runs without API keys.

## Local dev (no Docker)

### Backend

```bash
cd backend
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp ../.env.example ../.env
python manage.py migrate
python manage.py runserver
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

If you run backend locally, you can set:

```bash
export VITE_API_BASE="http://localhost:8000/api"
```
