from sqlalchemy.ext.asyncio import AsyncSession
from app.infrastucture.database.models import TaskModel
from app.domain.models.task import Task
from app.domain.repositories.task import TaskRepository
from app.domain.exceptions.base import NotFoundError


class SqlAlchemyTaskRepository(TaskRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def add(self, task: Task) -> Task:
        model = TaskModel(
            title=task.title,
            description=task.description,
            status=task.status,
            author_id=task.author_id,
            assignee_id=task.assignee_id,
        )
        self.session.add(model)
        await self.session.flush()

        return Task(
            id=model.id,
            title=model.title,
            description=model.description,
            status=model.status,
            author_id=model.author_id,
            assignee_id=model.assignee_id,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )

    async def update(self, task: Task) -> Task:
        model = await self.session.get(TaskModel, task.id)
        if not model:
            raise NotFoundError("Task not found")

        model.title = task.title
        model.description = task.description
        model.status = task.status
        model.assignee_id = task.assignee_id
        model.updated_at = task.updated_at

        await self.session.flush()
        return task

    async def delete(self, task_id: int):
        model = await self.session.get(TaskModel, task_id)
        if not model:
            raise NotFoundError("Task not found")
        await self.session.delete(model)
