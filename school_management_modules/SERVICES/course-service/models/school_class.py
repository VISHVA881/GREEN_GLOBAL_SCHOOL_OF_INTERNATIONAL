from datetime import datetime

from sqlalchemy import DateTime, FetchedValue, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column

from core.database import Base


class SchoolClass(Base):
    __tablename__ = "classes"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    class_name: Mapped[str] = mapped_column(String(20))
    section: Mapped[str] = mapped_column(String(5))
    academic_year: Mapped[str] = mapped_column(String(9))
    class_teacher_id: Mapped[int | None] = mapped_column(Integer, nullable=True)
    room_no: Mapped[str | None] = mapped_column(String(10), nullable=True)
    capacity: Mapped[int] = mapped_column(Integer, server_default=FetchedValue())
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
