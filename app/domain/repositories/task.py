from abc import ABC, abstractmethod
from app.domain.models.task import Task, TaskStatus


class TaskRepository(ABC):
    @abstractmethod
    async def add(self, task: Task) -> Task: ...

    @abstractmethod
    async def get_by_id(self, task_id: int) -> Task | None: ...

    @abstractmethod
    async def list(
        self,
        status: TaskStatus | None,
        author_id: int | None,
        assignee_id: int | None,
        search: str | None,
    ) -> list[Task]: ...

    @abstractmethod
    async def update(self, task: Task) -> Task: ...

    @abstractmethod
    async def delete(self, task_id: int): ...
