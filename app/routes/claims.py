from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.models.user import User
from app.schemas.claim import ClaimCreate, ClaimResponse
from app.services.claim_service import ClaimService

router = APIRouter(
    prefix="/claims",
    tags=["Claims"]
)


# ------------------------------------
# Create Claim
# ------------------------------------
@router.post("/{found_item_id}", response_model=ClaimResponse)
def create_claim(
    found_item_id: int,
    request: ClaimCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return ClaimService.create_claim(
        db=db,
        found_item_id=found_item_id,
        user_id=current_user.id,
        reason=request.reason
    )


# ------------------------------------
# Get All Claims
# ------------------------------------
@router.get("/", response_model=list[ClaimResponse])
def get_all_claims(
    status: str = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return ClaimService.get_claims(
        db=db,
        status=status
    )


# ------------------------------------
# Approve Claim
# ------------------------------------
@router.put("/{claim_id}/approve",
            response_model=ClaimResponse)
def approve_claim(
    claim_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    if current_user.role != "Admin":
        return {
            "message": "Only Admin can approve claims"
        }

    return ClaimService.approve_claim(
        db=db,
        claim_id=claim_id
    )


# ------------------------------------
# Reject Claim
# ------------------------------------
@router.put("/{claim_id}/reject",
            response_model=ClaimResponse)
def reject_claim(
    claim_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    if current_user.role != "Admin":
        return {
            "message": "Only Admin can reject claims"
        }

    return ClaimService.reject_claim(
        db=db,
        claim_id=claim_id
    )