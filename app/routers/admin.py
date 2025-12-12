from fastapi import APIRouter
from app.schemas import AdminLogin
from app.db import admins
from app.utils import verify_password, create_jwt
from app.config import settings

router = APIRouter()

@router.post("/admin/login")
async def login(data: AdminLogin):
    admin = await admins().find_one({"email": data.email})
    if not admin or not verify_password(data.password, admin["password"]):
        return {"error": "Invalid login"}

    token = create_jwt(
        {"admin_id": str(admin["_id"]), "org_id": str(admin["org_id"])},
        settings.JWT_SECRET
    )
    return {"access_token": token}
