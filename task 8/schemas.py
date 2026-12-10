
from pydantic import BaseModel, ConfigDict
from typing import List


# Schema for creating a student
class StudentCreate(BaseModel):
    name: str
    email: str


# Schema for displaying a student's results
class ResultResponse(BaseModel):
    id: int
    subject: str
    marks: int

    model_config = ConfigDict(from_attributes=True)


# Schema for displaying student details
class StudentResponse(BaseModel):
    id: int
    name: str
    email: str
    results: List[ResultResponse] = []

    model_config = ConfigDict(from_attributes=True)


# Schema for creating a result
class ResultCreate(BaseModel):
    subject: str
    marks: int
    student_id: int

class UserCreate(BaseModel):
    username: str
    password: str


class UserLogin(BaseModel):
    username: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str