from fastapi import FastAPI
from app.routers import org, admin

app = FastAPI(title="Organization Management Service")

app.include_router(org.router)
app.include_router(admin.router)

@app.get("/health")
def health():
    return {"status": "ok"}
