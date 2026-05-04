from datetime import datetime
from typing import Optional

class Item():
    def __init__(
        self,
        id:str,
        name:str,
        price:float,
        quantity:int,
        description:str,
        created_at:datetime,
        updated_at:datetime
    ):
        self.id = id
        self.name = name
        self.price = price
        self.quantity = quantity
        self.description = description
        self.created_at = created_at
        self.updated_at = updated_at
