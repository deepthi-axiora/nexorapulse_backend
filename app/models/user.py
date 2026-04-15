from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    password = Column(String)
    organization_id = Column(Integer, ForeignKey("organizations.id"), nullable=False)

    role = Column(String, default="member")  

    organization = relationship("Organization")