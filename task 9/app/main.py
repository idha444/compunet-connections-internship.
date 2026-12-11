from fastapi import FastAPI

from app.database import engine, Base
from app.models import student
from app.routers.student import router as student_router

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI
app = FastAPI(title="Student Management API")

# Register student router
app.include_router(student_router)


@app.get("/")
def home():
    return {"message": "Student Management API is running"}
