from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer
from jose import jwt
from app.config import settings

security = HTTPBearer()

def verify_token(credentials=Depends(security)):
    try:
        return jwt.decode(credentials.credentials, settings.JWT_SECRET, algorithms=[settings.JWT_ALGORITHM])
    except:
        raise HTTPException(status_code=401, detail="Invalid token")

