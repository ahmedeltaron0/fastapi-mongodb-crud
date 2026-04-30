from typing import Optional
from pydantic import BaseModel, Field

class ItemCreate(BaseModel):

    name: str = Field(..., min_length=2)

    description: Optional[str] = None

    price: float = Field(..., gt=0)

    quantity: int = Field(..., ge=0)

class ItemUpdate(BaseModel):

    name: Optional[str] = Field(None, min_length=2)

    description: Optional[str] = None

    price: Optional[float] = Field(None, gt=0)

    quantity: Optional[int] = Field(None, ge=0)