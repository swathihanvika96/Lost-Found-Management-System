from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from app.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)

    email = Column(String(100), unique=True, nullable=False)

    password = Column(String(255), nullable=False)

    role = Column(String(20), default="User")

    # Relationships
    lost_items = relationship(
        "LostItem",
        back_populates="user",
        cascade="all, delete"
    )

    found_items = relationship(
        "FoundItem",
        back_populates="user",
        cascade="all, delete"
    )

    claims = relationship(
        "Claim",
        back_populates="user",
        cascade="all, delete"
    )