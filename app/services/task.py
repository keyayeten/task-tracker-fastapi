from app.domain.models.task import Task, TaskStatus
from app.domain.uow import UnitOfWork
from app.schemas.request.task import TaskListFilters
from app.domain.exceptions.base import ValidationError, NotFoundError


class TaskService:
    async def create_task(
        self,
        uow: UnitOfWork,
        title: str,
        description: str | None,
        author_id: int,
        assignee_id: int | None,
    ) -> Task:
        async with uow:
            if assignee_id:
                user = await uow.user_repo.get_by_id(assignee_id)
                if not user:
                    raise ValidationError("Assignee does not exist")

            task = Task(
                id=None,
                title=title,
                description=description,
                status=TaskStatus.NEW,
                author_id=author_id,
                assignee_id=assignee_id,
            )

            return await uow.task_repo.add(task)

    async def get_task(self, uow: UnitOfWork, task_id: int) -> Task:
        async with uow:
            task = await uow.task_repo.get_by_id(task_id)
            if not task:
                raise NotFoundError("Task not found")
            return task

    async def list_tasks(
        self,
        uow: UnitOfWork,
        filters: TaskListFilters,
    ) -> list[Task]:
        async with uow:
            tasks = await uow.task_repo.list(
                status=filters.status,
                author_id=filters.author_id,
                assignee_id=filters.assignee_id,
                search=filters.search,
            )
            return tasks or []

    async def update_task(self, uow, task_id, data):
        async with uow:
            task = await uow.task_repo.get_by_id(task_id)
            if not task:
                raise NotFoundError("Task not found")

            if data.assignee_id:
                user = await uow.user_repo.get_by_id(data.assignee_id)
                if not user:
                    raise ValidationError("Assignee does not exist")

            task.update(**data.dict(exclude_unset=True))
            return await uow.task_repo.update(task)

    async def delete_task(self, uow, task_id: int):
        async with uow:
            task = await uow.task_repo.get_by_id(task_id)
            if not task:
                raise NotFoundError("Task not found")
            await uow.task_repo.delete(task_id)
