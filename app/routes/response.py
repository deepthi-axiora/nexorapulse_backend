from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.models.response import Response
from app.models.answer import Answer
from app.models.survey import Survey
from app.models.question import Question
from app.schemas.response import ResponseCreate
from app.utils.deps import get_db
from app.utils.response import success_response

router = APIRouter()


@router.post("/")
def submit_response(data: ResponseCreate, db: Session = Depends(get_db)):
    """
    Submit responses for a survey (public API).

    Flow:
    1. Validate survey exists
    2. Create response entry
    3. Validate and store answers
    4. Return response ID

    Args:
        data (ResponseCreate): Survey response data
        db (Session): Database session

    Returns:
        dict: Response ID of submitted answers
    """

    # ✅ Check if survey exists
    survey = db.query(Survey).filter(Survey.id == data.survey_id).first()
    if not survey:
        raise HTTPException(status_code=404, detail="Survey not found")

    # ❗ Validate answers exist
    if not data.answers or len(data.answers) == 0:
        raise HTTPException(status_code=400, detail="Answers cannot be empty")

    try:
        # ✅ Create response
        new_response = Response(survey_id=data.survey_id)
        db.add(new_response)
        db.commit()
        db.refresh(new_response)

        # ✅ Add answers
        for ans in data.answers:

            # 🔒 Validate question belongs to same survey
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

        return success_response(
            "Response submitted successfully",
            {"response_id": new_response.id}
        )

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Failed to submit response"
        )