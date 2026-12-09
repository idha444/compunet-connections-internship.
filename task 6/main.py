from pydantic import BaseModel
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import get_db
from models import Employee

app = FastAPI()

class EmployeeCreate(BaseModel):
    name: str
    age: int
    department: str

@app.get("/")
def home():
    return {"message": "FastAPI with SQLAlchemy ORM"}

@app.get("/employees")
def get_employees(db: Session = Depends(get_db)):
    employees = db.query(Employee).all()

    return employees

@app.post("/employees")
def create_employee(
    employee: EmployeeCreate,
    db: Session = Depends(get_db)
):
    new_employee = Employee(
        name=employee.name,
        age=employee.age,
        department=employee.department
    )

    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)

    return {
        "message": "Employee added successfully!",
        "id": new_employee.id,
        "name": new_employee.name,
        "age": new_employee.age,
        "department": new_employee.department
    }

@app.put("/employees/{employee_id}")
def update_employee(
    employee_id: int,
    employee: EmployeeCreate,
    db: Session = Depends(get_db)
):
    existing_employee = db.query(Employee).filter(
        Employee.id == employee_id
    ).first()

    if existing_employee is None:
        return {"message": "Employee not found"}

    existing_employee.name = employee.name
    existing_employee.age = employee.age
    existing_employee.department = employee.department

    db.commit()
    db.refresh(existing_employee)

    return {
        "message": "Employee updated successfully!",
        "id": existing_employee.id,
        "name": existing_employee.name,
        "age": existing_employee.age,
        "department": existing_employee.department
    }

@app.delete("/employees/{employee_id}")
def delete_employee(
    employee_id: int,
    db: Session = Depends(get_db)
):
    employee = db.query(Employee).filter(
        Employee.id == employee_id
    ).first()

    if employee is None:
        return {"message": "Employee not found"}

    db.delete(employee)
    db.commit()

    return {"message": "Employee deleted successfully!"}