from app.domain.models.comment import Comment
from app.domain.uow import UnitOfWork
from app.domain.exceptions.base import NotFoundError, ValidationError


class CommentService:
    async def add_comment(
        self,
        uow: UnitOfWork,
        task_id: int,
        author_id: int,
        text: str,
    ) -> Comment:
        async with uow:
            task = await uow.task_repo.get_by_id(task_id)
            if not task:
                raise NotFoundError("Task not found")

            author = await uow.user_repo.get_by_id(author_id)
            if not author:
                raise ValidationError("Author does not exist")

            comment = Comment(
                id=None,
                task_id=task_id,
                author_id=author_id,
                text=text,
            )

            return await uow.comment_repo.add(comment)

    async def list_comments(
        self,
        uow: UnitOfWork,
        task_id: int,
    ) -> list[Comment]:
        async with uow:
            task = await uow.task_repo.get_by_id(task_id)
            if not task:
                raise NotFoundError("Task not found")

            return await uow.comment_repo.list_by_task(task_id)

    async def update_comment(
        self,
        uow: UnitOfWork,
        task_id: int,
        comment_id: int,
        text: str,
    ) -> Comment:
        async with uow:
            comment = await uow.comment_repo.get_by_id(comment_id)
            if not comment:
                raise NotFoundError("Comment not found")

            if comment.task_id != task_id:
                raise ValidationError("Comment does not belong to this task")

            comment.edit_text(text)
            return await uow.comment_repo.update(comment)
