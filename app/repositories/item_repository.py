from bson import ObjectId
from pymongo import ReturnDocument

from app.db.mongodb import database


items_collection = database["items"]


def item_serializer(item) -> dict:
    return {
        "id": str(item["_id"]),
        "name": item["name"],
        "description": item.get("description"),
        "price": item["price"],
        "quantity": item["quantity"],
    }


def create_item(item_data: dict) -> dict:
    result = items_collection.insert_one(item_data)
    created_item = items_collection.find_one({"_id": result.inserted_id})
    return item_serializer(created_item)


def get_items() -> list:
    items = items_collection.find()
    return [item_serializer(item) for item in items]


def update_item(item_id: str, item_data: dict):
    if not ObjectId.is_valid(item_id):
        return None

    updated_item = items_collection.find_one_and_update(
        {"_id": ObjectId(item_id)},
        {"$set": item_data},
        return_document=ReturnDocument.AFTER,
    )

    if updated_item:
        return item_serializer(updated_item)

    return None


def delete_item(item_id: str) -> bool:
    if not ObjectId.is_valid(item_id):
        return False

    result = items_collection.delete_one({"_id": ObjectId(item_id)})
    return result.deleted_count == 1