from sqlalchemy.orm import Session

from app.models.item_model import Item


def create_item(db: Session, item_data: dict):
    db_item = Item(**item_data)

    db.add(db_item)
    db.commit()
    db.refresh(db_item)

    return db_item


def get_items(db: Session):
    return db.query(Item).all()


def update_item(db: Session, item_id: str, item_data: dict):
    item = db.query(Item).filter(Item.id == item_id).first()

    if not item:
        return None

    for key, value in item_data.items():
        setattr(item, key, value)

    db.commit()
    db.refresh(item)

    return item


def delete_item(db: Session, item_id: str):
    item = db.query(Item).filter(Item.id == item_id).first()

    if not item:
        return None

    db.delete(item)
    db.commit()

    return {"message": "Item deleted successfully"}