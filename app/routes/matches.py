from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.services.match_service import MatchService

router = APIRouter(
    prefix="/matches",
    tags=["Matching System"]
)


@router.get("/")
def get_matches(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return MatchService.get_matches(db)