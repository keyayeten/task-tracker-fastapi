from sqlalchemy.ext.asyncio import AsyncSession
from app.infrastucture.database.models import UserModel
from app.domain.models.user import User
from sqlalchemy import select
from app.domain.repositories.user import UserRepository


class SqlAlchemyUserRepository(UserRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def add(self, user: User) -> User:
        model = UserModel(email=user.email)
        self.session.add(model)
        await self.session.flush()

        return User(
            id=model.id,
            email=model.email,
            created_at=model.created_at,
        )

    async def get_by_id(self, user_id: int) -> User | None:
        model = await self.session.get(UserModel, user_id)
        if not model:
            return None

        return User(
            id=model.id,
            email=model.email,
            created_at=model.created_at,
        )

    async def get_by_email(self, email: str) -> User | None:
        result = await self.session.execute(
            select(UserModel).where(UserModel.email == email)
        )
        model = result.scalar_one_or_none()
        if not model:
            return None

        return User(
            id=model.id,
            email=model.email,
            created_at=model.created_at,
        )
