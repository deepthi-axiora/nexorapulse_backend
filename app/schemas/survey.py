from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class SurveyCreate(BaseModel):
    """
    Schema for creating or updating a survey.
    """

    title: str = Field(min_length=5, max_length=100)

    description: str = Field(min_length=5, max_length=500)

    welcome_message: Optional[str] = Field(default=None, max_length=300)

    thank_you_message: Optional[str] = Field(default=None, max_length=300)

    expiry_date: Optional[datetime] = None

    theme_color: Optional[str] = Field(default=None, max_length=20)