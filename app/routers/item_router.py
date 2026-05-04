from fastapi import APIRouter, HTTPException

from app.schemas.item_schema import ItemCreate, ItemUpdate
from app.services.item_service import (
    create_item_service,
    get_items_service,
    update_item_service,
    delete_item_service,
)


router = APIRouter(prefix="/items", tags=["Items"])


@router.post("/")
def create_item_endpoint(item: ItemCreate):
    return create_item_service(item)


@router.get("/")
def get_items_endpoint():
    return get_items_service()


@router.put("/{item_id}")
def update_item_endpoint(item_id: str, item: ItemUpdate):
    item_data = item.model_dump(exclude_unset=True)
    updated_item = update_item_service(item_id, item_data)

    if not updated_item:
        raise HTTPException(status_code=404, detail="Item not found")

    return updated_item


@router.delete("/{item_id}")
def delete_item_endpoint(item_id: str):
    deleted = delete_item_service(item_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Item not found")

    return {"message": "Item deleted successfully"}