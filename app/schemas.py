from pydantic import BaseModel, EmailStr
from datetime import datetime

#Base model for User
class UserBase(BaseModel):
    email: EmailStr
    name: str
    level: int


class UserCreate(UserBase):
    pass


class UserRead(UserBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

#Base model for Project
class ProjectBase(BaseModel):
    name: str


class ProjectCreate(ProjectBase):
    created_by: int


class ProjectRead(ProjectBase):
    id: int
    created_by: int
    created_at: datetime

    class Config:
        from_attributes = True


#Base model for Task
class TaskBase(BaseModel):
    title: str
    deadline: datetime | None = None


class TaskCreate(TaskBase):
    project_id: int
    assigned_by: int
    assigned_to: int
    


class TaskRead(TaskBase):
    id: int
    project_id: int
    assigned_by: int
    assigned_to: int
    created_at: datetime

    class Config:
        from_attributes = True


