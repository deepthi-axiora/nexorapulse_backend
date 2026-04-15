from sqlalchemy import Column, Integer, String, ForeignKey
from app.database import Base

class Question(Base):
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, index=True)
    text = Column(String)
    survey_id = Column(Integer, ForeignKey("surveys.id"))