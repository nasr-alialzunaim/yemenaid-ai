from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from backend.app.db.database import Base
from backend.app.db.models import AidCase
from backend.app.services.duplicate_service import check_duplicates


def test_duplicate_detection_finds_similar_case():
    engine = create_engine("sqlite:///:memory:", connect_args={"check_same_thread": False})
    TestingSession = sessionmaker(bind=engine)
    Base.metadata.create_all(bind=engine)

    db = TestingSession()
    db.add(
        AidCase(
            raw_text="أسرة نازحة في تعز مكونة من 7 أفراد لا يوجد دخل وتحتاج غذاء ودواء",
            applicant_name="",
            location="تعز",
            family_size=7,
            priority="High",
            risk_score=75,
        )
    )
    db.commit()

    result = check_duplicates(
        db,
        "أسرة نازحة بتعز عدد أفرادها 7 ولا يوجد دخل وتحتاج دواء وغذاء",
        threshold=60,
    )

    assert result.possible_duplicate is True
    assert result.highest_similarity >= 60
