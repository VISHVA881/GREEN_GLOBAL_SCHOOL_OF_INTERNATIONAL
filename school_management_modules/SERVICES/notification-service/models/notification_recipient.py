from datetime import datetime

from sqlalchemy import DateTime, Enum, FetchedValue, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column

from core.database import Base


class NotificationRecipient(Base):
    __tablename__ = "notification_receptants"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    notification_id: Mapped[int] = mapped_column(Integer, ForeignKey("notifications.id"))
    user_id: Mapped[int] = mapped_column(Integer)
    delivery_status: Mapped[str] = mapped_column(Enum('pending', 'sent', 'failed'), server_default=FetchedValue())
    sent_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    read_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    error_message: Mapped[str | None] = mapped_column(String(255), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
