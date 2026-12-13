from fastapi import FastAPI,HTTPException
from pydantic import BaseModel, Field
app=FastAPI()

employees = [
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

class EmployeeCreate(BaseModel):
    name : str= Field(min_length=1)
    department:str =Field(min_length=1)
    is_Active:bool= True

@app.get("/")
def read_root():
    return {"message" :"Welcome to workly "}

@app.get("/health")
def health_check ():
    return { "status" : "OK"}

@app.get("/employees")
def get_employees():
    return employees
@app.get("/employees/{employee_id}")
def get_employee(employee_id:int):
    for employee in employees :
        if employee["id"]==employee_id:
            return employee
    raise HTTPException(
        status_code=404,
        detail="Employee not found",
    )

@app.post("/employees", status_code=201)
def create_employee(employee: EmployeeCreate):
    new_id = max(
        (item["id"] for item in employees),
        default=0,
    ) + 1

    new_employee = {
        "id": new_id,
        "name": employee.name,
        "department": employee.department,
        "is_Active": employee.is_Active,
    }

    employees.append(new_employee)
    return new_employee