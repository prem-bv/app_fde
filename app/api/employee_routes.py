from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.schemas.employee_schema import EmployeeCreate, EmployeeResponse, EmployeeUpdate
from app.services.employee_services import create_employee, get_all_employees, get_employee_by_id, update_employee, delete_employee

router = APIRouter()


@router.post( "/employees",response_model=EmployeeResponse,status_code=status.HTTP_201_CREATED)
def add_employee(employee: EmployeeCreate, db: Session = Depends(get_db)):
    return create_employee(db, employee);

@router.get("/employees", response_model=list[EmployeeResponse])
def list_employees(db: Session = Depends(get_db)):
    return get_all_employees(db);

@router.get("/employees/{employee_id}", response_model=EmployeeResponse)
def get_employee(employee_id:int, db:Session = Depends(get_db)):
    return get_employee_by_id(db, employee_id);

@router.put("/employees/{employee_id}",response_model=EmployeeResponse)
def modify_employee(employee_id: int,employee_data: EmployeeUpdate,db: Session = Depends(get_db)):
    return update_employee(db, employee_id, employee_data)

@router.delete("/employees/{employee_id}",status_code=status.HTTP_204_NO_CONTENT)
def remove_employee(employee_id:int,db:Session=Depends(get_db)):
    return delete_employee(db, employee_id)