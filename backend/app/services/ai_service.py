import json

from openai import OpenAI

from backend.app.core.config import get_settings
from backend.app.schemas.cases import CaseAnalysisResult
from backend.app.services.fallback_analyzer import analyze_with_rules

settings = get_settings()


SYSTEM_PROMPT = """
You are a humanitarian case triage assistant for local aid teams in Yemen.
Return strictly valid JSON matching the requested schema.
Do not invent facts. If a field is not present, return an empty string, empty list, or 0.
Never recommend denying aid automatically. Always require human review or field verification.
"""


def analyze_case(raw_text: str, duplicate_warning: str = "") -> CaseAnalysisResult:
    if not settings.use_openai or not settings.openai_api_key:
        return analyze_with_rules(raw_text, duplicate_warning=duplicate_warning)

    client = OpenAI(api_key=settings.openai_api_key)

    user_prompt = f"""
Analyze the humanitarian aid request below.

Return JSON with these keys:
applicant_name, location, family_size, income_status, case_type, priority,
risk_score, needs, red_flags, recommended_action, donor_summary.

Rules:
- priority must be one of: Low, Medium, High, Critical.
- risk_score must be an integer from 0 to 100.
- donor_summary must be privacy-aware and concise.
- Do not fabricate information.
- If uncertain, recommend field verification.

Aid request:
{raw_text}
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.1,
    )

    content = response.choices[0].message.content or "{}"

    try:
        data = json.loads(content)
        result = CaseAnalysisResult(**data)
        result.duplicate_warning = duplicate_warning
        return result
    except Exception:
        return analyze_with_rules(raw_text, duplicate_warning=duplicate_warning)
