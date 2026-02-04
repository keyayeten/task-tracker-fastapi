from fastapi import APIRouter
from app.api.v1.tasks import router as tasks_router
from app.api.v1.users import router as users_router
from app.api.v1.comments import router as comments_router


v1_router = APIRouter(prefix="/v1")
v1_router.include_router(tasks_router)
v1_router.include_router(users_router)
v1_router.include_router(comments_router)
