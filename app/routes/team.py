from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.team import InviteUser
from app.utils.deps import get_db, get_current_user
from app.utils.security import hash_password
from app.utils.response import success_response

router = APIRouter()


@router.post("/invite")
def invite_user(
    data: InviteUser,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # ✅ Check if user already exists
    existing_user = db.query(User).filter(User.email == data.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="User already exists")

    # ✅ Create user in same organization
    new_user = User(
        email=data.email,
        password=hash_password("default123"),  # temp password
        organization_id=current_user.organization_id
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return success_response("User invited", {
        "user_id": new_user.id,
        "email": new_user.email
    })