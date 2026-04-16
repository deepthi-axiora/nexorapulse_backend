from pydantic import BaseModel, Field

class QuestionCreate(BaseModel):
    """
    Schema for creating a survey question.
    """

    text: str = Field(min_length=5, max_length=300)