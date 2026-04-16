from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.models.question import Question
from app.models.survey import Survey
from app.schemas.question import QuestionCreate
from app.utils.deps import get_db, get_current_user
from app.utils.response import success_response
from app.models.user import User

router = APIRouter()


@router.post("/{survey_id}")
def add_question(
    survey_id: int,
    question: QuestionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Add a question to a survey.

    Only admin users can add questions.
    Ensures the survey belongs to the same organization.

    Args:
        survey_id (int): Survey ID
        question (QuestionCreate): Question data
        db (Session): Database session
        current_user (User): Logged-in user

    Returns:
        dict: Created question
    """

    # 🔒 Admin check
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Only admin can add questions")

    # ✅ Check survey exists
    survey = db.query(Survey).filter(Survey.id == survey_id).first()
    if not survey:
        raise HTTPException(status_code=404, detail="Survey not found")

    # 🔒 Organization check
    if survey.organization_id != current_user.organization_id:
        raise HTTPException(status_code=403, detail="Not authorized")

    new_question = Question(
        text=question.text,
        survey_id=survey_id
    )

    db.add(new_question)
    db.commit()
    db.refresh(new_question)

    return success_response("Question added", new_question)


@router.get("/{survey_id}")
def get_questions(
    survey_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get all questions for a survey.

    Ensures the survey belongs to the user's organization.

    Args:
        survey_id (int): Survey ID
        db (Session): Database session
        current_user (User): Logged-in user

    Returns:
        dict: List of questions
    """

    # ✅ Check survey exists
    survey = db.query(Survey).filter(Survey.id == survey_id).first()
    if not survey:
        raise HTTPException(status_code=404, detail="Survey not found")

    # 🔒 Organization check
    if survey.organization_id != current_user.organization_id:
        raise HTTPException(status_code=403, detail="Not authorized")

    questions = db.query(Question).filter(
        Question.survey_id == survey_id
    ).all()

    return success_response("Questions fetched", questions)