from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.deps import get_db
from app.repositories.property_repository import PropertyRepository
from app.core.auth import get_current_user

router = APIRouter()

repo = PropertyRepository()


@router.get("/")
def list_properties(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    return repo.get_all(db, user["tenant_id"])


@router.get("/{id}")
def get_property(
    id: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    return repo.get_by_id(db, id, user["tenant_id"])


@router.post("/")
def create_property(
    data: dict,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    return repo.create(db, data, user["tenant_id"])


@router.put("/{id}")
def update_property(
    id: str,
    data: dict,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    return repo.update(db, id, data, user["tenant_id"])


@router.delete("/{id}")
def delete_property(
    id: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    return repo.delete(db, id, user["tenant_id"])