# Safedify – AI-Powered HSE & Safety Management Platform (Backend)

FastAPI backend for the **Safedify** platform covering Risk Assessment, Incident Management, Inspection & Audit, Training & Compliance, Environmental Monitoring, Reporting, and an AI Reflective / Explainability Agent.

## Quick Start

```bash
cd safedify_backend

# Create virtual environment (optional but recommended)
python -m venv .venv && source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env   # then edit .env

# Run the server
uvicorn app.main:app --reload
```

The API will be available at **http://localhost:8000** with interactive docs at `/docs`.

## Project Structure

```
safedify_backend/
├── app/
│   ├── main.py          # FastAPI application entry point
│   ├── config.py        # Pydantic settings (env vars)
│   ├── database.py      # SQLAlchemy engine & session
│   ├── models/          # ORM models (User, Risk, Incident, …)
│   ├── schemas/         # Pydantic request/response schemas
│   ├── routers/         # API route handlers
│   ├── services/        # Business logic layer
│   ├── agents/          # AI Reflective / Explainability Agent
│   ├── core/            # Security (JWT, passwords) & dependencies
│   └── utils/           # Shared helpers
├── tests/               # Pytest test suite
├── requirements.txt
├── .env
└── README.md
```

## API Endpoints

| Module               | Method | Endpoint                          |
|----------------------|--------|-----------------------------------|
| **Auth**             | POST   | `/api/auth/register`              |
|                      | POST   | `/api/auth/login`                 |
|                      | GET    | `/api/auth/me`                    |
| **Risk Assessment**  | CRUD   | `/api/risks/`                     |
| **Incidents**        | CRUD   | `/api/incidents/`                 |
| **Inspections**      | CRUD   | `/api/inspections/`               |
| **Training**         | CRUD   | `/api/training/`                  |
| **Environmental**    | CRUD   | `/api/environmental/`             |
| **Reports**          | GET    | `/api/reports/dashboard`          |
|                      | GET    | `/api/reports/risks/breakdown`    |
|                      | GET    | `/api/reports/incidents/breakdown`|

All CRUD endpoints support `GET /`, `GET /{id}`, `POST /`, `PUT /{id}`, `DELETE /{id}`.

## Authentication

JWT-based. Register → Login → use the returned `access_token` as a Bearer token.

## AI Reflective Agent

When `OPENAI_API_KEY` is set the agent uses an LLM for deep safety analysis. Without a key it falls back to a deterministic rule-based engine.

## Testing

```bash
cd safedify_backend
pytest tests/ -v
```
