from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


class Answer(Base):
    """
    Model representing an answer to a survey question.
    """

    __tablename__ = "answers"

    id = Column(Integer, primary_key=True, index=True)

    response_id = Column(Integer, ForeignKey("responses.id"), nullable=False)
    question_id = Column(Integer, ForeignKey("questions.id"), nullable=False)

    answer_text = Column(String(500), nullable=False)

    # Optional relationships (useful for joins)
    response = relationship("Response", back_populates="answers")
    question = relationship("Question")