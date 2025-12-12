import re
from passlib.context import CryptContext
from jose import jwt
from datetime import datetime, timedelta

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(password: str, hashed: str) -> bool:
    return pwd_context.verify(password, hashed)

def slugify(name: str) -> str:
    return re.sub(r'[^a-z0-9_]', '', name.lower().replace(" ", "_"))

def create_jwt(data: dict, secret: str):
    data["exp"] = datetime.utcnow() + timedelta(hours=1)
    return jwt.encode(data, secret, algorithm="HS256")

