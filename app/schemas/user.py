from pydantic import BaseModel, EmailStr, field_validator
import re


class UserCreate(BaseModel):
    """
    Schema for user registration.
    """

    email: EmailStr
    password: str

    @field_validator("password")
    def validate_password(cls, value):
        """
        Validate password strength.
        """

        if len(value) < 8:
            raise ValueError("Password must be at least 8 characters")

        if not re.search(r"[A-Z]", value):
            raise ValueError("Must include at least one uppercase letter")

        if not re.search(r"[a-z]", value):
            raise ValueError("Must include at least one lowercase letter")

        if not re.search(r"\d", value):
            raise ValueError("Must include at least one number")

        if not re.search(r"[!@#$%^&*]", value):
            raise ValueError("Must include at least one special character")

        return value


class UserLogin(BaseModel):
    """
    Schema for user login.
    """

    email: EmailStr
    password: str