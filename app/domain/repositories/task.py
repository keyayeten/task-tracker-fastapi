from abc import ABC
from app.domain.models.task import Task, TaskStatus


class TaskRepository(ABC):
    async def add(self, task: Task) -> Task: ...
    async def get_by_id(self, task_id: int) -> Task | None: ...

    async def list(
        self,
        status: TaskStatus | None,
        author_id: int | None,
        assignee_id: int | None,
        search: str | None,
    ) -> list[Task]: ...
    async def update(self, task: Task) -> Task: ...
    async def delete(self, task_id: int): ...
