from datetime import datetime
from decimal import Decimal

from sqlalchemy import DateTime, Integer, Numeric, String, func
from sqlalchemy.orm import Mapped, mapped_column

from core.database import Base


class GradeScale(Base):
    __tablename__ = "grade_scales"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    grade: Mapped[str] = mapped_column(String(5))
    min_percentage: Mapped[Decimal] = mapped_column(Numeric(5,2))
    max_percentage: Mapped[Decimal] = mapped_column(Numeric(5,2))
    grade_point: Mapped[Decimal | None] = mapped_column(Numeric(4,2), nullable=True)
    remarks: Mapped[str | None] = mapped_column(String(100), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
