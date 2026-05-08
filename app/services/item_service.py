from sqlalchemy.orm import Session

from app.repositories.item_repository import (
    create_item,
    get_items,
    update_item,
    delete_item,
)


def create_item_service(db: Session, item_data: dict):
    return create_item(db, item_data)


def get_items_service(db: Session):
    return get_items(db)


def update_item_service(db: Session, item_id: str, item_data: dict):
    return update_item(db, item_id, item_data)


def delete_item_service(db: Session, item_id: str):
    return delete_item(db, item_id)