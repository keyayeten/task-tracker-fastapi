import contextlib
from typing import AsyncGenerator, Optional
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
    AsyncEngine,
)
import logging
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import text
from app.core.config import settings


logger = logging.getLogger(__name__)


class Base(DeclarativeBase):
    pass


class DatabaseManager:

    def __init__(self):
        self._engine: Optional[AsyncEngine] = None
        self._session_factory: Optional[async_sessionmaker[AsyncSession]] = None

    def init_engine(self) -> None:
        if self._engine is None:
            self._engine = create_async_engine(
                str(settings.SQLALCHEMY_DATABASE_URL),
                echo=settings.SQLALCHEMY_ECHO,
                pool_pre_ping=True,
                pool_size=settings.SQLALCHEMY_POOL_SIZE,
                max_overflow=settings.SQLALCHEMY_MAX_OVERFLOW,
                pool_recycle=settings.SQLALCHEMY_POOL_RECYCLE,
            )

            self._session_factory = async_sessionmaker(
                bind=self._engine,
                class_=AsyncSession,
                expire_on_commit=False,
                autoflush=False,
                autocommit=False,
            )

    async def close(self) -> None:
        if self._engine:
            await self._engine.dispose()
            self._engine = None
            self._session_factory = None

    @property
    def session_factory(self) -> async_sessionmaker[AsyncSession]:
        if self._session_factory is None:
            self.init_engine()
        return self._session_factory

    @contextlib.asynccontextmanager
    async def session(self) -> AsyncGenerator[AsyncSession, None]:
        if self._session_factory is None:
            self.init_engine()

        async with self._session_factory() as session:
            try:
                yield session
                await session.commit()
            except Exception:
                await session.rollback()
                raise
            finally:
                await session.close()

    async def health_check(self) -> bool:
        async with self.session() as session:
            await session.execute(text("SELECT 1"))
        return True


db_manager = DatabaseManager()


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with db_manager.session() as session:
        yield session


async def init_db() -> None:
    db_manager.init_engine()
    logger.info("Database engine initialized")


async def close_db() -> None:
    await db_manager.close()
    logger.info("Database connections closed")
