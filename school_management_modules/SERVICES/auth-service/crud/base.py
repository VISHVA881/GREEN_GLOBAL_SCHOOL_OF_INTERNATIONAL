from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session


class CRUDBase:
    """Create, read, update and delete for one table."""

    def __init__(self, model):
        self.model = model

    def get(self, db: Session, item_id: int):
        item = db.get(self.model, item_id)
        if item is None:
            raise HTTPException(404, f"{self.model.__name__} not found")
        return item

    def get_all(self, db: Session, skip: int = 0, limit: int = 100, filters: dict | None = None):
        query = select(self.model)
        for column, value in (filters or {}).items():
            if value is not None:
                query = query.where(getattr(self.model, column) == value)
        query = query.order_by(self.model.id).offset(skip).limit(limit)
        return db.scalars(query).all()

    def create(self, db: Session, data: dict):
        item = self.model(**data)
        db.add(item)
        db.commit()
        db.refresh(item)
        return item

    def update(self, db: Session, item, data: dict):
        for key, value in data.items():
            setattr(item, key, value)
        db.commit()
        db.refresh(item)
        return item

    def delete(self, db: Session, item):
        db.delete(item)
        db.commit()
