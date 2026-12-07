from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from crud.base import CRUDBase
from dependencies.auth import require_roles
from dependencies.database import get_db
from models import notification_template as models
from schemas import notification_template as schemas

router = APIRouter(prefix="/notification-templates", tags=["Notification Templates"])
notification_template_crud = CRUDBase(models.NotificationTemplate)


@router.post("", response_model=schemas.NotificationTemplateOut, status_code=201)
def create_notification_template(
    payload: schemas.NotificationTemplateCreate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    data = payload.model_dump(exclude_none=True)
    return notification_template_crud.create(db, data)


@router.get("", response_model=list[schemas.NotificationTemplateOut])
def list_notification_templates(
    channel: str | None = None,
    name: str | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    return notification_template_crud.get_all(db, skip, limit, {"channel": channel, "name": name})


@router.get("/{item_id}", response_model=schemas.NotificationTemplateOut)
def get_notification_template(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    return notification_template_crud.get(db, item_id)


@router.patch("/{item_id}", response_model=schemas.NotificationTemplateOut)
def update_notification_template(
    item_id: int,
    payload: schemas.NotificationTemplateUpdate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    item = notification_template_crud.get(db, item_id)
    data = payload.model_dump(exclude_unset=True, exclude={"not_null"})
    return notification_template_crud.update(db, item, data)


@router.delete("/{item_id}", status_code=204)
def delete_notification_template(
    item_id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    notification_template_crud.delete(db, notification_template_crud.get(db, item_id))
