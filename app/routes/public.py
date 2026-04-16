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


@router.get("/survey/{survey_id}")
def get_public_survey(survey_id: int, db: Session = Depends(get_db)):
    """
    Fetch a public survey with its questions.

    Flow:
    1. Check survey exists
    2. Check expiry
    3. Fetch questions
    4. Return structured response
    """

    survey = db.query(Survey).filter(Survey.id == survey_id).first()

    if not survey:
        raise HTTPException(status_code=404, detail="Survey not found")

    # 🔥 Expiry check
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


@router.post("/response")
def submit_public_response(data: ResponseCreate, db: Session = Depends(get_db)):
    """
    Submit responses for a public survey.

    Flow:
    1. Validate survey exists
    2. Check expiry
    3. Validate answers
    4. Create response
    5. Store answers
    """

    survey = db.query(Survey).filter(Survey.id == data.survey_id).first()

    if not survey:
        raise HTTPException(status_code=404, detail="Survey not found")

    # 🔥 Expiry check
    if survey.expiry_date and survey.expiry_date < datetime.utcnow():
        raise HTTPException(status_code=400, detail="Survey expired")

    # ❗ Validate answers
    if not data.answers or len(data.answers) == 0:
        raise HTTPException(status_code=400, detail="Answers cannot be empty")

    try:
        # ✅ Create response
        new_response = Response(survey_id=data.survey_id)
        db.add(new_response)
        db.commit()
        db.refresh(new_response)

        # ✅ Store answers
        for ans in data.answers:

            # 🔒 Validate question belongs to survey
            question = db.query(Question).filter(
                Question.id == ans.question_id,
                Question.survey_id == data.survey_id
            ).first()

            if not question:
                raise HTTPException(
                    status_code=400,
                    detail=f"Invalid question ID: {ans.question_id}"
                )

            answer = Answer(
                response_id=new_response.id,
                question_id=ans.question_id,
                answer_text=ans.answer_text
            )

            db.add(answer)

        db.commit()

        return success_response("Response submitted successfully", {
            "response_id": new_response.id
        })

    except Exception:
        db.rollback()
        raise HTTPException(status_code=500, detail="Failed to submit response")