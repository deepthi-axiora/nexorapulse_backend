from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class SurveyCreate(BaseModel):
    title: str
    description: str
    welcome_message: Optional[str] = None
    thank_you_message: Optional[str] = None
    expiry_date: Optional[datetime] = None
    theme_color: Optional[str] = None