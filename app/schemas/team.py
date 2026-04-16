from pydantic import BaseModel, EmailStr

class InviteUser(BaseModel):
    """
    Schema for inviting a user to the organization.

    Attributes:
        email (EmailStr): Email of the user to be invited
    """
    email: EmailStr