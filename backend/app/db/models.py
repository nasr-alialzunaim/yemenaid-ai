from datetime import datetime

from sqlalchemy import DateTime, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from backend.app.db.database import Base


class AidCase(Base):
    __tablename__ = "aid_cases"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    raw_text: Mapped[str] = mapped_column(Text, nullable=False)
    source: Mapped[str] = mapped_column(String(100), default="manual")

    applicant_name: Mapped[str] = mapped_column(String(255), default="")
    location: Mapped[str] = mapped_column(String(255), default="")
    family_size: Mapped[int] = mapped_column(Integer, default=0)
    income_status: Mapped[str] = mapped_column(String(255), default="")
    case_type: Mapped[str] = mapped_column(String(255), default="")
    priority: Mapped[str] = mapped_column(String(100), default="Medium")
    risk_score: Mapped[int] = mapped_column(Integer, default=0)

    needs_json: Mapped[str] = mapped_column(Text, default="[]")
    red_flags_json: Mapped[str] = mapped_column(Text, default="[]")
    recommended_action: Mapped[str] = mapped_column(Text, default="")
    donor_summary: Mapped[str] = mapped_column(Text, default="")
    duplicate_warning: Mapped[str] = mapped_column(Text, default="")

    created_at_utc: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
