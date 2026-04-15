from sqlalchemy import Column, Integer, String, ForeignKey,DateTime
from sqlalchemy.orm import relationship
from app.database import Base

class Survey(Base):
    __tablename__ = "surveys"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    description = Column(String)
    welcome_message = Column(String)
    thank_you_message = Column(String)
    expiry_date = Column(DateTime)
    theme_color = Column(String)
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    organization_id = Column(Integer, ForeignKey("organizations.id"), nullable=False, index=True)

    owner = relationship("User")
    organization = relationship("Organization")