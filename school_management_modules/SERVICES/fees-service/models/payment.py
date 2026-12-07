from datetime import datetime
from decimal import Decimal

from sqlalchemy import DateTime, Enum, FetchedValue, ForeignKey, Integer, Numeric, String, func
from sqlalchemy.orm import Mapped, mapped_column

from core.database import Base


class Payment(Base):
    __tablename__ = "payments"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    student_fee_id: Mapped[int] = mapped_column(Integer, ForeignKey("student_fees.id"))
    receipt_no: Mapped[str] = mapped_column(String(30))
    amount_paid: Mapped[Decimal] = mapped_column(Numeric(10,2))
    payment_date: Mapped[datetime] = mapped_column(DateTime, server_default=FetchedValue())
    payment_mode: Mapped[str] = mapped_column(Enum('cash', 'card', 'upi', 'bank_transfer', 'cheque'))
    transaction_ref: Mapped[str | None] = mapped_column(String(100), nullable=True)
    status: Mapped[str] = mapped_column(Enum('success', 'pending', 'failed', 'refunded'), server_default=FetchedValue())
    received_by: Mapped[int | None] = mapped_column(Integer, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
