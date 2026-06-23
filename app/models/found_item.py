from sqlalchemy import Column, Integer, String, ForeignKey, Date
from sqlalchemy.orm import relationship

from app.database import Base


class FoundItem(Base):
    __tablename__ = "found_items"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"))

    item_name = Column(String(100), nullable=False)

    category = Column(String(100), nullable=False)

    description = Column(String(300))

    found_date = Column(Date)

    found_location = Column(String(200))

    image_url = Column(String(300))

    status = Column(String(30), default="Available")

    user = relationship(
        "User",
        back_populates="found_items"
    )

    claims = relationship(
        "Claim",
        back_populates="found_item",
        cascade="all, delete"
    )