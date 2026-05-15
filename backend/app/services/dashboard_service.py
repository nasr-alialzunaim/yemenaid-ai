from collections import Counter

from sqlalchemy.orm import Session

from backend.app.db.models import AidCase
from backend.app.schemas.dashboard import DashboardSummary
from backend.app.services.json_utils import from_json_list


def get_dashboard_summary(db: Session) -> DashboardSummary:
    cases = db.query(AidCase).all()

    total = len(cases)
    critical = sum(1 for item in cases if item.priority == "Critical")
    high = sum(1 for item in cases if item.priority == "High")

    average = round(sum(item.risk_score for item in cases) / total, 2) if total else 0.0

    location_counter = Counter(item.location or "Unknown" for item in cases)
    need_counter: Counter[str] = Counter()

    for item in cases:
        need_counter.update(from_json_list(item.needs_json))

    return DashboardSummary(
        total_cases=total,
        critical_cases=critical,
        high_priority_cases=high,
        average_risk_score=average,
        top_locations=[
            {"location": location, "count": count}
            for location, count in location_counter.most_common(10)
        ],
        top_needs=[
            {"need": need, "count": count}
            for need, count in need_counter.most_common(10)
        ],
    )
