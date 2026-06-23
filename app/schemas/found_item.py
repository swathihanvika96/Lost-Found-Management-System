from pydantic import BaseModel
from datetime import date
from typing import Optional


class FoundItemCreate(BaseModel):
    item_name: str
    category: str
    description: Optional[str] = None
    found_date: date
    found_location: str
    image_url: Optional[str] = None


class FoundItemUpdate(BaseModel):
    item_name: Optional[str] = None
    category: Optional[str] = None
    description: Optional[str] = None
    found_date: Optional[date] = None
    found_location: Optional[str] = None
    image_url: Optional[str] = None
    status: Optional[str] = None


class FoundItemResponse(BaseModel):
    id: int
    user_id: int
    item_name: str
    category: str
    description: Optional[str]
    found_date: date
    found_location: str
    image_url: Optional[str]
    status: str

    class Config:
        from_attributes = True