from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Optional
from app.domain.exceptions.base import ValidationError


class TaskStatus(Enum):
    NEW = "new"
    IN_PROGRESS = "in_progress"
    DONE = "done"

    @classmethod
    def get_all_statuses(cls) -> list[str]:
        return [status.value for status in cls]

    @classmethod
    def is_valid_status(cls, status: str) -> bool:
        return status in cls._value2member_map_


@dataclass
class Task:
    id: Optional[int]
    title: str
    description: Optional[str]
    status: TaskStatus
    author_id: int
    assignee_id: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    def __post_init__(self):
        if not self.title.strip():
            raise ValueError("Task title cannot be empty")

        if isinstance(self.status, str):
            try:
                self.status = TaskStatus(self.status)
            except ValueError:
                raise ValueError(f"Invalid status. Must be one of: {TaskStatus.get_all_statuses()}")

    def update_status(self, new_status: TaskStatus) -> None:
        if not isinstance(new_status, TaskStatus):
            new_status = TaskStatus(new_status)

        if self.status == TaskStatus.DONE and new_status != TaskStatus.DONE:
            raise ValueError("Cannot change status from DONE to another status")

        if self.status == TaskStatus.NEW and new_status == TaskStatus.DONE:
            raise ValueError("Cannot move task directly from NEW to DONE")

        self.status = new_status
        self.updated_at = datetime.now()

    def assign_to(self, user_id: int) -> None:
        if self.assignee_id == user_id:
            raise ValueError("Task is already assigned to this user")

        self.assignee_id = user_id
        self.updated_at = datetime.now()

    def unassign(self) -> None:
        self.assignee_id = None
        self.updated_at = datetime.now()

    def update(
        self,
        title: str | None = None,
        description: str | None = None,
        assignee_id: int | None = None,
        status: TaskStatus | None = None,
    ):
        if title is not None:
            self.title = title
        if description is not None:
            self.description = description
        if assignee_id is not None:
            self.assignee_id = assignee_id
        if status is not None:
            self.change_status(status)

        self.updated_at = datetime.utcnow()

    def change_status(self, status: TaskStatus):
        if status not in TaskStatus:
            raise ValidationError("Invalid status")
        self.status = status
