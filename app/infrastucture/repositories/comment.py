from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.infrastucture.database.models.comment import CommentModel
from app.domain.models.comment import Comment
from app.domain.repositories.comment import CommentRepository
from app.domain.exceptions.base import NotFoundError


class SqlAlchemyCommentRepository(CommentRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def add(self, comment: Comment) -> Comment:
        model = CommentModel(
            task_id=comment.task_id,
            author_id=comment.author_id,
            text=comment.text,
        )
        self.session.add(model)
        await self.session.flush()

        return Comment(
            id=model.id,
            task_id=model.task_id,
            author_id=model.author_id,
            text=model.text,
            created_at=model.created_at,
        )

    async def list_by_task(self, task_id: int) -> list[Comment]:
        result = await self.session.execute(
            select(CommentModel)
            .where(CommentModel.task_id == task_id)
            .order_by(CommentModel.created_at)
        )

        models = result.scalars().all()
        return [
            Comment(
                id=m.id,
                task_id=m.task_id,
                author_id=m.author_id,
                text=m.text,
                created_at=m.created_at,
            )
            for m in models
        ]

    async def get_by_id(self, comment_id: int) -> Comment | None:
        model = await self.session.get(CommentModel, comment_id)
        if not model:
            return None

        return Comment(
            id=model.id,
            task_id=model.task_id,
            author_id=model.author_id,
            text=model.text,
            created_at=model.created_at,
        )

    async def update(self, comment: Comment) -> Comment:
        model = await self.session.get(CommentModel, comment.id)
        if not model:
            raise NotFoundError("Comment not found")

        model.text = comment.text
        await self.session.flush()

        return comment
