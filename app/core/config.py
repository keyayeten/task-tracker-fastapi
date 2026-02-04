import os
import json
from typing import Optional, List
from pydantic_settings import BaseSettings
from pydantic import PostgresDsn, FieldValidationInfo, field_validator, ConfigDict
from functools import lru_cache


class Settings(BaseSettings):
    APP_NAME: str = "Task Management API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    SECRET_KEY: str = "your-secret-key-here-change-in-production"
    ENVIRONMENT: str = "local"  # local, docker

    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: int = 5432
    POSTGRES_DB: str = "task_manager"
    POSTGRES_USER: str = "postgres"
    POSTGRES_PASSWORD: str = "password"

    SQLALCHEMY_DATABASE_URL: Optional[PostgresDsn] = None
    SQLALCHEMY_ECHO: bool = False
    SQLALCHEMY_POOL_SIZE: int = 5
    SQLALCHEMY_MAX_OVERFLOW: int = 10
    SQLALCHEMY_POOL_RECYCLE: int = 1800

    CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://127.0.0.1:3000"]

    PROJECT_DESCRIPTION: str = "Task Management System API"

    APP_HOST: str = "0.0.0.0"
    APP_PORT: int = 8000

    model_config = ConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore"
    )

    @field_validator("SQLALCHEMY_DATABASE_URL", mode="before")
    @classmethod
    def assemble_db_connection(cls, v: Optional[str], info: FieldValidationInfo) -> str:
        if v is not None:
            return v

        database_url = os.getenv("DATABASE_URL")
        if database_url:
            return database_url

        values = info.data
        port = values.get("POSTGRES_PORT")

        if isinstance(port, str):
            try:
                port = int(port)
            except (ValueError, TypeError):
                port = 5432

        return str(PostgresDsn.build(
            scheme="postgresql+asyncpg",
            username=values.get("POSTGRES_USER"),
            password=values.get("POSTGRES_PASSWORD"),
            host=values.get("POSTGRES_HOST"),
            port=port,
            path=f"{values.get('POSTGRES_DB') or ''}",
        ))

    @field_validator("CORS_ORIGINS", mode="before")
    @classmethod
    def assemble_cors_origins(cls, v):
        if isinstance(v, str):
            if v.startswith("["):
                return json.loads(v)
            return [origin.strip() for origin in v.split(",") if origin.strip()]
        return v

    @field_validator("ENVIRONMENT", mode="before")
    @classmethod
    def validate_environment(cls, v):
        allowed = ["local", "docker", "production", "test"]
        if v not in allowed:
            raise ValueError(f"ENVIRONMENT must be one of {allowed}")
        return v


@lru_cache()
def get_settings() -> Settings:
    env_file = ".env"
    env_mode = os.getenv("ENV_MODE", "").lower()

    if env_mode == "docker":
        env_file = ".env.docker"
    elif env_mode == "production":
        env_file = ".env.production"

    if os.path.exists(env_file):
        return Settings(_env_file=env_file)

    return Settings()


settings = get_settings()
