from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.db.database import get_db
from backend.app.schemas.cases import AidCaseResponse, CaseAnalyzeRequest
from backend.app.services.case_service import create_case_analysis, delete_case, get_case, list_cases

router = APIRouter(prefix="/api/cases", tags=["Cases"])


@router.post("/analyze", response_model=AidCaseResponse)
def analyze_case_endpoint(payload: CaseAnalyzeRequest, db: Session = Depends(get_db)):
    return create_case_analysis(db, raw_text=payload.raw_text, source=payload.source)


@router.get("", response_model=list[AidCaseResponse])
def list_cases_endpoint(db: Session = Depends(get_db)):
    return list_cases(db)


@router.get("/{case_id}", response_model=AidCaseResponse)
def get_case_endpoint(case_id: int, db: Session = Depends(get_db)):
    item = get_case(db, case_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Case was not found.")
    return item


@router.delete("/{case_id}")
def delete_case_endpoint(case_id: int, db: Session = Depends(get_db)):
    deleted = delete_case(db, case_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Case was not found.")
    return {"deleted": True}
