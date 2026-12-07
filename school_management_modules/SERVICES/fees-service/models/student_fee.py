from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import Date, DateTime, Enum, FetchedValue, ForeignKey, Integer, Numeric, func
from sqlalchemy.orm import Mapped, mapped_column

from core.database import Base


class StudentFee(Base):
    __tablename__ = "student_fees"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    student_id: Mapped[int] = mapped_column(Integer)
    fee_structure_id: Mapped[int] = mapped_column(Integer, ForeignKey("fee_structures.id"))
    amount_due: Mapped[Decimal] = mapped_column(Numeric(10,2))
    discount: Mapped[Decimal] = mapped_column(Numeric(10,2), server_default=FetchedValue())
    fine: Mapped[Decimal] = mapped_column(Numeric(10,2), server_default=FetchedValue())
    due_date: Mapped[date] = mapped_column(Date)
    status: Mapped[str] = mapped_column(Enum('pending', 'partial', 'paid', 'overdue'), server_default=FetchedValue())
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
