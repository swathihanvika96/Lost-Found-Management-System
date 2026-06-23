from pydantic import BaseModel


class ClaimCreate(BaseModel):
    reason: str


class ClaimResponse(BaseModel):
    id: int
    found_item_id: int
    user_id: int
    reason: str
    status: str

    class Config:
        from_attributes = True