from fastapi import APIRouter, Depends
from app.schemas import OrgCreate
from app.services import create_org
from app.auth import verify_token

router = APIRouter()

@router.post("/org/create")
async def create(payload: OrgCreate):
    return await create_org(payload.organization_name, payload.email, payload.password)
