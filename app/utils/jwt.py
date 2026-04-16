from jose import jwt
from datetime import datetime, timedelta
import os

# Load from environment (better than hardcoding)
SECRET_KEY = os.getenv("SECRET_KEY", "secretkey")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60


def create_access_token(data: dict):
    """
    Create a JWT access token.

    Flow:
    1. Copy input data
    2. Add expiration time
    3. Encode using SECRET_KEY

    Args:
        data (dict): Payload data (e.g., {"sub": email})

    Returns:
        str: Encoded JWT token
    """

    to_encode = data.copy()

    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    # Add expiry to token
    to_encode.update({"exp": expire})

    # Encode JWT
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

    return encoded_jwt