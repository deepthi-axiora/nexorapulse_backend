from pydantic import BaseModel, EmailStr

class InviteUser(BaseModel):
    email: EmailStr