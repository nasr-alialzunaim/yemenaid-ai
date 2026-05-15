# YemenAid AI

**YemenAid AI** is an AI-assisted humanitarian case triage tool designed for local initiatives, charities, and volunteer teams in Yemen.

It helps transform unstructured aid requests into structured case records, urgency scores, recommended interventions, duplicate alerts, and donor-ready summaries.

> The project is designed as a practical open-source prototype. It does **not** replace field verification, professional medical judgment, legal review, or official humanitarian assessment standards.

---

## Problem

Many local aid teams receive requests through WhatsApp, paper forms, calls, social media, and informal messages. These requests are often unstructured, duplicated, incomplete, and difficult to prioritize.

YemenAid AI helps teams:

- Analyze humanitarian aid requests.
- Extract family size, location, income status, health risks, displacement status, and requested support.
- Score case urgency from 0 to 100.
- Detect possible duplicate cases.
- Generate a concise donor-safe summary.
- View dashboard statistics.
- Store and search cases locally.

---

## Core Features

### 1. Case Analysis

Input Arabic or English free text:

```text
الاسم: أم محمد
المدينة: تعز
عدد أفراد الأسرة: 7
الدخل: لا يوجد
الحالة: نازحة، لديها طفلان يعانيان من سوء تغذية، الإيجار متأخر شهرين.
نوع المساعدة المطلوبة: غذاء وإيجار ودواء
```

Output:

```json
{
  "case_type": "Food / Rent / Health",
  "priority": "Critical",
  "risk_score": 92,
  "needs": ["Food basket", "Rent support", "Medical support"],
  "red_flags": ["Displacement", "No income", "Children at risk"],
  "recommended_action": "Urgent field verification within 24 hours",
  "donor_summary": "A displaced household of 7 requires urgent food, medical, and rent support."
}
```

### 2. Priority Scoring

The scoring engine considers indicators such as:

- No income
- Displacement
- Children
- Malnutrition
- Chronic illness
- Disability
- Widow/orphan household
- Rent debt
- Food insecurity
- Medical emergency

### 3. Duplicate Detection

Uses fuzzy text similarity to detect possible duplicate aid requests.

### 4. Donor Summary Generation

Generates a concise, privacy-aware summary for reports and donor communication.

### 5. Dashboard

Provides summary metrics:

- Total cases
- Critical cases
- High priority cases
- Average risk score
- Top locations
- Top requested needs

### 6. Works Without an AI API Key

YemenAid AI includes a fallback rule-based analyzer. If `OPENAI_API_KEY` is not configured, the project still works.

If an OpenAI API key is configured, the AI service can be extended to use model-assisted extraction.

---

## Tech Stack

- Python
- FastAPI
- Streamlit
- SQLite
- SQLAlchemy
- Pydantic
- RapidFuzz
- python-dotenv
- pytest
- ruff

---

## Project Structure

```text
yemenaid-ai/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── api/
│   │   ├── core/
│   │   ├── db/
│   │   ├── schemas/
│   │   └── services/
│   └── requirements.txt
│
├── frontend/
│   └── streamlit_app.py
│
├── docs/
├── examples/
├── tests/
├── .github/workflows/python-ci.yml
├── .env.example
├── .gitignore
├── LICENSE
├── pyproject.toml
└── README.md
```

---

## Installation

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\activate
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r backend/requirements.txt
```

Copy environment file:

```bash
cp .env.example .env
```

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

---

## Run Backend

```bash
uvicorn backend.app.main:app --reload
```

Open API documentation:

```text
http://127.0.0.1:8000/docs
```

---

## Run Frontend

In another terminal:

```bash
streamlit run frontend/streamlit_app.py
```

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/cases/analyze` | Analyze and save a case |
| GET | `/api/cases` | List saved cases |
| GET | `/api/cases/{case_id}` | Get case by ID |
| DELETE | `/api/cases/{case_id}` | Delete case |
| POST | `/api/duplicates/check` | Check possible duplicates |
| GET | `/api/dashboard/summary` | Dashboard summary |

---

## Example Request

```bash
curl -X POST "http://127.0.0.1:8000/api/cases/analyze" \
  -H "Content-Type: application/json" \
  -d '{
    "raw_text": "أسرة نازحة في تعز مكونة من 7 أفراد، لا يوجد دخل، طفلان يعانيان من سوء تغذية، الإيجار متأخر شهرين.",
    "source": "whatsapp"
  }'
```

---

## Safety and Ethics

YemenAid AI is a decision-support tool only.

It must not be used to deny aid automatically. Human review is required before any action.

The system should avoid storing unnecessary sensitive data. Teams should anonymize records where possible and follow local legal and organizational privacy requirements.

---

## Roadmap

- CSV/Excel import
- Case assignment workflow
- Offline-first desktop mode
- Arabic PDF report export
- Role-based access control
- Map-based location dashboard
- Integration with WhatsApp exports
- Local LLM support

---

## License

MIT License.
