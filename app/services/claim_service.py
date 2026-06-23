from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.claim import Claim
from app.models.found_item import FoundItem
from app.models.lost_item import LostItem


class ClaimService:

    # ----------------------------
    # Create Claim
    # ----------------------------
    @staticmethod
    def create_claim(
        db: Session,
        found_item_id: int,
        user_id: int,
        reason: str
    ):

        # Check whether the found item exists
        found_item = db.query(FoundItem).filter(
            FoundItem.id == found_item_id
        ).first()

        if not found_item:
            raise HTTPException(
                status_code=404,
                detail="Found item not found"
            )

        # Cannot claim an already claimed item
        if found_item.status == "Claimed":
            raise HTTPException(
                status_code=400,
                detail="Item has already been claimed"
            )

        # Prevent duplicate claim by same user
        existing_claim = db.query(Claim).filter(
            Claim.found_item_id == found_item_id,
            Claim.user_id == user_id
        ).first()

        if existing_claim:
            raise HTTPException(
                status_code=400,
                detail="You have already submitted a claim"
            )

        claim = Claim(
            found_item_id=found_item_id,
            user_id=user_id,
            reason=reason,
            status="Pending"
        )

        db.add(claim)
        db.commit()
        db.refresh(claim)

        return claim

    # ----------------------------
    # Approve Claim
    # ----------------------------
    @staticmethod
    def approve_claim(
        db: Session,
        claim_id: int
    ):

        claim = db.query(Claim).filter(
            Claim.id == claim_id
        ).first()

        if not claim:
            raise HTTPException(
                status_code=404,
                detail="Claim not found"
            )

        if claim.status == "Approved":
            raise HTTPException(
                status_code=400,
                detail="Claim already approved"
            )

        # Only one approved claim per item
        approved_claim = db.query(Claim).filter(
            Claim.found_item_id == claim.found_item_id,
            Claim.status == "Approved"
        ).first()

        if approved_claim:
            raise HTTPException(
                status_code=400,
                detail="Another claim has already been approved"
            )

        claim.status = "Approved"

        # Update Found Item
        found_item = db.query(FoundItem).filter(
            FoundItem.id == claim.found_item_id
        ).first()

        if found_item:
            found_item.status = "Claimed"

            # Close matching lost item
            lost_item = db.query(LostItem).filter(
                LostItem.item_name == found_item.item_name,
                LostItem.category == found_item.category
            ).first()

            if lost_item:
                lost_item.status = "Closed"

        # Reject all remaining pending claims
        other_claims = db.query(Claim).filter(
            Claim.found_item_id == claim.found_item_id,
            Claim.id != claim.id
        ).all()

        for other in other_claims:
            if other.status == "Pending":
                other.status = "Rejected"

        db.commit()
        db.refresh(claim)

        return claim

    # ----------------------------
    # Reject Claim
    # ----------------------------
    @staticmethod
    def reject_claim(
        db: Session,
        claim_id: int
    ):

        claim = db.query(Claim).filter(
            Claim.id == claim_id
        ).first()

        if not claim:
            raise HTTPException(
                status_code=404,
                detail="Claim not found"
            )

        if claim.status == "Approved":
            raise HTTPException(
                status_code=400,
                detail="Approved claim cannot be rejected"
            )

        claim.status = "Rejected"

        db.commit()
        db.refresh(claim)

        return claim

    # ----------------------------
    # Get All Claims
    # ----------------------------
    @staticmethod
    def get_claims(
        db: Session,
        status: str = None
    ):

        query = db.query(Claim)

        if status:
            query = query.filter(
                Claim.status == status
            )

        return query.all()