from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.models.found_item import FoundItem
from app.models.user import User
from app.schemas.found_item import (
    FoundItemCreate,
    FoundItemResponse,
)

router = APIRouter(
    prefix="/found-items",
    tags=["Found Items"]
)


# -----------------------------------
# Create Found Item
# -----------------------------------
@router.post("/", response_model=FoundItemResponse)
def create_found_item(
    request: FoundItemCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    found_item = FoundItem(
        user_id=current_user.id,
        item_name=request.item_name,
        category=request.category,
        description=request.description,
        found_date=request.found_date,
        found_location=request.found_location,
        image_url=request.image_url,
        status="Available"
    )

    db.add(found_item)
    db.commit()
    db.refresh(found_item)

    return found_item


# -----------------------------------
# Get All Found Items
# Optional Filters
# -----------------------------------
@router.get("/", response_model=list[FoundItemResponse])
def get_all_found_items(
    category: str = Query(None),
    status_filter: str = Query(None, alias="status"),
    db: Session = Depends(get_db)
):

    query = db.query(FoundItem)

    if category:
        query = query.filter(
            FoundItem.category == category
        )

    if status_filter:
        query = query.filter(
            FoundItem.status == status_filter
        )

    return query.all()


# -----------------------------------
# Get Found Item By ID
# -----------------------------------
@router.get("/{item_id}", response_model=FoundItemResponse)
def get_found_item(
    item_id: int,
    db: Session = Depends(get_db)
):

    item = db.query(FoundItem).filter(
        FoundItem.id == item_id
    ).first()

    if not item:
        raise HTTPException(
            status_code=404,
            detail="Found item not found"
        )

    return item


# -----------------------------------
# Update Found Item
# -----------------------------------
@router.put("/{item_id}", response_model=FoundItemResponse)
def update_found_item(
    item_id: int,
    request: FoundItemCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    item = db.query(FoundItem).filter(
        FoundItem.id == item_id
    ).first()

    if not item:
        raise HTTPException(
            status_code=404,
            detail="Found item not found"
        )

    # Only owner or admin can update
    if (
        item.user_id != current_user.id
        and current_user.role != "Admin"
    ):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized"
        )

    item.item_name = request.item_name
    item.category = request.category
    item.description = request.description
    item.found_date = request.found_date
    item.found_location = request.found_location
    item.image_url = request.image_url

    db.commit()
    db.refresh(item)

    return item


# -----------------------------------
# Delete Found Item
# -----------------------------------
@router.delete("/{item_id}")
def delete_found_item(
    item_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    item = db.query(FoundItem).filter(
        FoundItem.id == item_id
    ).first()

    if not item:
        raise HTTPException(
            status_code=404,
            detail="Found item not found"
        )

    # Only owner or admin can delete
    if (
        item.user_id != current_user.id
        and current_user.role != "Admin"
    ):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized"
        )

    db.delete(item)
    db.commit()

    return {
        "message": "Found item deleted successfully"
    }