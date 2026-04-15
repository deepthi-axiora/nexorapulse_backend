from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.survey import Survey
from app.schemas.survey import SurveyCreate
from app.utils.deps import get_db, get_current_user
from app.models.user import User
from app.utils.response import success_response   # ✅ ADD THIS

router = APIRouter()


# ✅ CREATE SURVEY
@router.post("/")
def create_survey(
    survey: SurveyCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_survey = Survey(
        title=survey.title,
        description=survey.description,
        welcome_message=survey.welcome_message,
        thank_you_message=survey.thank_you_message,
        expiry_date=survey.expiry_date,
        theme_color=survey.theme_color,
        owner_id=current_user.id,
        organization_id=current_user.organization_id
    )

    db.add(new_survey)
    db.commit()
    db.refresh(new_survey)

    return success_response("Survey created", new_survey)


# ✅ GET ALL SURVEYS
@router.get("/")
def get_surveys(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    surveys = db.query(Survey).filter(
        Survey.organization_id == current_user.organization_id
    ).all()

    return success_response("Surveys fetched", surveys)


# ✅ GET SINGLE SURVEY
@router.get("/{survey_id}")
def get_survey(
    survey_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    survey = db.query(Survey).filter(
        Survey.id == survey_id,
        Survey.organization_id == current_user.organization_id
    ).first()

    if not survey:
        raise HTTPException(status_code=404, detail="Survey not found")

    return success_response("Survey fetched", survey)


# ✅ UPDATE SURVEY
@router.put("/{survey_id}")
def update_survey(
    survey_id: int,
    updated_data: SurveyCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    survey = db.query(Survey).filter(
        Survey.id == survey_id,
        Survey.organization_id == current_user.organization_id
    ).first()

    if not survey:
        raise HTTPException(status_code=404, detail="Not found or not authorized")

    survey.title = updated_data.title
    survey.description = updated_data.description
    survey.welcome_message = updated_data.welcome_message
    survey.thank_you_message = updated_data.thank_you_message
    survey.expiry_date = updated_data.expiry_date
    survey.theme_color = updated_data.theme_color

    db.commit()
    db.refresh(survey)

    return success_response("Survey updated", survey)


# ✅ DELETE SURVEY
@router.delete("/{survey_id}")
def delete_survey(
    survey_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    survey = db.query(Survey).filter(
        Survey.id == survey_id,
        Survey.organization_id == current_user.organization_id
    ).first()

    if not survey:
        raise HTTPException(status_code=404, detail="Survey not found")

    db.delete(survey)
    db.commit()

    return success_response("Survey deleted", None)