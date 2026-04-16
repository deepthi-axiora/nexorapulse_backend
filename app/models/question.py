from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


class Question(Base):
    """
    Model representing a survey question.
    """

    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, index=True)

    text = Column(String(300), nullable=False)

    survey_id = Column(Integer, ForeignKey("surveys.id"), nullable=False)

    # Relationships
    survey = relationship("Survey", back_populates="questions")
    answers = relationship("Answer", back_populates="question")