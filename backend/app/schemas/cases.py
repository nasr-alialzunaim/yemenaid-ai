from datetime import datetime

from pydantic import BaseModel, Field


class CaseAnalyzeRequest(BaseModel):
    raw_text: str = Field(..., min_length=10)
    source: str = "manual"


class CaseAnalysisResult(BaseModel):
    applicant_name: str = ""
    location: str = ""
    family_size: int = 0
    income_status: str = ""
    case_type: str = ""
    priority: str = "Medium"
    risk_score: int = 0
    needs: list[str] = []
    red_flags: list[str] = []
    recommended_action: str = ""
    donor_summary: str = ""
    duplicate_warning: str = ""


class AidCaseResponse(CaseAnalysisResult):
    id: int
    raw_text: str
    source: str
    created_at_utc: datetime

    model_config = {
        "from_attributes": True
    }


class DuplicateCheckRequest(BaseModel):
    raw_text: str = Field(..., min_length=10)


class DuplicateCandidate(BaseModel):
    case_id: int
    similarity: float
    applicant_name: str = ""
    location: str = ""
    donor_summary: str = ""


class DuplicateCheckResponse(BaseModel):
    possible_duplicate: bool
    highest_similarity: float
    candidates: list[DuplicateCandidate]
