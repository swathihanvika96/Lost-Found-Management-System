from sqlalchemy.orm import Session

from app.models.lost_item import LostItem
from app.models.found_item import FoundItem


class MatchService:

    @staticmethod
    def get_matches(db: Session):

        matches = []

        lost_items = db.query(LostItem).filter(
            LostItem.status == "Open"
        ).all()

        found_items = db.query(FoundItem).filter(
            FoundItem.status == "Available"
        ).all()

        for lost in lost_items:

            for found in found_items:

                # Compare item name
                name_match = (
                    lost.item_name.lower()
                    == found.item_name.lower()
                )

                # Compare category
                category_match = (
                    lost.category.lower()
                    == found.category.lower()
                )

                # Compare location
                location_match = (
                    lost.lost_location.lower()
                    == found.found_location.lower()
                )

                if (
                    name_match
                    and category_match
                    and location_match
                ):

                    matches.append(
                        {
                            "lost_item_id": lost.id,
                            "found_item_id": found.id,
                            "item_name": lost.item_name,
                            "category": lost.category,
                            "location": lost.lost_location,
                            "status": "Matched"
                        }
                    )

        return matches