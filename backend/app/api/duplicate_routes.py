from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.app.db.database import get_db
from backend.app.schemas.cases import DuplicateCheckRequest, DuplicateCheckResponse
from backend.app.services.duplicate_service import check_duplicates

router = APIRouter(prefix="/api/duplicates", tags=["Duplicates"])


@router.post("/check", response_model=DuplicateCheckResponse)
def check_duplicates_endpoint(payload: DuplicateCheckRequest, db: Session = Depends(get_db)):
    return check_duplicates(db, payload.raw_text)
