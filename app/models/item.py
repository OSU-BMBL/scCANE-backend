"""
Item data models
"""
from typing import Optional
from pydantic import BaseModel, Field


class ItemBase(BaseModel):
    """Base item model"""
    name: str = Field(..., description="Item name", min_length=1, max_length=100)
    description: Optional[str] = Field(None, description="Item description", max_length=500)
    price: float = Field(..., description="Item price", gt=0)


class ItemCreate(ItemBase):
    """Item creation model"""
    pass


class ItemUpdate(BaseModel):
    """Item update model"""
    name: Optional[str] = Field(None, description="Item name", min_length=1, max_length=100)
    description: Optional[str] = Field(None, description="Item description", max_length=500)
    price: Optional[float] = Field(None, description="Item price", gt=0)


class Item(ItemBase):
    """Item response model"""
    id: int

    class Config:
        from_attributes = True

