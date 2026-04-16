from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


class User(Base):
    """
    Model representing a user in the system.
    """

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    email = Column(String(100), unique=True, index=True, nullable=False)

    password = Column(String(255), nullable=False)

    organization_id = Column(Integer, ForeignKey("organizations.id"), nullable=False)

    role = Column(String(20), default="member", nullable=False)

    # Relationships
    organization = relationship("Organization")

    surveys = relationship("Survey", back_populates="owner")