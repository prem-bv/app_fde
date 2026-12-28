from sqlalchemy import select
from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.core.logging_config import logger
from app.models.employee import Employee
from app.schemas.employee_schema import EmployeeCreate, EmployeeUpdate

def create_employee(db: Session, employee: EmployeeCreate):
    db_employee = Employee(
        name=employee.name,
        email=employee.email,
        department=employee.department,
        salary=employee.salary
    )

    try:
        db.add(db_employee)
        db.commit()
        db.refresh(db_employee)
        logger.info(f"Employee created successfully: employee_id={db_employee.id}"
)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Employee with this email already exists"
        )
    return db_employee

def get_all_employees(db: Session):
    statement = select(Employee)
    result = db.scalars(statement)
    return result.all()

def get_employee_by_id(db: Session, employee_id: int):
    employee = db.get(Employee, employee_id)

    if employee is None:raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Employee not found")
    return employee

def update_employee(db: Session,employee_id: int,employee_data: EmployeeUpdate):
    db_employee = db.get(Employee, employee_id)

    if db_employee is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found"
        )

    db_employee.name = employee_data.name
    db_employee.email = employee_data.email
    db_employee.department = employee_data.department
    db_employee.salary = employee_data.salary

    try:
        db.commit()
        db.refresh(db_employee)
        logger.info(f"AUDIT: Employee updated successfully: employee_id={db_employee.id}")

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Employee email already exists"
        )

    return db_employee

def delete_employee(db: Session, employee_id: int):
    db_employee = db.get(Employee, employee_id)

    if db_employee is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found"
        )

    deleted_employee_id = db_employee.id

    db.delete(db_employee)
    db.commit()
    logger.info(f"AUDIT: Employee deleted successfully: employee_id={deleted_employee_id}")
    return {"Message": "Employee deleted successfully"}