from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import get_db
from app.dependencies import get_current_user
from app.models.user import User
from app.models.lost_item import LostItem
from app.models.found_item import FoundItem
from app.models.claim import Claim

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


# -------------------------------
# Admin Check
# -------------------------------
def admin_required(current_user: User):

    if current_user.role != "Admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only Admin can access reports"
        )


# ------------------------------------
# Total Lost Items
# ------------------------------------
@router.get("/total-lost-items")
def total_lost_items(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    admin_required(current_user)

    total = db.query(func.count(LostItem.id)).scalar()

    return {
        "Total Lost Items": total
    }


# ------------------------------------
# Total Found Items
# ------------------------------------
@router.get("/total-found-items")
def total_found_items(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    admin_required(current_user)

    total = db.query(func.count(FoundItem.id)).scalar()

    return {
        "Total Found Items": total
    }


# ------------------------------------
# Successful Claims
# ------------------------------------
@router.get("/successful-claims")
def successful_claims(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    admin_required(current_user)

    total = db.query(func.count(Claim.id)).filter(
        Claim.status == "Approved"
    ).scalar()

    return {
        "Successful Claims": total
    }


# ------------------------------------
# Lost Item Status Report
# ------------------------------------
@router.get("/lost-item-status")
def lost_status_report(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    admin_required(current_user)

    result = (
        db.query(
            LostItem.status,
            func.count(LostItem.id)
        )
        .group_by(LostItem.status)
        .all()
    )

    return {
        status: count
        for status, count in result
    }


# ------------------------------------
# Found Item Status Report
# ------------------------------------
@router.get("/found-item-status")
def found_status_report(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    admin_required(current_user)

    result = (
        db.query(
            FoundItem.status,
            func.count(FoundItem.id)
        )
        .group_by(FoundItem.status)
        .all()
    )

    return {
        status: count
        for status, count in result
    }


# ------------------------------------
# Claim Status Report
# ------------------------------------
@router.get("/claim-status")
def claim_status_report(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    admin_required(current_user)

    result = (
        db.query(
            Claim.status,
            func.count(Claim.id)
        )
        .group_by(Claim.status)
        .all()
    )

    return {
        status: count
        for status, count in result
    }