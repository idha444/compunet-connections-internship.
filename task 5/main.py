import mysql.connector
import os
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel

load_dotenv()

app = FastAPI()

class Employee(BaseModel):
    name: str
    age: int
    department: str


def get_database_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )


@app.get("/")
def home():
    return {"message": "FastAPI with MySQL"}

@app.get("/test-db")
def test_database():
    connection = get_database_connection()

    if connection.is_connected():
        connection.close()
        return {"message": "MySQL connected successfully!"}

@app.get("/employees")
def get_employees():
    connection = get_database_connection()

    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM employees")

    employees = cursor.fetchall()

    cursor.close()
    connection.close()

    return employees

@app.post("/employees")
def create_employee(employee: Employee):
    connection = get_database_connection()

    cursor = connection.cursor()

    query = """
    INSERT INTO employees (name, age, department)
    VALUES (%s, %s, %s)
    """

    values = (employee.name, employee.age, employee.department)

    cursor.execute(query, values)

    connection.commit()

    new_id = cursor.lastrowid

    cursor.close()
    connection.close()

    return {
        "message": "Employee added successfully",
        "id": new_id
    }

@app.put("/employees/{employee_id}")
def update_employee(employee_id: int, employee: Employee):

    connection = get_database_connection()
    cursor = connection.cursor()

    query = """
    UPDATE employees
    SET name = %s, age = %s, department = %s
    WHERE id = %s
    """

    values = (
        employee.name,
        employee.age,
        employee.department,
        employee_id
    )

    cursor.execute(query, values)

    connection.commit()

    if cursor.rowcount == 0:
        cursor.close()
        connection.close()
        return {"message": "Employee not found"}

    cursor.close()
    connection.close()

    return {"message": "Employee updated successfully"}

@app.delete("/employees/{employee_id}")
def delete_employee(employee_id: int):

    connection = get_database_connection()
    cursor = connection.cursor()

    query = "DELETE FROM employees WHERE id = %s"

    cursor.execute(query, (employee_id,))

    connection.commit()

    if cursor.rowcount == 0:
        cursor.close()
        connection.close()
        return {"message": "Employee not found"}

    cursor.close()
    connection.close()

    return {"message": "Employee deleted successfully"}