from fastapi import APIRouter

from app.exceptions import AppError
from app.schemas.employee import EmployeeCreate, EmployeeResponse
from app.services import employee_service

router = APIRouter(prefix="/employees", tags=["Employees"])


@router.get("", response_model=list[EmployeeResponse])
def list_employees():
    return employee_service.list_employees()


@router.get("/{employee_id}", response_model=EmployeeResponse)
def get_employee(employee_id: int):
    employee = employee_service.get_employee_by_id(employee_id)
    if employee is None:
        raise AppError(
            status_code=404,
            code="employee_not_found",
            detail="Employee not found.",
        )
    return employee


@router.post("", status_code=201, response_model=EmployeeResponse)
def create_employee(payload: EmployeeCreate):
    return employee_service.create_employee(payload)
