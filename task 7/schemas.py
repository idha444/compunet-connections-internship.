from pydantic import BaseModel


class TaskCreate(BaseModel):
    title: str
    description: str | None = None
    status: str = "Pending"


class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None = None
    status: str

    class Config:
        from_attributes = True