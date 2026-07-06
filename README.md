# Chat Bot

Production-style AI chatbot — Phase 1 foundation.

## Requirements

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)

## Setup

```powershell
# Install dependencies
uv sync --dev

# Copy environment template
copy .env.example .env
```

## Run

```powershell
uv run uvicorn chatbot.main:app --reload --app-dir src
```

Open http://127.0.0.1:8000/health

## Test

```powershell
uv run pytest
uv run ruff check .
uv run ruff format .
```

## Docker

```powershell
docker compose up --build
```

Health check: http://localhost:8000/health
