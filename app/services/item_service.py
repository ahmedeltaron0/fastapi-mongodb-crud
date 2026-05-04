from app.models.item_model import Item
from app.repositories.item_repository import *
from typing import Optional,Field

def create_item_service(item:Item):
    data = {
        "name":item.name,
        "price":item.price,
        "quantity":item.quantity,
        "description":Optional[item.description]

    }
    return create_item(data)

def get_items_service():
    return get_items()

def update_item_service(item_id:str,item:Item):
    return update_item(item_id,item)

def delete_item_service(item_id:str):
    return delete_item(item_id)

    

