import sys
import os
from logging.config import fileConfig
from sqlalchemy import engine_from_config
from sqlalchemy import pool
from alembic import context


sys.path.append(os.path.dirname(os.path.abspath(__file__)) + '/..')


from app.core.database import Base  # noqa
from app.infrastucture.database.models import UserModel, CommentModel, TaskModel  # noqa
from app.core.config import settings  # noqa

target_metadata = Base.metadata

config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)


def get_url():
    database_url = os.getenv("DATABASE_URL")

    if database_url:
        print(f"Using DATABASE_URL from env: {database_url}")
        return database_url

    db_url = str(settings.SQLALCHEMY_DATABASE_URL)

    if "+asyncpg" in db_url:
        db_url = db_url.replace("+asyncpg", "+psycopg2")
        print(f"Converted async URL to sync: {db_url}")
    elif "+psycopg2" not in db_url:
        db_url = db_url.replace("postgresql://", "postgresql+psycopg2://")
        print(f"Added psycopg2 driver: {db_url}")

    return db_url


def run_migrations_offline() -> None:
    url = get_url()
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    database_url = get_url()
    configuration = config.get_section(config.config_ini_section)
    if configuration is None:
        configuration = {}

    configuration['sqlalchemy.url'] = database_url

    connectable = engine_from_config(
        configuration,
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
