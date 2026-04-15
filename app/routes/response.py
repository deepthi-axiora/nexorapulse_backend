from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.response import Response
from app.models.answer import Answer
from app.models.survey import Survey
from app.schemas.response import ResponseCreate
from app.utils.deps import get_db
from app.utils.response import success_response

router = APIRouter()


@router.post("/")
def submit_response(data: ResponseCreate, db: Session = Depends(get_db)):

    # ✅ Check if survey exists
    survey = db.query(Survey).filter(Survey.id == data.survey_id).first()
    if not survey:
        raise HTTPException(status_code=404, detail="Survey not found")

    try:
        # ✅ Create response
        new_response = Response(survey_id=data.survey_id)
        db.add(new_response)
        db.commit()
        db.refresh(new_response)

        # ✅ Add answers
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

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail="Failed to submit response")