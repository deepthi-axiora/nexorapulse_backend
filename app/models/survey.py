from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.database import Base


class Survey(Base):
    """
    Model representing a survey.
    """

    __tablename__ = "surveys"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String(100), nullable=False)
    description = Column(String(500), nullable=False)

    welcome_message = Column(String(300), nullable=True)
    thank_you_message = Column(String(300), nullable=True)

    expiry_date = Column(DateTime, nullable=True)
    theme_color = Column(String(20), nullable=True)

    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    organization_id = Column(Integer, ForeignKey("organizations.id"), nullable=False, index=True)

    # Relationships
    owner = relationship("User")
    organization = relationship("Organization")

    questions = relationship(
        "Question",
        back_populates="survey",
        cascade="all, delete"
    )

    responses = relationship(
        "Response",
        back_populates="survey",
        cascade="all, delete"
    )