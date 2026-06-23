from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.models.lost_item import LostItem
from app.models.user import User
from app.schemas.lost_item import (
    LostItemCreate,
    LostItemUpdate,
    LostItemResponse,
)

router = APIRouter(
    prefix="/lost-items",
    tags=["Lost Items"]
)


# ---------------------------------
# Create Lost Item
# ---------------------------------
@router.post("/", response_model=LostItemResponse)
def create_lost_item(
    request: LostItemCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    lost_item = LostItem(
        user_id=current_user.id,
        item_name=request.item_name,
        category=request.category,
        description=request.description,
        lost_date=request.lost_date,
        lost_location=request.lost_location,
        image_url=request.image_url,
        status="Open"
    )

    db.add(lost_item)
    db.commit()
    db.refresh(lost_item)

    return lost_item


# ---------------------------------
# Get All Lost Items
# Optional Filters
# ---------------------------------
@router.get("/", response_model=list[LostItemResponse])
def get_all_lost_items(
    category: str = Query(None),
    status_filter: str = Query(None, alias="status"),
    db: Session = Depends(get_db)
):

    query = db.query(LostItem)

    if category:
        query = query.filter(LostItem.category == category)

    if status_filter:
        query = query.filter(LostItem.status == status_filter)

    return query.all()


# ---------------------------------
# Get Lost Item By ID
# ---------------------------------
@router.get("/{item_id}", response_model=LostItemResponse)
def get_lost_item(
    item_id: int,
    db: Session = Depends(get_db)
):

    item = db.query(LostItem).filter(
        LostItem.id == item_id
    ).first()

    if not item:
        raise HTTPException(
            status_code=404,
            detail="Lost item not found"
        )

    return item


# ---------------------------------
# Update Lost Item
# ---------------------------------
@router.put("/{item_id}", response_model=LostItemResponse)
def update_lost_item(
    item_id: int,
    request: LostItemUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    item = db.query(LostItem).filter(
        LostItem.id == item_id
    ).first()

    if not item:
        raise HTTPException(
            status_code=404,
            detail="Lost item not found"
        )

    # Only owner or admin can update
    if (
        item.user_id != current_user.id
        and current_user.role != "Admin"
    ):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this item"
        )

    update_data = request.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(item, key, value)

    db.commit()
    db.refresh(item)

    return item


# ---------------------------------
# Delete Lost Item
# ---------------------------------
@router.delete("/{item_id}")
def delete_lost_item(
    item_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    item = db.query(LostItem).filter(
        LostItem.id == item_id
    ).first()

    if not item:
        raise HTTPException(
            status_code=404,
            detail="Lost item not found"
        )

    # Only owner or admin can delete
    if (
        item.user_id != current_user.id
        and current_user.role != "Admin"
    ):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this item"
        )

    db.delete(item)
    db.commit()

    return {
        "message": "Lost item deleted successfully"
    }