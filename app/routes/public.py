from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime

from app.models.survey import Survey
from app.models.question import Question
from app.models.response import Response
from app.models.answer import Answer
from app.schemas.response import ResponseCreate
from app.utils.deps import get_db
from app.utils.response import success_response

router = APIRouter()


# ✅ GET PUBLIC SURVEY
@router.get("/survey/{survey_id}")
def get_public_survey(survey_id: int, db: Session = Depends(get_db)):
    survey = db.query(Survey).filter(Survey.id == survey_id).first()

    if not survey:
        raise HTTPException(status_code=404, detail="Survey not found")

    # 🔥 EXPIRY CHECK (IMPORTANT)
    if survey.expiry_date and survey.expiry_date < datetime.utcnow():
        raise HTTPException(status_code=400, detail="Survey expired")

    questions = db.query(Question).filter(
        Question.survey_id == survey_id
    ).all()

    return success_response("Survey fetched", {
        "id": survey.id,
        "title": survey.title,
        "description": survey.description,
        "welcome_message": survey.welcome_message,
        "thank_you_message": survey.thank_you_message,
        "theme_color": survey.theme_color,
        "questions": [
            {"id": q.id, "text": q.text} for q in questions
        ]
    })


# ✅ SUBMIT PUBLIC RESPONSE
@router.post("/response")
def submit_public_response(data: ResponseCreate, db: Session = Depends(get_db)):

    survey = db.query(Survey).filter(Survey.id == data.survey_id).first()
    if not survey:
        raise HTTPException(status_code=404, detail="Survey not found")

    # 🔥 EXPIRY CHECK
    if survey.expiry_date and survey.expiry_date < datetime.utcnow():
        raise HTTPException(status_code=400, detail="Survey expired")

    try:
        new_response = Response(survey_id=data.survey_id)
        db.add(new_response)
        db.commit()
        db.refresh(new_response)

        for ans in data.answers:
            answer = Answer(
                response_id=new_response.id,
                question_id=ans.question_id,
                answer_text=ans.answer_text
            )
            db.add(answer)

        db.commit()

        return success_response("Response submitted", {
            "response_id": new_response.id
        })

    except Exception:
        db.rollback()
        raise HTTPException(status_code=500, detail="Failed to submit response")