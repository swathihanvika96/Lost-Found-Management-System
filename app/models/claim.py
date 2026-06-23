from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class Claim(Base):
    __tablename__ = "claims"

    id = Column(Integer, primary_key=True, index=True)

    found_item_id = Column(
        Integer,
        ForeignKey("found_items.id")
    )

    user_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    reason = Column(String(500))

    status = Column(
        String(30),
        default="Pending"
    )

    user = relationship(
        "User",
        back_populates="claims"
    )

    found_item = relationship(
        "FoundItem",
        back_populates="claims"
    )