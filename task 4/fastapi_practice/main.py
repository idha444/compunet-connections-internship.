from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}

@app.get("/employee")
def get_employee():
    return {
        "id": 101,
        "name": "Rahul",
        "role": "Python Intern",
        "company": "Compunet Connections"
    }

@app.get("/employee/{employee_id}")
def get_employee_by_id(employee_id: int):
    return {
        "employee_id": employee_id,
        "message": "Employee details retrieved"
    }

@app.get("/search")
def search_employee(name: str, age: int):
    return {
        "name": name,
        "age": age
    }

from pydantic import BaseModel

class Employee(BaseModel):
    name: str
    age: int
    department: str

@app.post("/employee")
def create_employee(employee: Employee):
    return {
        "message": "Employee created successfully",
        "employee": employee
    }

from pydantic import BaseModel

class EmployeeResponse(BaseModel):
    name: str
    age: int
    department: str

@app.get("/employee-details", response_model=EmployeeResponse)
def employee_details():
    return {
        "name": "Rahul",
        "age": 22,
        "department": "Python"
    }