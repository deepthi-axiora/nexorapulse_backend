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
    """
    Invite a new user to the organization.

    Only admin users can invite members.

    Flow:
    1. Check if current user is admin
    2. Check if user already exists
    3. Create new user with same organization_id
    4. Assign role = member
    5. Return success response

    Args:
        data (InviteUser): Invite request (email)
        db (Session): Database session
        current_user (User): Logged-in user

    Returns:
        dict: Success response with user details
    """

    # ✅ Only admin can invite
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Only admin can invite users")

    # ✅ Check if user already exists
    existing_user = db.query(User).filter(User.email == data.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="User already exists")

    # ✅ Create user in same organization
    new_user = User(
        email=data.email,
        password=hash_password("default123"),  # temporary password
        organization_id=current_user.organization_id,
        role="member"   # 👈 IMPORTANT
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return success_response(
        "User invited successfully",
        {
            "user_id": new_user.id,
            "email": new_user.email,
            "role": new_user.role
        }
    )