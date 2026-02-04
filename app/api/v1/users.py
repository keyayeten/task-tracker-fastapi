from fastapi import APIRouter, Depends, status
from app.schemas.request.user import UserCreate
from app.schemas.response.user import UserResponse
from app.services.user import UserService
from app.api.dependencies import get_uow

router = APIRouter(prefix="/users", tags=["users"])


@router.post("", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(
    data: UserCreate,
    uow=Depends(get_uow),
):
    service = UserService()
    return await service.create_user(uow, email=data.email)


@router.get("/{user_id}", response_model=UserResponse)
async def get_user(
    user_id: int,
    uow=Depends(get_uow),
):
    service = UserService()
    return await service.get_user(uow, user_id)
