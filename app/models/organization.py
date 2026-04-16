from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database import Base

class Organization(Base):
    """
    Organization model representing a workspace.

    Each organization:
    - Has a unique workspace URL (slug)
    - Can have multiple users
    """

    __tablename__ = "organizations"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)  # Organization name

    workspace_url = Column(
        String,
        unique=True,
        index=True,
        nullable=False
    )  # Unique slug (tenantSlug)

    # Relationship with users
    users = relationship("User", back_populates="organization")