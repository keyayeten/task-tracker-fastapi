from fastapi import APIRouter, Depends, Query
from app.schemas.request.task import TaskCreate, TaskUpdate
from app.schemas.response.task import TaskResponse
from app.domain.models.task import TaskStatus
from app.services.task import TaskService
from app.schemas.request.task import TaskListFilters
from app.api.dependencies import get_uow

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post("", response_model=TaskResponse, status_code=201)
async def create_task(
    data: TaskCreate,
    uow=Depends(get_uow),
):
    service = TaskService()
    task = await service.create_task(
        uow=uow,
        title=data.title,
        description=data.description,
        author_id=data.author_id,
        assignee_id=data.assignee_id,
    )
    return task


@router.get("/{id}", response_model=TaskResponse)
async def get_task(id: int, uow=Depends(get_uow)):
    return await TaskService().get_task(uow, id)


@router.patch("/{id}", response_model=TaskResponse)
async def update_task(
    id: int,
    data: TaskUpdate,
    uow=Depends(get_uow),
):
    return await TaskService().update_task(uow, id, data)


@router.delete("/{id}", status_code=204)
async def delete_task(id: int, uow=Depends(get_uow)):
    await TaskService().delete_task(uow, id)


@router.get("", response_model=list[TaskResponse])
async def list_tasks(
    status: TaskStatus | None = Query(None),
    author_id: int | None = Query(None),
    assignee_id: int | None = Query(None),
    search: str | None = Query(None),
    uow=Depends(get_uow),
):
    service = TaskService()
    return await service.list_tasks(
        uow,
        filters=TaskListFilters(
            status=status,
            author_id=author_id,
            assignee_id=assignee_id,
            search=search,
        ),
    )
