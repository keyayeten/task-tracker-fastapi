from fastapi import APIRouter, Depends
from app.schemas.request.comment import CommentCreate, CommentUpdate
from app.schemas.response.comment import CommentResponse
from app.services.comment import CommentService
from app.api.dependencies import get_uow

router = APIRouter(prefix="/tasks/{task_id}/comments", tags=["comments"])


@router.post("", response_model=CommentResponse, status_code=201)
async def add_comment(
    task_id: int,
    data: CommentCreate,
    uow=Depends(get_uow),
):
    service = CommentService()
    return await service.add_comment(
        uow=uow,
        task_id=task_id,
        author_id=data.author_id,
        text=data.text,
    )


@router.get("", response_model=list[CommentResponse])
async def list_comments(
    task_id: int,
    uow=Depends(get_uow),
):
    service = CommentService()
    return await service.list_comments(
        uow=uow,
        task_id=task_id,
    )


@router.patch("/{comment_id}", response_model=CommentResponse)
async def update_comment(
    task_id: int,
    comment_id: int,
    data: CommentUpdate,
    uow=Depends(get_uow),
):
    service = CommentService()
    return await service.update_comment(
        uow=uow,
        comment_id=comment_id,
        task_id=task_id,
        text=data.text,
    )
