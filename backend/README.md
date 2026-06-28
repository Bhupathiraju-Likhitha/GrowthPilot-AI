# GrowthPilot AI - Backend

FastAPI backend for GrowthPilot AI.

Quick start:

1. Create a virtualenv and install requirements:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

2. Run the server:

```bash
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Environment variables:

- `HINDSIGHT_API_KEY` – optional, if not set the backend will use a local JSON store for memories.
- `HINDSIGHT_URL` – optional, default `https://api.hindsight.com`.
- `OLLAMA_URL` – optional, default `http://localhost:11434`.
- `OLLAMA_MODEL` – optional, default `llama3:latest`.

Create a `.env` file at the backend root or copy from `.env.example`.
