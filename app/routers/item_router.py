from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.item_schema import ItemCreate, ItemUpdate
from app.services.item_service import (
    create_item_service,
    get_items_service,
    update_item_service,
    delete_item_service,
)


router = APIRouter(prefix="/items", tags=["Items"])


@router.post("/")
def create_item_endpoint(
    item: ItemCreate,
    db: Session = Depends(get_db),
):
    return create_item_service(db, item.model_dump())


@router.get("/")
def get_items_endpoint(
    db: Session = Depends(get_db),
):
    return get_items_service(db)


@router.put("/{item_id}")
def update_item_endpoint(
    item_id: str,
    item: ItemUpdate,
    db: Session = Depends(get_db),
):
    item_data = item.model_dump(exclude_unset=True)

    updated_item = update_item_service(db, item_id, item_data)

    if not updated_item:
        raise HTTPException(status_code=404, detail="Item not found")

    return updated_item


@router.delete("/{item_id}")
def delete_item_endpoint(
    item_id: str,
    db: Session = Depends(get_db),
):
    deleted_item = delete_item_service(db, item_id)

    if not deleted_item:
        raise HTTPException(status_code=404, detail="Item not found")

    return deleted_item