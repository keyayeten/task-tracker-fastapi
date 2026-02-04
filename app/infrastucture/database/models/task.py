from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime,
    ForeignKey,
    Enum,
    func
)
from sqlalchemy.orm import relationship
from app.domain.models.task import TaskStatus
from app.core.database import Base


class TaskModel(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False, index=True)
    description = Column(Text, nullable=True)
    status = Column(
        Enum(TaskStatus, name="task_status"),
        nullable=False,
        default=TaskStatus.NEW
    )
    author_id = Column(
        Integer,
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False
    )
    assignee_id = Column(
        Integer,
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True
    )
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

    author = relationship(
        "UserModel",
        foreign_keys=[author_id],
        back_populates="authored_tasks",
        lazy="selectin"
    )

    assignee = relationship(
        "UserModel",
        foreign_keys=[assignee_id],
        back_populates="assigned_tasks",
        lazy="selectin"
    )

    comments = relationship(
        "CommentModel",
        back_populates="task",
        lazy="selectin",
        cascade="all, delete-orphan",
        order_by="CommentModel.created_at"
    )

    def __repr__(self):
        return f"<Task(id={self.id}, title={self.title}, status={self.status})>"
