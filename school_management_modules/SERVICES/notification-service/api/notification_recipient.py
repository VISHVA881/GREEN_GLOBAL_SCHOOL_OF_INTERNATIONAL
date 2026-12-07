from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from crud.base import CRUDBase
from dependencies.auth import require_roles
from dependencies.database import get_db
from models import notification_recipient as models
from schemas import notification_recipient as schemas

router = APIRouter(prefix="/notification-recipients", tags=["Notification Recipients"])
notification_recipient_crud = CRUDBase(models.NotificationRecipient)


@router.get("", response_model=list[schemas.NotificationRecipientOut])
def list_notification_recipients(
    notification_id: int | None = None,
    user_id: int | None = None,
    delivery_status: str | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    return notification_recipient_crud.get_all(db, skip, limit, {"notification_id": notification_id, "user_id": user_id, "delivery_status": delivery_status})


@router.get("/{item_id}", response_model=schemas.NotificationRecipientOut)
def get_notification_recipient(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    return notification_recipient_crud.get(db, item_id)
