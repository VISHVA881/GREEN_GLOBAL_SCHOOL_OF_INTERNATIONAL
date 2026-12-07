from datetime import datetime

from fastapi import HTTPException

from core import config
from models import NotificationRecipient, NotificationTemplate
from services.clients import check_exists


def add_recipients(db, notification, user_ids: list[int], user: dict):
    for user_id in set(user_ids):
        check_exists(config.AUTH_URL, "users", user_id, user)
        recipient = NotificationRecipient(notification_id=notification.id, user_id=user_id)
        if notification.channel == "in_app":
            recipient.delivery_status = "sent"
            recipient.sent_at = datetime.now()
        # email and sms stay "pending" until you connect a provider here
        db.add(recipient)


def check_template(db, template_id):
    if template_id and db.get(NotificationTemplate, template_id) is None:
        raise HTTPException(404, "NotificationTemplate not found")
