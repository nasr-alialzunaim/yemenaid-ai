# Architecture

YemenAid AI is split into two runtime layers:

1. **Backend API** using FastAPI.
2. **Frontend UI** using Streamlit.

The system stores cases in SQLite through SQLAlchemy and uses a rule-based analyzer by default. OpenAI integration is optional and can be enabled with environment variables.

---

## Backend Modules

```text
backend/app/
├── main.py
├── api/
├── core/
├── db/
├── schemas/
└── services/
```

### API Layer

Responsible for HTTP endpoints:

- Case analysis
- Case listing
- Duplicate checking
- Dashboard summary

### Service Layer

Responsible for business logic:

- Priority scoring
- Fallback analysis
- Duplicate detection
- Dashboard aggregation

### Database Layer

Uses SQLAlchemy models and SQLite by default.

---

## Data Flow

```text
User input
  ↓
FastAPI endpoint
  ↓
Duplicate check
  ↓
AI or fallback analysis
  ↓
Priority scoring
  ↓
Database save
  ↓
Response to UI/API
```

---

## AI Strategy

The project is designed to work without a paid AI provider. The default analyzer uses transparent scoring rules.

If `USE_OPENAI=true` and `OPENAI_API_KEY` is configured, the AI service can use an OpenAI model for structured extraction.
