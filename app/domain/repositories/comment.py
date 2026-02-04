from abc import ABC, abstractmethod
from app.domain.models.comment import Comment


class CommentRepository(ABC):
    @abstractmethod
    async def add(self, comment: Comment) -> Comment:
        ...

    @abstractmethod
    async def list_by_task(self, task_id: int) -> list[Comment]:
        ...

    @abstractmethod
    async def update(self, comment: Comment) -> Comment:
        ...

    async def delete_by_task(self, task_id: int): ...
