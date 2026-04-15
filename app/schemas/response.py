from pydantic import BaseModel
from typing import List

class AnswerCreate(BaseModel):
    question_id: int
    answer_text: str

class ResponseCreate(BaseModel):
    survey_id: int
    answers: List[AnswerCreate]