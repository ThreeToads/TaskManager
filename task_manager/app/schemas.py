from pydantic import BaseModel
from uuid import UUID
from enum import Enum


class Status(str, Enum):
    created = "created"
    in_progress = "in_progress"
    done = "done"


class TaskBase(BaseModel):
    title: str
    description: str | None = None


class TaskCreate(TaskBase):
    pass


class TaskUpdate(TaskBase):
    status: Status


class Task(TaskBase):
    uuid: UUID
    status: Status

    class Config:
        orm_mode = True
