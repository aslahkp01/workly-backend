from app.schemas.employee import EmployeeCreate

employees: list[dict] = [
    {
        "id": 1,
        "name": "Asha Rahman",
        "department": "Engineering",
        "is_active": True,
    },
    {
        "id": 2,
        "name": "Ravi Kumar",
        "department": "Finance",
        "is_active": False,
    },
]


def list_employees() -> list[dict]:
    return employees


def get_employee_by_id(employee_id: int) -> dict | None:
    for employee in employees:
        if employee["id"] == employee_id:
            return employee
    return None


def create_employee(data: EmployeeCreate) -> dict:
    new_id = max((item["id"] for item in employees), default=0) + 1

    new_employee = {
        "id": new_id,
        "name": data.name,
        "department": data.department,
        "is_active": data.is_active,
    }
    employees.append(new_employee)
    return new_employee