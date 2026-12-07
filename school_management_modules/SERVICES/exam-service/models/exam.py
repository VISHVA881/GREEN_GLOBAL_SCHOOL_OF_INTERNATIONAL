from datetime import date, datetime

from sqlalchemy import Date, DateTime, Enum, FetchedValue, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column

from core.database import Base


class Exam(Base):
    __tablename__ = "exams"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    exam_name: Mapped[str] = mapped_column(String(100))
    exam_type: Mapped[str] = mapped_column(String(30))
    academic_year: Mapped[str] = mapped_column(String(9))
    start_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    end_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    status: Mapped[str] = mapped_column(Enum('scheduled', 'ongoing', 'completed', 'published'), server_default=FetchedValue())
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
