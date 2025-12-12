from motor.motor_asyncio import AsyncIOMotorClient
from app.config import settings

client = AsyncIOMotorClient(settings.MONGO_URI)

def master_db():
    return client[settings.MASTER_DB_NAME]

def organizations():
    return master_db()["organizations"]

def admins():
    return master_db()["admins"]

def org_collection(name: str):
    return master_db()[name]
