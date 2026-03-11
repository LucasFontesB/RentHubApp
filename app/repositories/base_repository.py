from typing import TypeVar, Generic, Type
from sqlalchemy.orm import Session

T = TypeVar("T")


class BaseRepository(Generic[T]):

    def __init__(self, model: Type[T]):
        self.model = model

    def get_all(self, db: Session):

        return db.query(self.model).all()

    def get_by_id(self, db: Session, id):

        return db.query(self.model).filter(self.model.id == id).first()

    def create(self, db: Session, data: dict):

        obj = self.model(**data)

        db.add(obj)
        db.commit()
        db.refresh(obj)

        return obj

    def update(self, db: Session, id, data: dict):

        obj = self.get_by_id(db, id)

        if not obj:
            return None

        for key, value in data.items():
            setattr(obj, key, value)

        db.commit()
        db.refresh(obj)

        return obj

    def delete(self, db: Session, id):

        obj = self.get_by_id(db, id)

        if not obj:
            return None

        db.delete(obj)
        db.commit()

        return True