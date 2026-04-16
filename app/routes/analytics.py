from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.survey import Survey
from app.models.question import Question
from app.models.answer import Answer
from app.models.response import Response
from app.utils.deps import get_db, get_current_user
from app.utils.response import success_response
from app.models.user import User

router = APIRouter()


@router.get("/{survey_id}")
def get_analytics(
    survey_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get analytics for a survey.

    Flow:
    1. Validate survey exists
    2. Check organization access
    3. Count total responses
    4. Aggregate answers per question

    Args:
        survey_id (int): Survey ID
        db (Session): Database session
        current_user (User): Logged-in user

    Returns:
        dict: Analytics data (responses + answer counts)
    """

    # ✅ Check survey exists
    survey = db.query(Survey).filter(Survey.id == survey_id).first()

    if not survey:
        raise HTTPException(status_code=404, detail="Survey not found")

    # 🔒 Organization check (correct approach)
    if survey.organization_id != current_user.organization_id:
        raise HTTPException(status_code=403, detail="Not authorized")

    # ✅ Total responses
    total_responses = db.query(Response).filter(
        Response.survey_id == survey_id
    ).count()

    # ✅ Questions
    questions = db.query(Question).filter(
        Question.survey_id == survey_id
    ).all()

    result = []

    for q in questions:
        answers = db.query(
            Answer.answer_text,
            func.count(Answer.id).label("count")
        ).filter(
            Answer.question_id == q.id
        ).group_by(
            Answer.answer_text
        ).all()

        result.append({
            "question": q.text,
            "answers": [
                {"text": a[0], "count": a[1]} for a in answers
            ]
        })

    return success_response(
        "Analytics fetched",
        {
            "total_responses": total_responses,
            "questions": result
        }
    )