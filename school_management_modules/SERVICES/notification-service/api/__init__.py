from fastapi import APIRouter

from api import notification_template, notification, notification_recipient

router = APIRouter()
router.include_router(notification_template.router)
router.include_router(notification.router)
router.include_router(notification_recipient.router)
