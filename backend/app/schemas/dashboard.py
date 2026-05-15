from pydantic import BaseModel


class DashboardSummary(BaseModel):
    total_cases: int
    critical_cases: int
    high_priority_cases: int
    average_risk_score: float
    top_locations: list[dict]
    top_needs: list[dict]
