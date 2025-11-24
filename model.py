from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime



class TaskBase(SQLModel):
    title:str = Field(...,max_length=200 , description="Title of the task")
    description:Optional[str] =Field(None ,max_length=5000 , description="Description of the task")
    owner_email:Optional[str] = Field(None, index=True, description="Email of the task owner")


class Task(TaskBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    completed: bool = Field(default=False, description="Completion status of the task")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="Timestamp when the task was created")
    updated_at: datetime = Field(default_factory=datetime.utcnow, description="Timestamp when the task was last updated")

class TaskCreate(TaskBase):
    pass

class TaskRead(TaskBase):
    id: int
    completed: bool
    created_at: datetime
    updated_at: datetime

class TaskUpdate(SQLModel):
    title: Optional[str] = Field(None, max_length=200, description="Title of the task")
    description: Optional[str] = Field(None, max_length=5000, description="Description of the task")
    completed: Optional[bool] = Field(None, description="Completion status of the task")
    owner_email: Optional[str] = Field(None, description="Email of the task owner")