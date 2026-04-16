from pydantic import BaseModel, EmailStr, Field

class OrgRegister(BaseModel):
    """
    Schema for registering a new organization (workspace)
    and creating the first admin user.
    """

    tenant_name: str = Field(min_length=3, max_length=100)
    tenant_slug: str = Field(min_length=3, max_length=20)

    email: EmailStr
    password: str = Field(min_length=6)

    user_name: str = Field(min_length=3, max_length=50)