from pydantic import BaseModel, Field
from typing import List


class AnswerCreate(BaseModel):
    """
    Schema for a single answer in a survey response.
    """

    question_id: int
    answer_text: str = Field(min_length=1, max_length=500)


class ResponseCreate(BaseModel):
    """
    Schema for submitting a survey response.
    """

    survey_id: int
    answers: List[AnswerCreate] = Field(min_length=1)