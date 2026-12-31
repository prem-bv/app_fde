from fastapi import FastAPI
from app.api.employee_routes import router
from app.core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    description="REST API for managing employees",
    version="1.0.0",
    debug=settings.DEBUG
)

app.include_router(router)

@app.get("/")
def home():
    return {"message": "Welcome to the Employee Management API"}

