from datetime import date, datetime

from sqlalchemy import Date, DateTime, Enum, FetchedValue, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column

from core.database import Base


class Teacher(Base):
    __tablename__ = "teachers"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int | None] = mapped_column(Integer, nullable=True)
    employee_no: Mapped[str] = mapped_column(String(20))
    first_name: Mapped[str] = mapped_column(String(50))
    last_name: Mapped[str] = mapped_column(String(50))
    date_of_birth: Mapped[date | None] = mapped_column(Date, nullable=True)
    gender: Mapped[str | None] = mapped_column(Enum('male', 'female', 'other'), nullable=True)
    email: Mapped[str] = mapped_column(String(100))
    phone: Mapped[str] = mapped_column(String(15))
    address: Mapped[str | None] = mapped_column(String(255), nullable=True)
    photo_url: Mapped[str | None] = mapped_column(String(255), nullable=True)
    specialization: Mapped[str | None] = mapped_column(String(100), nullable=True)
    experience_years: Mapped[int] = mapped_column(Integer, server_default=FetchedValue())
    joining_date: Mapped[date] = mapped_column(Date)
    status: Mapped[str] = mapped_column(Enum('active', 'inactive', 'resigned'), server_default=FetchedValue())
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
