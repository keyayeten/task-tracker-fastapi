from app.infrastucture.uow import SqlAlchemyUnitOfWork
from app.core.database import db_manager


def get_uow():
    return SqlAlchemyUnitOfWork(db_manager.session_factory)
