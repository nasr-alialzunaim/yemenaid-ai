from rapidfuzz import fuzz
from sqlalchemy.orm import Session

from backend.app.db.models import AidCase
from backend.app.schemas.cases import DuplicateCandidate, DuplicateCheckResponse


def check_duplicates(db: Session, raw_text: str, threshold: float = 82.0) -> DuplicateCheckResponse:
    cases = db.query(AidCase).order_by(AidCase.created_at_utc.desc()).limit(200).all()

    candidates: list[DuplicateCandidate] = []
    highest = 0.0

    for item in cases:
        similarity = float(fuzz.token_set_ratio(raw_text, item.raw_text))
        highest = max(highest, similarity)

        if similarity >= threshold:
            candidates.append(
                DuplicateCandidate(
                    case_id=item.id,
                    similarity=round(similarity, 2),
                    applicant_name=item.applicant_name,
                    location=item.location,
                    donor_summary=item.donor_summary,
                )
            )

    candidates.sort(key=lambda x: x.similarity, reverse=True)

    return DuplicateCheckResponse(
        possible_duplicate=len(candidates) > 0,
        highest_similarity=round(highest, 2),
        candidates=candidates[:5],
    )
