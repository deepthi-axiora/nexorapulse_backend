from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.models.survey import Survey
from app.schemas.survey import SurveyCreate
from app.utils.deps import get_db, get_current_user
from app.models.user import User
from app.utils.response import success_response

router = APIRouter()


@router.post("/")
def create_survey(
    survey: SurveyCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Create a new survey.

    Only admin users can create surveys.

    Args:
        survey (SurveyCreate): Survey input data
        db (Session): Database session
        current_user (User): Logged-in user

    Returns:
        dict: Created survey details
    """

    # ✅ Only admin can create
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Only admin can create surveys")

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


@router.get("/")
def get_surveys(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get all surveys for the current user's organization.
    """

    surveys = db.query(Survey).filter(
        Survey.organization_id == current_user.organization_id
    ).all()

    return success_response("Surveys fetched", surveys)


@router.get("/{survey_id}")
def get_survey(
    survey_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get a single survey by ID (restricted to user's organization).
    """

    survey = db.query(Survey).filter(
        Survey.id == survey_id,
        Survey.organization_id == current_user.organization_id
    ).first()

    if not survey:
        raise HTTPException(status_code=404, detail="Survey not found")

    return success_response("Survey fetched", survey)


@router.put("/{survey_id}")
def update_survey(
    survey_id: int,
    updated_data: SurveyCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Update an existing survey.

    Only admin users can update surveys.
    """

    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Only admin can update surveys")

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


@router.delete("/{survey_id}")
def delete_survey(
    survey_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Delete a survey.

    Only admin users can delete surveys.
    """

    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Only admin can delete surveys")

    survey = db.query(Survey).filter(
        Survey.id == survey_id,
        Survey.organization_id == current_user.organization_id
    ).first()

    if not survey:
        raise HTTPException(status_code=404, detail="Survey not found")

    db.delete(survey)
    db.commit()

    return success_response("Survey deleted", None)