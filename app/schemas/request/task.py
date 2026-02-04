from pydantic import BaseModel, Field
from typing import Optional
from app.domain.models.task import TaskStatus


class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    author_id: int
    assignee_id: Optional[int] = None


class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = None
    assignee_id: int | None = None
    status: TaskStatus | None = None


class TaskListFilters(BaseModel):
    status: TaskStatus | None = None
    author_id: int | None = None
    assignee_id: int | None = None
    search: str | None = None
