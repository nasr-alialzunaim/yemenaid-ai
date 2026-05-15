from sqlalchemy.orm import Session

from backend.app.db.models import AidCase
from backend.app.schemas.cases import AidCaseResponse, CaseAnalysisResult
from backend.app.services.ai_service import analyze_case
from backend.app.services.duplicate_service import check_duplicates
from backend.app.services.json_utils import from_json_list, to_json_list


def _to_response(item: AidCase) -> AidCaseResponse:
    return AidCaseResponse(
        id=item.id,
        raw_text=item.raw_text,
        source=item.source,
        applicant_name=item.applicant_name,
        location=item.location,
        family_size=item.family_size,
        income_status=item.income_status,
        case_type=item.case_type,
        priority=item.priority,
        risk_score=item.risk_score,
        needs=from_json_list(item.needs_json),
        red_flags=from_json_list(item.red_flags_json),
        recommended_action=item.recommended_action,
        donor_summary=item.donor_summary,
        duplicate_warning=item.duplicate_warning,
        created_at_utc=item.created_at_utc,
    )


def create_case_analysis(db: Session, raw_text: str, source: str = "manual") -> AidCaseResponse:
    duplicate_result = check_duplicates(db, raw_text)
    duplicate_warning = ""

    if duplicate_result.possible_duplicate:
        duplicate_warning = (
            f"Possible duplicate detected. Highest similarity: "
            f"{duplicate_result.highest_similarity}%."
        )

    analysis: CaseAnalysisResult = analyze_case(raw_text, duplicate_warning=duplicate_warning)

    item = AidCase(
        raw_text=raw_text,
        source=source,
        applicant_name=analysis.applicant_name,
        location=analysis.location,
        family_size=analysis.family_size,
        income_status=analysis.income_status,
        case_type=analysis.case_type,
        priority=analysis.priority,
        risk_score=analysis.risk_score,
        needs_json=to_json_list(analysis.needs),
        red_flags_json=to_json_list(analysis.red_flags),
        recommended_action=analysis.recommended_action,
        donor_summary=analysis.donor_summary,
        duplicate_warning=analysis.duplicate_warning,
    )

    db.add(item)
    db.commit()
    db.refresh(item)

    return _to_response(item)


def list_cases(db: Session) -> list[AidCaseResponse]:
    items = db.query(AidCase).order_by(AidCase.created_at_utc.desc()).all()
    return [_to_response(item) for item in items]


def get_case(db: Session, case_id: int) -> AidCaseResponse | None:
    item = db.query(AidCase).filter(AidCase.id == case_id).first()
    return _to_response(item) if item else None


def delete_case(db: Session, case_id: int) -> bool:
    item = db.query(AidCase).filter(AidCase.id == case_id).first()
    if not item:
        return False
    db.delete(item)
    db.commit()
    return True
