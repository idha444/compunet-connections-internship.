from database import SessionLocal
from models import Employee

db = SessionLocal()

try:
    employee = db.query(Employee).filter(
        Employee.name == "Kiran"
    ).first()

    if employee:
        db.delete(employee)
        db.commit()
        print("Employee deleted successfully!")

    else:
        print("Employee not found!")

finally:
    db.close()