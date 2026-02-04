from sqlalchemy.ext.asyncio import async_sessionmaker, AsyncSession
from app.domain.uow import UnitOfWork
from app.infrastucture.repositories.task import SqlAlchemyTaskRepository
from app.infrastucture.repositories.user import SqlAlchemyUserRepository
from app.infrastucture.repositories.comment import SqlAlchemyCommentRepository


class SqlAlchemyUnitOfWork(UnitOfWork):
    def __init__(self, session_factory: async_sessionmaker[AsyncSession]):
        self._session_factory = session_factory

    async def __aenter__(self):
        self.session = self._session_factory()
        self.task_repo = SqlAlchemyTaskRepository(self.session)
        self.user_repo = SqlAlchemyUserRepository(self.session)
        self.comment_repo = SqlAlchemyCommentRepository(self.session)
        return self

    async def __aexit__(self, exc_type, exc, tb):
        if exc_type:
            await self.session.rollback()
        else:
            await self.session.commit()
        await self.session.close()

    async def commit(self):
        await self.session.commit()

    async def rollback(self):
        await self.session.rollback()
