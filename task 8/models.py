from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)

    # One student can have multiple results
    results = relationship("Result", back_populates="student")


class Result(Base):
    __tablename__ = "results"

    id = Column(Integer, primary_key=True, index=True)
    subject = Column(String(100), nullable=False)
    marks = Column(Integer, nullable=False)

    # Foreign key connecting Result to Student
    student_id = Column(Integer, ForeignKey("students.id"))

    # Connect Result back to Student
    student = relationship("Student", back_populates="results")

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), unique=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
