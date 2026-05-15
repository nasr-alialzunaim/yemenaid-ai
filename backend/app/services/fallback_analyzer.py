import re

from backend.app.schemas.cases import CaseAnalysisResult
from backend.app.services.priority_scoring import calculate_priority


LOCATION_KEYWORDS = [
    "صنعاء", "عدن", "تعز", "إب", "الحديدة", "حضرموت", "ذمار", "مأرب",
    "لحج", "أبين", "شبوة", "صعدة", "حجة", "ريمة", "المحويت", "عمران",
    "Sana'a", "Aden", "Taiz", "Ibb", "Hodeidah", "Hadramout", "Marib"
]


def _extract_name(text: str) -> str:
    patterns = [
        r"الاسم[:：]\s*([^\n،,]+)",
        r"اسم الحالة[:：]\s*([^\n،,]+)",
        r"name[:：]\s*([^\n,]+)",
    ]
    for pattern in patterns:
        match = re.search(pattern, text, flags=re.IGNORECASE)
        if match:
            return match.group(1).strip()
    return ""


def _extract_location(text: str) -> str:
    explicit_patterns = [
        r"المدينة[:：]\s*([^\n،,]+)",
        r"المحافظة[:：]\s*([^\n،,]+)",
        r"المنطقة[:：]\s*([^\n،,]+)",
        r"location[:：]\s*([^\n,]+)",
    ]
    for pattern in explicit_patterns:
        match = re.search(pattern, text, flags=re.IGNORECASE)
        if match:
            return match.group(1).strip()

    lowered = text.lower()
    for location in LOCATION_KEYWORDS:
        if location.lower() in lowered:
            return location
    return ""


def _extract_family_size(text: str) -> int:
    patterns = [
        r"عدد أفراد الأسرة[:：]?\s*(\d+)",
        r"مكونة من\s*(\d+)",
        r"family size[:：]?\s*(\d+)",
        r"household of\s*(\d+)",
    ]
    for pattern in patterns:
        match = re.search(pattern, text, flags=re.IGNORECASE)
        if match:
            return int(match.group(1))
    return 0


def _extract_income_status(text: str) -> str:
    lowered = text.lower()
    if any(item in lowered for item in ["لا يوجد دخل", "بدون دخل", "no income"]):
        return "No income"
    if any(item in lowered for item in ["دخل محدود", "low income", "limited income"]):
        return "Limited income"
    if any(item in lowered for item in ["عامل يومي", "daily worker"]):
        return "Unstable daily income"
    return ""


def _case_type_from_needs(needs: list[str]) -> str:
    if not needs:
        return "General Aid"
    return " / ".join(needs)


def analyze_with_rules(raw_text: str, duplicate_warning: str = "") -> CaseAnalysisResult:
    risk_score, priority, red_flags, needs = calculate_priority(raw_text)

    applicant_name = _extract_name(raw_text)
    location = _extract_location(raw_text)
    family_size = _extract_family_size(raw_text)
    income_status = _extract_income_status(raw_text)

    if not needs:
        needs = ["Field verification"]

    recommended_action = {
        "Critical": "Urgent field verification within 24 hours and immediate referral if confirmed.",
        "High": "Field verification within 48 hours and prioritization for available assistance.",
        "Medium": "Schedule verification and compare with current assistance pipeline.",
        "Low": "Register the case and request missing documentation before escalation.",
    }.get(priority, "Review by field team.")

    summary_parts = []
    if family_size:
        summary_parts.append(f"Household of {family_size}")
    if location:
        summary_parts.append(f"in {location}")
    if applicant_name:
        summary_parts.append(f"reported by {applicant_name}")
    if needs:
        summary_parts.append(f"requires {', '.join(needs)}")
    if red_flags:
        summary_parts.append(f"Key risk indicators: {', '.join(red_flags)}")

    donor_summary = ". ".join(summary_parts).strip()
    if donor_summary:
        donor_summary += "."
    else:
        donor_summary = "The case requires field verification and structured needs assessment."

    return CaseAnalysisResult(
        applicant_name=applicant_name,
        location=location,
        family_size=family_size,
        income_status=income_status,
        case_type=_case_type_from_needs(needs),
        priority=priority,
        risk_score=risk_score,
        needs=needs,
        red_flags=red_flags,
        recommended_action=recommended_action,
        donor_summary=donor_summary,
        duplicate_warning=duplicate_warning,
    )
