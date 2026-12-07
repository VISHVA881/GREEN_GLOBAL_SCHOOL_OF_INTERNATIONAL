from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from crud.base import CRUDBase
from dependencies.auth import require_roles
from dependencies.database import get_db
from models import leave_request as models
from schemas import leave_request as schemas
from services import rules

router = APIRouter(prefix="/leave-requests", tags=["Leave Requests"])
leave_crud = CRUDBase(models.LeaveRequest)


@router.post("", response_model=schemas.LeaveRequestOut, status_code=201)
def apply_leave(
    payload: schemas.LeaveRequestCreate,
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles()),
):
    data = payload.model_dump()
    rules.new_leave(db, data, user)
    return leave_crud.create(db, data)


@router.get("", response_model=list[schemas.LeaveRequestOut])
def list_leaves(
    status: str | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles()),
):
    # Admin sees everything; others see only their own requests
    owner = None if user["role"] == "admin" else user["id"]
    return leave_crud.get_all(db, skip, limit, {"status": status, "user_id": owner})


@router.patch("/{item_id}/decision", response_model=schemas.LeaveRequestOut)
def decide(
    item_id: int,
    status: Literal["approved", "rejected"],
    db: Session = Depends(get_db),
    user: dict = Depends(require_roles("admin")),
):
    item = leave_crud.get(db, item_id)
    return leave_crud.update(db, item, rules.decide_leave(item, status, user))


@router.delete("/{item_id}", status_code=204)
def cancel_leave(item_id: int, db: Session = Depends(get_db), user: dict = Depends(require_roles())):
    item = leave_crud.get(db, item_id)
    if item.user_id != user["id"]:
        raise HTTPException(404, "LeaveRequest not found")
    if item.status != "pending":
        raise HTTPException(400, "Only pending requests can be cancelled")
    leave_crud.delete(db, item)
