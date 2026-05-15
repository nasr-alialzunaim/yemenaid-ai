# API Documentation

Run the backend:

```bash
uvicorn backend.app.main:app --reload
```

Open Swagger UI:

```text
http://127.0.0.1:8000/docs
```

---

## Analyze Case

```http
POST /api/cases/analyze
```

Request:

```json
{
  "raw_text": "أسرة نازحة في تعز مكونة من 7 أفراد، لا يوجد دخل، طفلان يعانيان من سوء تغذية.",
  "source": "whatsapp"
}
```

Response:

```json
{
  "id": 1,
  "priority": "Critical",
  "risk_score": 85,
  "needs": ["Medical support", "Food basket"],
  "red_flags": ["Displacement", "No income"],
  "recommended_action": "Urgent field verification within 24 hours...",
  "donor_summary": "Household of 7 in Taiz requires..."
}
```

---

## List Cases

```http
GET /api/cases
```

---

## Get Case

```http
GET /api/cases/{case_id}
```

---

## Delete Case

```http
DELETE /api/cases/{case_id}
```

---

## Check Duplicates

```http
POST /api/duplicates/check
```

Request:

```json
{
  "raw_text": "أسرة نازحة في تعز لا يوجد دخل وتحتاج غذاء ودواء."
}
```

---

## Dashboard Summary

```http
GET /api/dashboard/summary
```
