from fastapi import APIRouter
from app.schemas.employee_schema import EmployeeCreate

router = APIRouter()


@router.post("/employees")
def create_employee(employee: EmployeeCreate):
    return {
        "message": "Employee received successfully",
        "employee": employee
    }