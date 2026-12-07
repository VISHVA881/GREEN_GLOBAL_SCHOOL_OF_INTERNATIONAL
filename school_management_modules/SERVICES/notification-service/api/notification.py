from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from crud.base import CRUDBase
from dependencies.auth import require_roles
from dependencies.database import get_db
from models import Notification, NotificationRecipient
from schemas.notification import NotificationOut
from schemas.send import MyNotification, SendNotification
from services import rules

router = APIRouter(prefix="/notifications", tags=["Notifications"])
notification_crud = CRUDBase(Notification)


@router.post("", response_model=NotificationOut, status_code=201)
def send_notification(
    payload: SendNotification,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    rules.check_template(db, payload.template_id)
    data = payload.model_dump(exclude={"user_ids"}, exclude_none=True)
    notification = Notification(**data, created_by=user["id"])
    db.add(notification)
    db.flush()  # gives the notification its ID
    rules.add_recipients(db, notification, payload.user_ids, user)
    db.commit()
    db.refresh(notification)
    return notification


@router.get("/me", response_model=list[MyNotification])
def my_notifications(
    unread_only: bool = False,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles()),
):
    query = (
        select(Notification, NotificationRecipient)
        .join(NotificationRecipient, NotificationRecipient.notification_id == Notification.id)
        .where(NotificationRecipient.user_id == user["id"], Notification.channel == "in_app")
        .order_by(Notification.id.desc())
    )
    if unread_only:
        query = query.where(NotificationRecipient.read_at.is_(None))
    return [
        {"id": n.id, "title": n.title, "message": n.message,
         "sent_at": r.sent_at, "read_at": r.read_at}
        for n, r in db.execute(query).all()
    ]


@router.patch("/{item_id}/read", status_code=204)
def mark_read(item_id: int, db: Session = Depends(get_db), user: dict = Depends(require_roles())):
    recipient = db.scalar(select(NotificationRecipient).where(
        NotificationRecipient.notification_id == item_id,
        NotificationRecipient.user_id == user["id"],
    ))
    if recipient is None:
        raise HTTPException(404, "Notification not found")
    recipient.read_at = recipient.read_at or datetime.now()
    db.commit()


@router.get("", response_model=list[NotificationOut])
def list_notifications(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    return notification_crud.get_all(db, skip, limit)


@router.delete("/{item_id}", status_code=204)
def delete_notification(item_id: int, db: Session = Depends(get_db), user: dict = Depends(require_roles("admin"))):
    notification_crud.delete(db, notification_crud.get(db, item_id))
