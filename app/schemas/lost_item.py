from pydantic import BaseModel
from datetime import date
from typing import Optional


class LostItemCreate(BaseModel):
    item_name: str
    category: str
    description: Optional[str] = None
    lost_date: date
    lost_location: str
    image_url: Optional[str] = None


class LostItemUpdate(BaseModel):
    item_name: Optional[str] = None
    category: Optional[str] = None
    description: Optional[str] = None
    lost_date: Optional[date] = None
    lost_location: Optional[str] = None
    image_url: Optional[str] = None
    status: Optional[str] = None


class LostItemResponse(BaseModel):
    id: int
    user_id: int
    item_name: str
    category: str
    description: Optional[str]
    lost_date: date
    lost_location: str
    image_url: Optional[str]
    status: str

    class Config:
        from_attributes = True