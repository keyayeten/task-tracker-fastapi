from abc import ABC, abstractmethod
from app.domain.repositories.task import TaskRepository
from app.domain.repositories.user import UserRepository
from app.domain.repositories.comment import CommentRepository


class UnitOfWork(ABC):
    task_repo: TaskRepository
    user_repo: UserRepository
    comment_repo: CommentRepository

    @abstractmethod
    async def __aenter__(self):
        ...

    @abstractmethod
    async def __aexit__(self, *args):
        ...

    @abstractmethod
    async def commit(self):
        ...

    @abstractmethod
    async def rollback(self):
        ...
