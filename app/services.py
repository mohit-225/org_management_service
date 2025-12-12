from app.db import organizations, admins, org_collection
from app.utils import hash_password, verify_password, slugify
from fastapi import HTTPException

async def create_org(name, email, password):
    if await organizations().find_one({"organization_name": name}):
        raise HTTPException(status_code=400, detail="Org exists")

    coll_name = f"org_{slugify(name)}"
    await org_collection(coll_name).insert_one({"init": True})

    org = {
        "organization_name": name,
        "collection_name": coll_name
    }
    result = await organizations().insert_one(org)

    admin = {
        "email": email,
        "password": hash_password(password),
        "org_id": result.inserted_id,
        "collection": coll_name
    }
    await admins().insert_one(admin)

    return org

