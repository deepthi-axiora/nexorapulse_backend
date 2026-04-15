from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import SessionLocal
from app.models.survey import Survey
from app.models.question import Question
from app.models.answer import Answer
from app.models.response import Response
from app.utils.deps import get_current_user
from app.models.user import User

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/{survey_id}")
def get_analytics(
    survey_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Check survey ownership
    survey = db.query(Survey).filter(Survey.id == survey_id).first()

    if not survey:
        raise HTTPException(status_code=404, detail="Survey not found")

    if survey.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")

    # Total responses
    total_responses = db.query(Response).filter(Response.survey_id == survey_id).count()

    # Questions + answers aggregation
    questions = db.query(Question).filter(Question.survey_id == survey_id).all()

    result = []

    for q in questions:
        answers = db.query(
            Answer.answer_text,
            func.count(Answer.id).label("count")
        ).filter(Answer.question_id == q.id)\
         .group_by(Answer.answer_text).all()

        result.append({
            "question": q.text,
            "answers": [{"text": a[0], "count": a[1]} for a in answers]
        })

    return {
        "total_responses": total_responses,
        "questions": result
    }