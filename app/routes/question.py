from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.question import Question
from app.models.survey import Survey
from app.schemas.question import QuestionCreate
from app.utils.deps import get_db
from app.utils.response import success_response

router = APIRouter()


# ✅ ADD QUESTION
@router.post("/{survey_id}")
def add_question(
    survey_id: int,
    question: QuestionCreate,
    db: Session = Depends(get_db)
):
    # ✅ Check survey exists
    survey = db.query(Survey).filter(Survey.id == survey_id).first()
    if not survey:
        raise HTTPException(status_code=404, detail="Survey not found")

    new_question = Question(
        text=question.text,
        survey_id=survey_id
    )

    db.add(new_question)
    db.commit()
    db.refresh(new_question)

    return success_response("Question added", new_question)


# ✅ GET QUESTIONS
@router.get("/{survey_id}")
def get_questions(
    survey_id: int,
    db: Session = Depends(get_db)
):
    questions = db.query(Question).filter(
        Question.survey_id == survey_id
    ).all()

    return success_response("Questions fetched", questions)