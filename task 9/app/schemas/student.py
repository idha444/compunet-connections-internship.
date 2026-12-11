from pydantic import BaseModel, ConfigDict


# Schema for creating a student
class StudentCreate(BaseModel):
    name: str
    age: int
    department: str


# Schema for returning student details
class StudentResponse(BaseModel):
    id: int
    name: str
    age: int
    department: str

    model_config = ConfigDict(from_attributes=True)
