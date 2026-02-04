from fastapi.responses import JSONResponse
from app.domain.exceptions.base import ValidationError, NotFoundError, ConflictError


def register_exception_handlers(app):
    @app.exception_handler(ValidationError)
    async def validation_error(_, exc):
        return JSONResponse(status_code=422, content={"detail": str(exc)})

    @app.exception_handler(NotFoundError)
    async def not_found(_, exc):
        return JSONResponse(status_code=404, content={"detail": str(exc)})

    @app.exception_handler(ConflictError)
    async def conflict(_, exc):
        return JSONResponse(status_code=409, content={"detail": str(exc)})
