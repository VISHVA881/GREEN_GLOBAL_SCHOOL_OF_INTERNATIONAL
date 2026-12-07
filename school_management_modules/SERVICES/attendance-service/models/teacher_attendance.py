from datetime import date, datetime, time

from sqlalchemy import Date, DateTime, Enum, Integer, String, Time, func
from sqlalchemy.orm import Mapped, mapped_column

from core.database import Base


class TeacherAttendance(Base):
    __tablename__ = "teacher_attendence"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    teacher_id: Mapped[int] = mapped_column(Integer)
    attendance_date: Mapped[date] = mapped_column(Date)
    status: Mapped[str] = mapped_column(Enum('present', 'absent', 'late', 'leave'))
    check_in: Mapped[time | None] = mapped_column(Time, nullable=True)
    check_out: Mapped[time | None] = mapped_column(Time, nullable=True)
    remarks: Mapped[str | None] = mapped_column(String(255), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
