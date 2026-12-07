from datetime import datetime
from decimal import Decimal

from sqlalchemy import Boolean, DateTime, FetchedValue, ForeignKey, Integer, Numeric, String, func
from sqlalchemy.orm import Mapped, mapped_column

from core.database import Base


class Mark(Base):
    __tablename__ = "marks"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    exam_schedule_id: Mapped[int] = mapped_column(Integer, ForeignKey("exam_schedules.id"))
    student_id: Mapped[int] = mapped_column(Integer)
    marks_obtained: Mapped[Decimal | None] = mapped_column(Numeric(5,2), nullable=True)
    is_absent: Mapped[bool] = mapped_column(Boolean, server_default=FetchedValue())
    remarks: Mapped[str | None] = mapped_column(String(255), nullable=True)
    entered_by: Mapped[int] = mapped_column(Integer)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
