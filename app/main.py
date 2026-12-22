from fastapi import FastAPI
from app.api.employee_routes import router

app = FastAPI(
    title="Employee Management API",
    description="API for managing employee data using FastAPI",
    version="0.1.0"
)

app.include_router(router)

@app.get("/")
def home():
    return {"message": "Welcome to the Employee Management API"}

