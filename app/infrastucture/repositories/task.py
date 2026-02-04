from sqlalchemy.ext.asyncio import AsyncSession
from app.infrastucture.database.models import TaskModel
from app.domain.models.task import Task
from app.domain.repositories.task import TaskRepository
from app.domain.exceptions.base import NotFoundError
from sqlalchemy import select, or_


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

    async def list(
        self,
        status,
        author_id,
        assignee_id,
        search,
    ) -> list[Task]:
        stmt = select(TaskModel)

        if status:
            stmt = stmt.where(TaskModel.status == status)

        if author_id:
            stmt = stmt.where(TaskModel.author_id == author_id)

        if assignee_id:
            stmt = stmt.where(TaskModel.assignee_id == assignee_id)

        if search:
            stmt = stmt.where(
                or_(
                    TaskModel.title.ilike(f"%{search}%"),
                    TaskModel.description.ilike(f"%{search}%"),
                )
            )

        result = await self.session.execute(stmt)
        models = result.scalars().all()

        return [
            Task(
                id=m.id,
                title=m.title,
                description=m.description,
                status=m.status,
                author_id=m.author_id,
                assignee_id=m.assignee_id,
                created_at=m.created_at,
                updated_at=m.updated_at,
            )
            for m in models
        ]

    async def get_by_id(self, task_id: int) -> Task | None:
        stmt = select(TaskModel).where(TaskModel.id == task_id)
        result = await self.session.execute(stmt)
        model = result.scalar_one_or_none()

        if not model:
            return None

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
