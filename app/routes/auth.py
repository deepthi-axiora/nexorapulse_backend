from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.user import UserLogin
from app.utils.security import verify_password
from app.utils.jwt import create_access_token
from app.utils.deps import get_db
from app.utils.response import success_response

router = APIRouter()


@router.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
    """
    Authenticate user and return JWT token.

    Flow:
    1. Check if user exists
    2. Verify password
    3. Generate JWT token
    4. Return user details + token

    Args:
        user (UserLogin): Login credentials (email, password)
        db (Session): Database session

    Returns:
        dict: Access token and user details
    """

    # ✅ Check user exists
    db_user = db.query(User).filter(User.email == user.email).first()

    # ✅ Validate credentials
    if not db_user or not verify_password(user.password, db_user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    # ✅ Create JWT token
    token = create_access_token({"sub": db_user.email})

    # ✅ Return response
    return success_response(
        "Login successful",
        {
            "access_token": token,
            "token_type": "bearer",
            "user": {
                "id": db_user.id,
                "email": db_user.email,
                "organization_id": db_user.organization_id,
                "role": db_user.role   # 👈 IMPORTANT (added)
            }
        }
    )