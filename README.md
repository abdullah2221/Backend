# ⚡ FastAPI Backend

A production-ready **FastAPI** backend managed with **Poetry**.

## 🛠 Requirements
- Python 3.9+
- [Poetry](https://python-poetry.org/)

## 🚀 Quick Start

```bash
# 1. Install dependencies
make install       # or: poetry install

# 2. Start development server (hot-reload)
make dev           # or: poetry run uvicorn app.main:app --reload --port 8000
```

## 📋 Available Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Welcome / root |
| `GET` | `/api/v1/health` | Health check |
| `GET` | `/api/v1/items` | List all items |
| `POST` | `/api/v1/items` | Create item |
| `GET` | `/api/v1/items/{id}` | Get item by ID |
| `PUT` | `/api/v1/items/{id}` | Update item |
| `DELETE` | `/api/v1/items/{id}` | Delete item |

## 📖 Interactive Docs

Once running, open your browser:
- **Swagger UI** → http://localhost:8000/docs
- **ReDoc** → http://localhost:8000/redoc

## 🧪 Run Tests

```bash
make test   # or: poetry run pytest tests/ -v
```

## 📁 Project Structure

```
.
├── app/
│   ├── main.py              # FastAPI app + middleware + routing
│   ├── core/
│   │   └── config.py        # Settings (pydantic-settings + .env)
│   ├── api/
│   │   └── v1/
│   │       ├── router.py    # Aggregates all v1 routers
│   │       └── endpoints/
│   │           ├── health.py
│   │           └── items.py
│   ├── models/
│   │   └── item.py          # Pydantic schemas
│   └── services/
│       └── item_service.py  # Business logic
├── tests/
│   ├── test_health.py
│   └── test_items.py
├── .env                     # Local env vars (not committed)
├── .env.example             # Env template
├── pyproject.toml           # Poetry project manifest
└── Makefile                 # Dev shortcuts
```

## ⚙️ Environment Variables

Copy `.env.example` to `.env` and adjust:

```
APP_NAME="FastAPI Backend"
APP_ENV=development
DEBUG=true
HOST=0.0.0.0
PORT=8000
SECRET_KEY=your-secret-key-here
ALLOWED_ORIGINS=["http://localhost:3000"]
```
