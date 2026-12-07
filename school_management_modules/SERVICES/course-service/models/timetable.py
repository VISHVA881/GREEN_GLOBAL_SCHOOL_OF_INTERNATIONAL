from datetime import datetime, time

from sqlalchemy import DateTime, Enum, ForeignKey, Integer, Time, func
from sqlalchemy.orm import Mapped, mapped_column

from core.database import Base


class Timetable(Base):
    __tablename__ = "timetables"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    class_subject_id: Mapped[int] = mapped_column(Integer, ForeignKey("class_subjects.id"))
    day_of_week: Mapped[str] = mapped_column(Enum('monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday'))
    period_no: Mapped[int] = mapped_column(Integer)
    start_time: Mapped[time] = mapped_column(Time)
    end_time: Mapped[time] = mapped_column(Time)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
