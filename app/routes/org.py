from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.models.organization import Organization
from app.models.user import User
from app.schemas.organization import OrgRegister
from app.utils.security import hash_password
from app.utils.deps import get_db, get_current_user
from app.utils.response import success_response

import re

router = APIRouter()


@router.post("/register-org")
def register_org(data: OrgRegister, db: Session = Depends(get_db)):
    """
    Create a new organization (workspace) and register the first user as admin.

    Flow:
    1. Validate workspace (tenantSlug)
    2. Check for duplicate workspace
    3. Check for duplicate user email
    4. Create organization
    5. Create admin user
    6. Return success response

    Args:
        data (OrgRegister): Incoming request data
        db (Session): Database session

    Returns:
        dict: Success response with org details and role
    """

    # ✅ Normalize workspace
    workspace = data.tenant_slug.lower().strip()

    # ✅ Validate workspace (regex)
    if not re.match(r"^[a-z0-9-]{3,20}$", workspace):
        raise HTTPException(
            status_code=400,
            detail="Workspace must be 3-20 characters, lowercase letters, numbers, or hyphens only"
        )

    # ✅ Check duplicate workspace
    existing_org = db.query(Organization).filter(
        Organization.workspace_url == workspace
    ).first()

    if existing_org:
        raise HTTPException(status_code=400, detail="Workspace already exists")

    # ✅ Check duplicate email
    existing_user = db.query(User).filter(User.email == data.email).first()

    if existing_user:
        raise HTTPException(status_code=400, detail="User already exists")

    try:
        # ✅ Create organization (mapping frontend → backend)
        org = Organization(
            name=data.tenant_name,          # frontend field
            workspace_url=workspace        # mapped + normalized
        )

        db.add(org)
        db.commit()
        db.refresh(org)

        # ✅ Create first user (ADMIN)
        user = User(
            email=data.email,
            password=hash_password(data.password),
            organization_id=org.id,
            role="admin"
        )

        db.add(user)
        db.commit()

        return success_response(
            "Workspace created successfully",
            {
                "org_id": org.id,
                "workspace_url": org.workspace_url,
                "role": "admin"
            }
        )

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Failed to create workspace"
        )
@router.get("/me")
def get_org(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get current user's organization details.

    Returns the organization (workspace) associated
    with the logged-in user.

    Args:
        current_user (User): Authenticated user
        db (Session): Database session

    Returns:
        dict: Organization name and workspace URL
    """

    org = db.query(Organization).filter(
        Organization.id == current_user.organization_id
    ).first()

    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")

    return {
        "name": org.name,
        "workspace_url": org.workspace_url
    }