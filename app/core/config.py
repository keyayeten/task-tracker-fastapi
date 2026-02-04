import os
from functools import lru_cache
from typing import Optional, List

from pydantic import PostgresDsn
from pydantic import FieldValidationInfo, field_validator
from pydantic_settings import BaseSettings
from pydantic_settings import SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "Task Management API"
    APP_VERSION: str = "1.0.0"

    ENV_MODE: str = "local"        # local | docker | test | production
    ENVIRONMENT: str = "local"

    DEBUG: bool = False
    SECRET_KEY: str = "change-me"

    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: int = 5432
    POSTGRES_DB: str = "task_manager"
    POSTGRES_USER: str = "postgres"
    POSTGRES_PASSWORD: str = "password"

    DATABASE_URL_ASYNC: Optional[str] = None
    DATABASE_URL_SYNC: Optional[str] = None

    SQLALCHEMY_ECHO: bool = False
    SQLALCHEMY_POOL_SIZE: int = 5
    SQLALCHEMY_MAX_OVERFLOW: int = 10
    SQLALCHEMY_POOL_RECYCLE: int = 1800

    CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://127.0.0.1:3000"]

    PROJECT_DESCRIPTION: str = "Task Management System API"

    APP_HOST: str = "0.0.0.0"
    APP_PORT: int = 8000

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",
    )

    @field_validator("DATABASE_URL_ASYNC", mode="before")
    @classmethod
    def build_async_db_url(cls, v: Optional[str], info: FieldValidationInfo) -> str:
        if v:
            return v

        return str(PostgresDsn.build(
            scheme="postgresql+asyncpg",
            username=info.data["POSTGRES_USER"],
            password=info.data["POSTGRES_PASSWORD"],
            host=info.data["POSTGRES_HOST"],
            port=info.data["POSTGRES_PORT"],
            path=info.data["POSTGRES_DB"],
        ))

    @field_validator("DATABASE_URL_SYNC", mode="before")
    @classmethod
    def build_sync_db_url(cls, v: Optional[str], info: FieldValidationInfo) -> str:
        if v:
            return v

        return str(PostgresDsn.build(
            scheme="postgresql+psycopg2",
            username=info.data["POSTGRES_USER"],
            password=info.data["POSTGRES_PASSWORD"],
            host=info.data["POSTGRES_HOST"],
            port=info.data["POSTGRES_PORT"],
            path=info.data["POSTGRES_DB"],
        ))


@lru_cache
def get_settings() -> Settings:
    env_mode = os.getenv("ENV_MODE", "local")

    env_files = {
        "local": ".env",
        "docker": ".env.docker",
        "test": ".env.test",
        "production": ".env.production",
    }

    return Settings(_env_file=env_files.get(env_mode, ".env"))


settings = get_settings()
