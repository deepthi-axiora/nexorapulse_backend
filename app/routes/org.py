from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.models.organization import Organization
from app.models.user import User
from app.schemas.organization import OrgRegister
from app.utils.security import hash_password
from app.utils.deps import get_db
from app.utils.response import success_response

router = APIRouter()


@router.post("/register-org")
def register_org(data: OrgRegister, db: Session = Depends(get_db)):

    # ✅ Check duplicate workspace
    existing_org = db.query(Organization).filter(
        Organization.workspace_url == data.workspace_url
    ).first()

    if existing_org:
        raise HTTPException(status_code=400, detail="Workspace already exists")

    # ✅ Check duplicate email
    existing_user = db.query(User).filter(User.email == data.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="User already exists")

    try:
        # ✅ Create organization
        org = Organization(
            name=data.name,
            workspace_url=data.workspace_url
        )
        db.add(org)
        db.commit()
        db.refresh(org)

        # ✅ Create first user (owner)
        user = User(
          email=data.email,
          password=hash_password(data.password),
          organization_id=org.id,
          role="admin"   # 👈 ADD THIS
        )

        db.add(user)
        db.commit()

        return success_response("Workspace created successfully", {
        "org_id": org.id,
        "workspace_url": org.workspace_url,
        "role": "admin"
       })

    except Exception:
        db.rollback()
        raise HTTPException(status_code=500, detail="Failed to create workspace")