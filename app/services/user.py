from app.domain.models.user import User
from app.domain.uow import UnitOfWork
from app.domain.exceptions.base import ConflictError, NotFoundError


class UserService:
    async def create_user(self, uow: UnitOfWork, email: str) -> User:
        async with uow:
            existing = await uow.user_repo.get_by_email(email)
            if existing:
                raise ConflictError("Email already exists")

            user = User(id=None, email=email)
            return await uow.user_repo.add(user)

    async def get_user(self, uow: UnitOfWork, user_id: int) -> User:
        async with uow:
            user = await uow.user_repo.get_by_id(user_id)
            if not user:
                raise NotFoundError("User not found")
            return user
