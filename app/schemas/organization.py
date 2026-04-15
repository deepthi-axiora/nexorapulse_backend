from pydantic import BaseModel, EmailStr

class OrgRegister(BaseModel):
    name: str
    email: EmailStr
    password: str
    user_name: str         
    workspace_url: str